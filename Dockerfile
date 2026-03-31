# 1. Use an official lightweight Python image
FROM python:3.12-slim

# 2. Set the directory inside the container where our code will live
WORKDIR /app

# 3. Copy our requirements file into the container
COPY requirements.txt .

# 4. Install the libraries inside the container
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy the rest of our project files (app.py, static, templates, .env)
COPY . .

# 6. Expose the port Flask runs on
EXPOSE 5000

# 7. Run the app using Gunicorn (Professional way)
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]