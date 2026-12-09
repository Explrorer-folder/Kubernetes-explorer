FROM python:3.12
RUN pip install reloading
ENV PYTHONBUFFERED=1
COPY ./server.py /app/
WORKDIR /app
CMD ["python3", "server.py"]