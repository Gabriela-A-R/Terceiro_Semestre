import java.util.Scanner

fun main() {
    val scanner = Scanner(System.`in`)
    var nome:String
    var sobreNome:String
    val peso:Float
    val altura:Float
    var avião:Boolean

    println("Digite seu nome: ")
    nome = scanner.nextLine()

    println("Digite o seu sobrenome: ")
    sobreNome = scanner.nextLine()

    println("Qual o seu peso? ")
    peso = scanner.nextFloat()

    println("Qual é a sua altura? ")
    altura = scanner.nextFloat()

    println("Você possui avião?(true ou false) ")
    avião = scanner.nextBoolean()

    if(avião){
        println("Seu nome é: $nome $sobreNome, você pesa: $peso Kg e tem $altura de altura, e possui um avião!")
    }else{
        println("Seu nome é: $nome $sobreNome, você pesa: $peso Kg e tem $altura de altura, e não possui um avião!")
    }

}