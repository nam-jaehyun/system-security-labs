// 합계를 계산한다. usage: total 수량 단가
fn main() {
    let a: Vec<i32> = std::env::args().skip(1).filter_map(|x| x.parse().ok()).collect();
    match a[0].checked_mul(a[1]) {
        Some(sum) => println!("checked_mul: {sum}원"),
        None => println!("checked_mul: 오버플로 (None)"),
    }
    println!("일반 곱셈: {}원", a[0] * a[1]);
}
