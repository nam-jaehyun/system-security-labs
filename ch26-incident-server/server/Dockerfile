# clean: 배포한 날의 서버 → shop: 흔적을 심은 서버, log: 로그 서버, new: 새로 만든 서버
FROM debian:trixie-slim AS clean
RUN apt-get update && apt-get install -y --no-install-recommends python3 procps && useradd -m deploy
WORKDIR /opt/make
COPY lib.py base.py start.sh ./
RUN python3 base.py
CMD ["sh", "/opt/make/start.sh"]

FROM clean AS planted
COPY plant.py ./
RUN python3 plant.py

FROM planted AS shop
RUN rm -rf /outside /opt/make/*.py

FROM debian:trixie-slim AS log
COPY --from=planted /outside /outside
CMD ["sleep", "infinity"]

FROM clean AS new
COPY fix.py ./
RUN python3 fix.py && rm -rf /outside
