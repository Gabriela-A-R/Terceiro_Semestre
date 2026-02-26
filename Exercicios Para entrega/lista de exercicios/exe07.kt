import java.util.Scanner

fun main(){
    var scanner = Scanner(System.`in`)
    val dias:Int
    var valorDia = 8 * 25

    println("Quantos dias trabalhados: ")
    dias = scanner.nextInt()

    var salario = valorDia * dias

    println("O seu salario é: R$ $salario")
}


