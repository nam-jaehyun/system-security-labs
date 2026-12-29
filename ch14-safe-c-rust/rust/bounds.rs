// 원소가 네 개인 배열에서 인덱스 n의 가격을 출력한다
fn main() {
    let price = [18000, 9000, 390000, 4500];
    let n: usize = std::env::args().nth(1).and_then(|a| a.parse().ok()).unwrap_or(0);
    println!("{}번 상품 {}원", n, price[n]);
}
