FROM public.ecr.aws/lambda/python:3.10

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY models/model.pickle ./models/model.pickle
COPY src/ ./src/

ENV MODEL_PATH=/var/task/models/model.pickle

CMD ["src.handler.lambda_handler"]
