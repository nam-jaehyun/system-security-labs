// 두 스레드가 같은 재고를 줄인다
fn main() {
    let mut stock = 2_000_000;
    std::thread::scope(|s| {
        s.spawn(|| for _ in 0..1_000_000 { stock -= 1 });
        s.spawn(|| for _ in 0..1_000_000 { stock -= 1 });
    });
    println!("남은 재고 {stock}개");
}
