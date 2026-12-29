// 배송을 마치고 해제한 주문을 다시 읽는다
fn ship(order: String) {
    println!("배송: 주문 길이 {}바이트", order.len());
}
fn main() {
    let order = String::from("1001번 감귤");
    ship(order);
    println!("기록: 주문 길이 {}바이트", order.len());
}
