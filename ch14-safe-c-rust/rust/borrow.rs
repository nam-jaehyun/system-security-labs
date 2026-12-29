// 첫 상품을 참조하는 동안 장바구니(Vec)에 상품을 추가한다
fn main() {
    let mut cart = vec!["감귤", "한우"];
    let first = &cart[0];
    cart.push("사과");
    println!("첫 상품: {first}");
}
