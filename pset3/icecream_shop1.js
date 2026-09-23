const priceOfIceCream = 7.50;
let paymentReceived = (prompt("How much money you got for da cream??"));
let isPaymentEnough = paymentReceived >= priceOfIceCream;
if (isPaymentEnough) {
  print("Hell yeah you got enough money for da cream");
} else {
  print("Boy hell nah you broke asl lmao");
}
