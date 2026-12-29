source /gdb/init.gdb
break total if price == 32000
run > /dev/null
echo =====\n
info registers edi esi rip
finish
