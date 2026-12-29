#!/bin/bash
# 서버마다 기준에 맞는 항목의 수와 맞지 않는 항목을 보여 준다(고치지 않는다)
./a.sh audit.yml | sed -n 's/.*"msg": "\(.*\)"/\1/p' | sort | fold -sw 86
