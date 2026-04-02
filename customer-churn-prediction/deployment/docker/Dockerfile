FROM python:3.12-slim
WORKDIR /app
COPY . /app
RUN pip install -r requirements.txt
CMD ["uvicorn", "deployment.api.app:app", "--host", "0.0.0.0", "--port", "8080"]
