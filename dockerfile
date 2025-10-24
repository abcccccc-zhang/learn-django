FROM python:3.9
ENV PYTHONUNBUFFERED 1
COPY pip.conf /root/.pip/pip.conf
RUN mkdir -p /var/www/html/cmdb
WORKDIR /var/www/html/cmdb
ADD . /var/www/html/cmdb
RUN pip install -r requirements.txt && \
    python3.9 manage.py makemigrations && \
    python3.9 manage.py migrate
CMD ["python3.9", "manage.py", "runserver", "0.0.0.0:8000"]