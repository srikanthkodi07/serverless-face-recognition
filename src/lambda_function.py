"""Serverless face-recognition Lambda (demo).

Two entry paths, one handler:
- API Gateway: POST /recognize {"s3_key": "..."} -> process the image
  in the input bucket and write a result JSON to the output bucket.
- S3 event: an upload to the input bucket triggers the same processing.

Face detection is a clearly labelled placeholder (see README): it
reports image structure and a perceptual hash, not a real identity
match. Swap detect_faces() for a real detector to make it production.
"""
import base64
import hashlib
import io
import json
import os

try:
    from PIL import Image
except ImportError:  # pragma: no cover - Pillow is in requirements.txt
    Image = None

INPUT_BUCKET = os.environ.get("INPUT_BUCKET", "")
OUTPUT_BUCKET = os.environ.get("OUTPUT_BUCKET", "")


def detect_faces(image_bytes: bytes) -> dict:
    """Placeholder face detection.

    Returns the same shape a real recogniser would: a list of face
    records with a bounding box and a confidence. The demo cannot
    detect real faces — it reports the image structure and a hash
    so the pipeline (upload -> process -> result) can be exercised
    end to end without a model or a face dataset.
    """
    if Image is None:
        raise RuntimeError("Pillow is required for image handling")
    with Image.open(io.BytesIO(image_bytes)) as img:
        width, height = img.size
        fmt = img.format
    digest = hashlib.sha256(image_bytes).hexdigest()[:16]
    return {
        "model": "placeholder",
        "image": {"width": width, "height": height, "format": fmt},
        "faces_detected": 0,
        "faces": [],
        "image_hash": digest,
        "note": "Placeholder detector: no real face detection performed.",
    }


def process_image(image_bytes: bytes, key: str) -> dict:
    result = detect_faces(image_bytes)
    result["source_key"] = key
    result["status"] = "processed"
    return result


def _s3_client():
    import boto3

    return boto3.client("s3")


def handler(event, context=None):
    # API Gateway path: {"s3_key": "uploads/x.png"}
    s3_key = None
    if isinstance(event, dict):
        s3_key = event.get("s3_key")
        if not s3_key and "body" in event:
            body = event["body"]
            body = json.loads(base64.b64decode(body)) if event.get("isBase64Encoded") else json.loads(body)
            s3_key = body.get("s3_key")
        # S3 event path: Records[0].s3.object.key
        if not s3_key and event.get("Records"):
            s3_key = event["Records"][0]["s3"]["object"]["key"]
    if not s3_key:
        return {"statusCode": 400, "body": json.dumps({"error": "s3_key is required"})}

    # Local mode: read the fixture from disk when no bucket is configured.
    if not INPUT_BUCKET:
        local_path = event.get("local_path", "tests/fixtures/test-image.png")
        with open(local_path, "rb") as fh:
            image_bytes = fh.read()
        result = process_image(image_bytes, s3_key)
        return {"statusCode": 200, "body": json.dumps(result)}

    s3 = _s3_client()
    obj = s3.get_object(Bucket=INPUT_BUCKET, Key=s3_key)
    result = process_image(obj["Body"].read(), s3_key)
    result_key = f"results/{s3_key.rsplit('/', 1)[-1]}.json"
    s3.put_object(
        Bucket=OUTPUT_BUCKET,
        Key=result_key,
        Body=json.dumps(result).encode(),
        ContentType="application/json",
    )
    result["result_key"] = result_key
    return {"statusCode": 200, "body": json.dumps(result)}
