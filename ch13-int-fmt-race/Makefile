P = total alloc copy notice report inside count
W = -Wall -Wextra -Wconversion -Wsign-conversion -Wformat=2
all: $(P:%=bin/%) bin/total-ubsan bin/alloc-isan bin/copy-isan bin/count-tsan
bin: ; @mkdir -p bin
bin/%: src/%.c | bin ; gcc -O1 -w -o $@ $< -pthread
bin/total-ubsan: src/total.c | bin ; gcc -g -w -fsanitize=undefined -o $@ $<
bin/%-isan: src/%.c | bin ; clang -g -w -fsanitize=integer -o $@ $<
bin/count-tsan: src/count.c | bin ; clang -g -w -fsanitize=thread -o $@ $< -pthread
warn: ; @gcc $(W) -fsyntax-only src/total.c src/alloc.c src/copy.c src/notice.c 2>&1 | grep warning
