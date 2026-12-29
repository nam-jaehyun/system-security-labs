// 이 크레이트에서 unsafe 코드를 금지한다
#![forbid(unsafe_code)]
fn main() {
    let price = [18000, 9000, 390000, 4500];
    println!("{}원", unsafe { *price.as_ptr().add(5) });
}
