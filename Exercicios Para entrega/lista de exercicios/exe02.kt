import java.util.Scanner

fun main(){
    val scanner = Scanner(System.`in`)
    var altura:Float
    var largura:Float

    println("Altura: ")
    altura = scanner.nextFloat()

    println("Largura: ")
    largura = scanner.nextFloat()

    var area = altura * largura
    var tinta = area/2

    println("Você precisa de $tinta Litros de tinta para pintar a parede.")
}
