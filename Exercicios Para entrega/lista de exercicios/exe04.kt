import java.util.Scanner

fun main(){
    var scanner = Scanner(System.`in`)
    val preco:Float

    println("Digite o valor do produto: ")
    preco = scanner.nextFloat()

    val vPromocional = preco - (preco * 0.05)

    println("O valor do produto é: $preco, e seu valor promocinal é: $vPromocional")
}
