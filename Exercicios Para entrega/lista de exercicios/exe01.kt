import java.util.Scanner

fun main() {
    val scanner = Scanner(System.`in`)
    var real: Float

    println("Quantos reais? ")
    real = scanner.nextFloat()

    var dolar = real / 5.75

    println("Com R$%.2f , você pode comprar US$%.2f ".format(real, dolar))
}