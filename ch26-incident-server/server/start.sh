#!/bin/sh
# 실행 중인 서버를 흉내 낸다. 웹 앱 역할의 프로그램 하나와, 침해된 서버에만 있는 숨은 폴더의 프로그램 하나. 둘 다 이름만 바꾼 sleep이라 아무 일도 하지 않는다
cp /usr/bin/sleep /usr/bin/php-fpm; su deploy -s /bin/sh -c '/usr/bin/php-fpm 864000 &'
[ -x /usr/local/lib/.cache/net-helper ] && /usr/local/lib/.cache/net-helper 864001 &
exec sleep infinity
