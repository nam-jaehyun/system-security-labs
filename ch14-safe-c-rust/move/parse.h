/* 수량을 읽는다. 1~999면 out에 저장하고 1을 반환한다. 아니면 0을 반환한다 */
#include <stddef.h>
#include <stdint.h>
int parse_qty(const char *s, size_t len, uint32_t *out);
