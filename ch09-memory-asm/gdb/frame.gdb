source /gdb/init.gdb
break total if price == 32000
run > /dev/null
echo =====\n
backtrace
x/2gx $rbp
info symbol *(long *)($rbp + 8)
