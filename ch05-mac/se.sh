#!/bin/bash
# 컨테이너 안에서 Fedora의 SELinux 정책 파일을 읽는다(적용하지 않는다). usage: ./se.sh labels|rules|why
docker image inspect ch05-selinux >/dev/null 2>&1 || docker build -q -t ch05-selinux selinux >/dev/null 2>&1 || { echo "image build failed (check the internet connection)"; exit 1; }
docker run --rm --network none ch05-selinux bash /ask.sh "$1"
