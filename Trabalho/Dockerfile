FROM python:3.12

WORKDIR /teste.html

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8103

CMD [ "python", "teste.html" ]