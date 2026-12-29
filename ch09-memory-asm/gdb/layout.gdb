source /gdb/init.gdb
break 17
run
echo =====\n
ptype /o struct item
x/16xb &a
