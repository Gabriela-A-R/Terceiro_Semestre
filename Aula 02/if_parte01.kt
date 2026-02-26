import java.util.Scanner //scaner serve para entrada de dados pelo teclado; a entrada do java no codg.


fun main() {
    val scanner = Scanner(System.`in`) //com minuscula é um objeto, com maiuscula é a clase // ciando o objeto scaner que serve para o input
    val idade = 61 //cetado
    val idade1:Int //endrada


    println("Digite a sua idade: ")
    idade1 = scanner.nextInt()

    if(idade1 < 18){
        println("Seu Fraldinha")
    }else if(idade1>= 18 && idade1 <= 60){
        println("DI MAIOR")
    }else{
        println("Tá véio bora pra praça jogar dominó")
    }
}