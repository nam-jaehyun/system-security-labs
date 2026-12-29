HARD = -O2 -Wall -Wextra -Wformat=2 -Wconversion -Werror=format-security -D_FORTIFY_SOURCE=3 -fstack-protector-strong -fstack-clash-protection -fcf-protection=full -fPIE -pie -Wl,-z,relro,-z,now
all: bin/bounds-c bin/bounds-asan bin/bounds-rs bin/moved-c bin/moved-asan bin/race_ok bin/total-debug bin/total-release bin/qty-c bin/qty-rust
bin: ; @mkdir -p bin
bin/%-c: c/%.c | bin ; gcc -O1 -w -o $@ $<
bin/%-asan: c/%.c | bin ; gcc -g -w -fsanitize=address,undefined -o $@ $<
bin/bounds-rs: rust/bounds.rs | bin ; rustc -O -o $@ $<
bin/race_ok: rust/race_ok.rs | bin ; rustc -O -o $@ $<
bin/total-debug: rust/total.rs | bin ; rustc -o $@ $<
bin/total-release: rust/total.rs | bin ; rustc -O -o $@ $<
bin/qty-c: move/test.c move/parse.c | bin ; gcc $(HARD) -o $@ $^
bin/libparse.a: move/parse.rs | bin ; rustc --edition 2024 --crate-type staticlib -O -C panic=abort -o $@ $<
bin/qty-rust: move/test.c bin/libparse.a | bin ; gcc $(HARD) -o $@ $^
