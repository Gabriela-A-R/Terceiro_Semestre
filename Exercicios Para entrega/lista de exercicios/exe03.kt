import java.util.Scanner

fun main(){
    val scanner = Scanner(System.`in`)
    var A:Float
    var B:Float
    var C:Float

    println("Valor de A: ")
    A = scanner.nextFloat()

    println("Valor de B: ")
    B = scanner.nextFloat()

    println("Valor de C: ")
    C = scanner.nextFloat()

    var delta = B * B - 4*A*C
    println("O valor de Delta é: $delta")
}


