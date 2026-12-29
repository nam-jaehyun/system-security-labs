FROM python:3.13-slim
WORKDIR /app
COPY app/order.py old/deploy-token ./
RUN python -m py_compile order.py
# 쓰고 나서 지웠으니 괜찮다고 생각했다
RUN rm deploy-token
CMD ["python", "/app/order.py"]
