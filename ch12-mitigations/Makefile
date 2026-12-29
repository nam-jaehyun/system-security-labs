# 같은 코드를 보호 기능 몇 가지를 끈 설정(OLD)과 켠 설정(NEW)으로 빌드한다
OLD = -O2 -fno-pie -no-pie -fno-stack-protector -U_FORTIFY_SOURCE -fcf-protection=none -Wl,-z,norelro,-z,lazy
NEW = -O2 -fPIE -pie -fstack-protector-strong -U_FORTIFY_SOURCE -D_FORTIFY_SOURCE=3 -fcf-protection=full -Wl,-z,relro,-z,now
CFI = -O2 -flto -fuse-ld=lld -fvisibility=hidden -fsanitize=cfi-icall -fno-sanitize-trap=cfi-icall

all: $(foreach p,where table coupon,bin/$(p)-old bin/$(p)-new) bin/pages bin/menu-old bin/menu-cfi
bin: ; @mkdir -p bin
bin/%-old: src/%.c | bin ; gcc $(OLD) -o $@ $<
bin/%-new: src/%.c | bin ; gcc $(NEW) -o $@ $<
bin/table-old: src/table.c | bin ; gcc -O2 -fPIE -pie -Wl,-z,norelro -o $@ $<
bin/pages: src/pages.c | bin ; gcc $(NEW) -o $@ $<
bin/menu-cfi: src/menu.c | bin ; clang $(CFI) -o $@ $<
