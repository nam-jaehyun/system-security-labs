// C에서 호출하는 함수. 포인터를 다루는 unsafe 블록은 두 개이고, 변환과 검사는 안전한 함수가 한다
use std::os::raw::{c_char, c_int};

fn qty(text: &[u8]) -> Option<u32> {
    let n: u32 = std::str::from_utf8(text).ok()?.parse().ok()?;
    (1..=999).contains(&n).then_some(n)
}

/// # Safety
/// s부터 len바이트는 한 할당 안의 초기화된 메모리이고 실행 중에 바뀌지 않아야 한다. out은 정렬이 맞고 쓸 수 있어야 한다
#[unsafe(no_mangle)]
pub unsafe extern "C" fn parse_qty(s: *const c_char, len: usize, out: *mut u32) -> c_int {
    if s.is_null() || out.is_null() { return 0; }
    // SAFETY: null이 아님을 확인했고, 나머지 조건은 호출하는 쪽이 지킨다
    let text = unsafe { std::slice::from_raw_parts(s.cast::<u8>(), len) };
    let Some(n) = qty(text) else { return 0 };
    // SAFETY: null이 아님을 확인했고, 호출하는 쪽이 쓸 수 있는 u32 공간을 넘긴다
    unsafe { *out = n };
    1
}
