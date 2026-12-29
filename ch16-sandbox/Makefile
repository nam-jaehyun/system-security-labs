all: bin/filter bin/land bin/split work/in/a.txt
bin/%: src/%.c ; mkdir -p bin && gcc -O1 -Wall -o $@ $< -lseccomp
work/in/a.txt: ; mkdir -p work/in work/out; echo hello > $@; echo key > work/key.txt; printf 'a\nb\n' > work/good.txt; echo '!open' > work/bad.txt
