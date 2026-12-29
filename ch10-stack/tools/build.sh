#!/bin/bash
# 같은 소스를 컴파일 옵션만 바꿔 여러 번 빌드한다
cd /build; S=/src/price.c
gcc -O0 -g -fno-stack-protector -o price-none $S                             # 카나리 없음
gcc -O0 -g -fstack-protector-strong -o price-canary $S                       # 카나리
gcc -O2 -g -fno-stack-protector -D_FORTIFY_SOURCE=3 -o price-fortify $S 2>/dev/null   # 크기를 확인하는 함수로 바꿈
gcc -O0 -g -fsanitize=address -fno-omit-frame-pointer -o price-asan $S       # AddressSanitizer
gcc -O1 -g -Wall -Wextra -fsanitize=address,undefined -o price-new /src/price_new.c
gcc -O0 -g -o loop /src/loop.c; gcc -O0 -g -fsanitize=address,undefined -o loop-san /src/loop.c
[ "$1" = wait ] && exec sleep infinity; true
