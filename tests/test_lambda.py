"""Unit tests for the Lambda handler (no AWS calls)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from lambda_function import detect_faces, handler  # noqa: E402


def test_detect_faces_reports_structure():
    import tests.make_test_image as _  # noqa: F401  (ensures fixture module imports)
    from PIL import Image
    import io

    buf = io.BytesIO()
    Image.new("RGB", (100, 80), color="red").save(buf, format="PNG")
    result = detect_faces(buf.getvalue())
    assert result["model"] == "placeholder"
    assert result["image"] == {"width": 100, "height": 80, "format": "PNG"}
    assert result["faces_detected"] == 0


def test_handler_requires_s3_key():
    response = handler({})
    assert response["statusCode"] == 400


def test_handler_local_mode(tmp_path):
    from PIL import Image

    img_path = tmp_path / "test.png"
    Image.new("RGB", (64, 64), color="blue").save(img_path, format="PNG")
    response = handler({"s3_key": "uploads/test.png", "local_path": str(img_path)})
    assert response["statusCode"] == 200
    body = json.loads(response["body"])
    assert body["status"] == "processed"
    assert body["source_key"] == "uploads/test.png"
