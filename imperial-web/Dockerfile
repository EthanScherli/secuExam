FROM python:3.11-slim
RUN pip install flask
WORKDIR /app
COPY app.py /app/app.py
COPY static/ /app/static/
EXPOSE 8080
CMD ["python", "app.py"]
