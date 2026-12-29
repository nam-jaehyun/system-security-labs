#!/bin/bash
# 확인과 쓰기 사이에 파일이 바뀌면 어떻게 되는지 본다. 모두 work 디렉터리의 연습용 파일이다. usage: race.sh old|new
rm -rf work; mkdir work; echo '회원 목록 (바뀌면 안 된다)' > work/members.txt; echo '어제 보고서' > work/report.txt
PAUSE=1 bin/report $1 & sleep 0.4
ln -sf members.txt work/report.txt          # 그 사이 보고서를 다른 파일로 가는 심볼릭 링크로 바꾼다
wait
echo "members.txt: $(cat work/members.txt)"
