import java.util.Scanner

fun main(){
    var scanner = Scanner(System.`in`)
    val salario:Float

    println("Valor do salário: ")
    salario = scanner.nextFloat()

    val novoSalario = salario + (salario * 0.15)

    println("O Salario era: R$$salario, e com um almento de 15% o salario fica: R$$novoSalario")

}

