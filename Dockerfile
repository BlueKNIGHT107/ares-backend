FROM python:3.10.20-alpine

ENV MONGO_URI=mongodb+srv://aayushd99:****@cluster0.zqr8y.mongodb.net/
ENV HOST=0.0.0.0
ENV PORT=8000

COPY . ./app

WORKDIR /app

RUN pip install -r requirements.txt

ENTRYPOINT ["python"]

CMD ["app.py"]

EXPOSE 8000