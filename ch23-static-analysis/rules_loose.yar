rule coupon_loose {
  meta:
    note = "흔한 문자열이 하나만 있어도 일치한다"
  strings:
    $a = "connect"
    $b = "gethostname"
    $c = "HTTP/1.0"
  condition:
    any of them
}
