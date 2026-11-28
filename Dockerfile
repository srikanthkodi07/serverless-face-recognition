# syntax=docker/dockerfile:1
FROM public.ecr.aws/lambda/python:3.12
COPY src/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY src/lambda_function.py ${LAMBDA_TASK_ROOT}/
CMD ["lambda_function.handler"]
