FROM python:3.9-slim-bullseye

# Set Build Time variables
# ARG APP_FILES=../../App/back/Flask/.


WORKDIR /app
COPY ./app_files/. /app
# RUN apt update && apt install -y vim
RUN pip install --no-cache-dir -r requirements.txt

# Run the application.
# CMD ["python3", "app.py"]