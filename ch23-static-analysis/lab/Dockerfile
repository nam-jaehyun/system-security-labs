FROM python:3.13-slim-trixie
RUN apt-get update && apt-get install -y --no-install-recommends gcc libc6-dev binutils file git curl openssh-client && pip install --no-cache-dir pyelftools==0.32 capstone==5.0.6
RUN python3 -c "import urllib.request as u; u.urlretrieve('https://github.com/VirusTotal/yara-x/releases/download/v1.25.0/yara-x-v1.25.0-$(uname -m)-unknown-linux-gnu.tar.gz', '/tmp/yr.tgz')" && tar -xzf /tmp/yr.tgz -C /usr/local/bin && yr --version
COPY src /lab/src
RUN python3 /lab/src/build.py
WORKDIR /lab
