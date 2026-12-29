rule coupon_helper {
  meta:
    author = "haneul security"
    date = "2026-12-24"
    note = "쿠폰 도우미. 설명에 없이 호스트 이름을 외부로 보낸다"
  strings:
    $req  = "/coupon/list?pc=" ascii
    $file = "/tmp/.coupon-helper" ascii
    $name = "Coupon Helper " ascii
    $mix  = { B1 79 37 9E }          // 해시 계산에 쓰는 상수 0x9e3779b1 (리틀 엔디언)
  condition:
    uint32(0) == 0x464C457F and filesize < 200KB and $mix and 2 of ($req, $file, $name)
}
