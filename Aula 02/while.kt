
import java.util.Scanner

fun main(){
    val scanner = Scanner(System.`in`)
    var numero:Int

    println("Digite um numero inteiro, ou 0 pra parar: ")
    numero = scanner.nextInt()

    while(numero != 0){
        println("Você digitou $numero")
        println("Digite um numero inteiro: ")
        numero = scanner.nextInt()
    }
    println("Programa encerrado")
}