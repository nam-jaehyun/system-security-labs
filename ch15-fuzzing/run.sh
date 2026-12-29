#!/bin/bash
# usage: ./run.sh 명령…   컨테이너 안에서 실행한다
exec docker compose exec -T lab "$@"
