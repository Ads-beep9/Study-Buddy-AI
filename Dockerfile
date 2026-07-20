FROM python:3.11
WORKDIR /app    
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 5000
CMD ["python", "app.py"]
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)