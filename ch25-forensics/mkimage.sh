#!/bin/bash
# 가상 사건의 디스크 이미지 두 개를 만든다: pc.img(창고 PC의 데이터 디스크, ext4)와 usb.img(FAT). usage: sudo ./mkimage.sh
set -e; cd "$(dirname "$0")"; mkdir -p images; rm -f images/*.img; T=$(mktemp -d); export TZ=UTC MTOOLS_SKIP_CHECK=1
k() { date -u -d "TZ=\"Asia/Seoul\" 2026-12-18 $1" +"${2:-%Y%m%d%H%M%S}"; }            # 한국 시각을 UTC로
python3 - "$T" <<'P'
import random, sys, zipfile
r = random.Random(25); t = sys.argv[1]
open(t + "/members.csv", "w").write("id,phone,point\n" + "".join(f"m{i:06d},010-0000-{r.randrange(10**4):04d},{r.randrange(50) * 100}\n" for i in range(3000)))
with zipfile.ZipFile(t + "/photos.jpg", "w") as z: z.writestr(zipfile.ZipInfo("members.csv", (2026, 12, 18, 20, 14, 0)), open(t + "/members.csv").read(), zipfile.ZIP_DEFLATED)
P
# 1) 창고 PC의 디스크: 실제로 마운트해 파일을 만들고 지운 다음, 시각만 시나리오에 맞춘다
truncate -s 32M images/pc.img; mkfs.ext4 -q -L warehouse -U 25252525-2525-4252-8252-252525252525 images/pc.img; mkdir $T/m; mount -o loop images/pc.img $T/m; H=$T/m/staff1; mkdir -p $H/work $H/photos $T/m/log
echo "딸기 20, 감귤 35" > $H/work/stock.txt; echo "12월 재고 점검표" > $H/work/check.txt; { printf '\xff\xd8\xff\xe0'; head -c 2996 /dev/zero; } > $H/photos/shelf.jpg
cp $T/members.csv $H/work/members.csv; cp $T/photos.jpg $H/photos/photos.jpg
printf 'Dec 18 11:15:40 pc-wh kernel: usb 1-2: new device, SerialNumber: PRACTICE-0025\nDec 18 11:15:42 pc-wh kernel: sdb1: mounted at /media/usb\nDec 18 11:18:05 pc-wh kernel: usb 1-2: USB disconnect\n' > $T/m/log/syslog
printf 'cd work\nzip ../photos/photos.jpg members.csv\ncp ../photos/photos.jpg /media/usb/\nrm members.csv\ntouch -m -d "2026-03-01 11:30" ../photos/photos.jpg\n' > $H/.shell_history
sync; declare -A I; for f in staff1/work/stock.txt staff1/work/check.txt staff1/photos/shelf.jpg staff1/work/members.csv staff1/photos/photos.jpg log/syslog staff1/.shell_history staff1/work staff1/photos staff1 log; do I[$f]=$(stat -c %i $T/m/$f); done
rm $H/work/members.csv; umount $T/m
st() { local i=${I[$1]}; printf 'sif <%s> crtime %s\nsif <%s> mtime %s\nsif <%s> ctime %s\nsif <%s> atime %s\n' $i $2 $i $3 $i $4 $i $5; }
{ st staff1/work/stock.txt $(k 09:02:11) $(k 17:40:05) $(k 17:40:05) $(k 17:40:05); st staff1/work/check.txt $(k 09:05:30) $(k 11:20:00) $(k 11:20:00) $(k 13:10:00); st staff1/photos/shelf.jpg $(k 10:12:00) $(k 10:12:00) $(k 10:12:00) $(k 10:12:00)
  st staff1/work/members.csv $(k 20:10:12) $(k 20:21:07) $(k 20:21:07) $(k 20:14:00); echo "sif <${I[staff1/work/members.csv]}> dtime $(k 20:21:07)"
  st staff1/photos/photos.jpg $(k 20:14:00) 20260301023000 $(k 20:22:30) $(k 20:16:20); echo "sif <${I[staff1/photos/photos.jpg]}> mtime_extra 0"; st log/syslog $(k 08:50:00) $(k 20:18:05) $(k 20:18:05) $(k 08:50:00); st staff1/.shell_history $(k 09:00:00) $(k 20:23:40) $(k 20:23:40) $(k 20:23:40)
  st staff1/work $(k 08:55:00) $(k 20:21:07) $(k 20:21:07) $(k 20:21:00); st staff1/photos $(k 08:55:00) $(k 20:14:00) $(k 20:14:00) $(k 20:14:00); st staff1 $(k 08:55:00) $(k 09:00:00) $(k 09:00:00) $(k 08:55:00); st log $(k 08:50:00) $(k 08:50:00) $(k 08:50:00) $(k 08:50:00); } > $T/cmd
debugfs -w -f $T/cmd images/pc.img > /dev/null 2>&1
# 2) USB: FAT은 시간대 표시 없이 현지 시각으로 저장한다(한국 시각 그대로)
truncate -s 8M images/usb.img; mformat -i images/usb.img -T 16384 -h 16 -s 32 -v SPRING -N 25252525 ::
put() { touch -d "2026-12-18 $2" $1; SOURCE_DATE_EPOCH=$(date -d "2026-12-18 $2" +%s) mcopy -m -i images/usb.img $1 ::$3; }
echo "차림표: 냉이무침, 쑥국" > $T/menu.txt; put $T/menu.txt 08:30:00 menu.txt; put $T/photos.jpg 20:16:20 photos.jpg; mdel -i images/usb.img ::photos.jpg
rm -rf $T; chmod 444 images/*.img; ls -l images | awk 'NR>1{print $5, $9}'
