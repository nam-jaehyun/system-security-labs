FROM python:3.13-slim AS build
WORKDIR /src
COPY app/order.py old/deploy-token ./
# 빌드할 때만 토큰을 쓴다. 이 단계의 레이어는 마지막 이미지에 들어가지 않는다
RUN test -s deploy-token && python -m py_compile order.py

FROM python:3.13-alpine
COPY --from=build /src/order.py /app/order.py
USER 10001:10001
CMD ["python", "/app/order.py"]
