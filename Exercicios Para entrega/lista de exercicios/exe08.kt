import java.util.Scanner

fun main(){
    var scanner = Scanner(System.`in`)
    val qtdCigaros:Int
    val qtdAnos:Int

    println("Quantos cigarros por dia: ")
    qtdCigaros = scanner.nextInt()

    println("Quantos anos: ")
    qtdAnos = scanner.nextInt()

    var dia = 0
    var totalCig = (qtdCigaros * 365) * qtdAnos
    var totalMin = totalCig * 10

    while (totalMin != 0){
        if(totalMin / 1440 != 0){
            dia ++
            totalMin -= 1440
        }
    }

    println("O total de dias de vida que você perderá é de: $dia")
}

