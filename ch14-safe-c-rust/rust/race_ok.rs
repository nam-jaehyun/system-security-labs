// 원자적 연산(Atomic Operation)으로 재고를 줄인다
use std::sync::atomic::{AtomicI32, Ordering::Relaxed};
fn main() {
    let stock = AtomicI32::new(2_000_000);
    std::thread::scope(|s| {
        s.spawn(|| for _ in 0..1_000_000 { stock.fetch_sub(1, Relaxed); });
        s.spawn(|| for _ in 0..1_000_000 { stock.fetch_sub(1, Relaxed); });
    });
    println!("남은 재고 {}개", stock.into_inner());
}
