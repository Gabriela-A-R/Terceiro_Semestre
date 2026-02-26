import java.util.Scanner

fun main(){
    var scanner = Scanner(System.`in`)
    val kmPercorrido:Float
    val dias:Int

    println("Quantidade de KM: ")
    kmPercorrido = scanner.nextFloat()

    println("Quantidade de dias: ")
    dias = scanner.nextInt()

    val totalPagar = kmPercorrido * 0.20 + dias * 90

    println("Você ira pagar por $kmPercorrido Km percoridos e $dias dias, o total de: R$ $totalPagar ")
}


