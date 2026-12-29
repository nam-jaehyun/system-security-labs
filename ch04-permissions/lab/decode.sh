# 16진수로 적힌 Capability를 이름으로 바꾼다. usage: decode.sh 0000000000000400
for v; do capsh --decode=$v; done
