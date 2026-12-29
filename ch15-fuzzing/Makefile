F = -g -O1 -Isrc -fsanitize=fuzzer,address,undefined -fno-sanitize-recover=undefined
all: bin/fuzz-old bin/fuzz-new bin/cov-new bin/blind
bin: ; @mkdir -p bin
bin/fuzz-old: src/harness.c src/coupon.c | bin ; clang $(F) -o $@ $^
bin/fuzz-new: src/harness.c src/coupon_fixed.c | bin ; clang $(F) -o $@ $^
bin/cov-new: src/harness.c src/coupon_fixed.c | bin ; clang -g -Isrc -fsanitize=fuzzer -fprofile-instr-generate -fcoverage-mapping -o $@ $^
bin/blind: src/blind.c | bin ; gcc -O2 -Isrc -o $@ $<
