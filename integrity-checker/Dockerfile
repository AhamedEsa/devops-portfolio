# Use a lightweight Python Linux image
FROM python:3.11-slim

# Copy your script into a system folder inside the container
COPY integrity_check.py /usr/local/bin/integrity_check.py

# Set the working directory to a folder we will call "/scan"
WORKDIR /scan

# When the container starts, run this command automatically
ENTRYPOINT ["python3", "/usr/local/bin/integrity_check.py"]
