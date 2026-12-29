FROM python:3.13-slim-trixie
RUN apt-get update && apt-get install -y --no-install-recommends strace procps hostname && useradd -m -u 1500 manager
COPY apps /opt/apps
USER manager
WORKDIR /home/manager
CMD ["sh", "/start.sh"]
