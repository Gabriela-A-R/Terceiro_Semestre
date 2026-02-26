import java.util.Scanner //scaner serve para entrada de dados pelo teclado; a entrada do java no codg.

fun main() {
    val scanner = Scanner(System.`in`) //com minuscula é um objeto, com maiuscula é a clase // criando o objeto scaner que serve para o input
    val idade:Int //endrada
    val altura:Float
    val nome:String

    println("Digite o seu nome: ")
    nome = scanner.nextLine()

    println("Digite a sua idade: ")
    idade = scanner.nextInt()

    println("Digite a sua altura: ")
    altura = scanner.nextFloat()

    println("Seu nome é: $nome")

    if(idade < 18){
        println("Seu Fraldinha")
    }else if(idade >= 18 && idade <= 60){
        println("DI MAIOR")
    }else{
        println("Tá véio bora pra praça jogar dominó")
    }

    if(altura < 1.40){
        println("Seu anão de jardim")
    } else if(altura >= 1.40 && altura <= 1.70) {
        println("Altura padrão")
    }else{
        println("Tu é um gigante")
    }
}