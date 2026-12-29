#!/bin/bash
# 관리 컨테이너에서 ansible-playbook을 실행한다. usage: ./a.sh harden.yml [옵션…]
docker compose exec -T control ansible-playbook "$@" 2>&1 | grep -v '^$' | sed -E 's/ \*\*\**$//; s/ unreachable=0 +//; s/ skipped=.*//'
