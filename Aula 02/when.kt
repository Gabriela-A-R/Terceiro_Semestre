
fun main(){
    val dia = 5

    val resultado = when(dia){
        1 -> "Domingo"
        2 -> "Segunda"
        3 -> "Terça"
        4 -> "Quarta"
        5 -> "Quinta"
        6 -> "Sexta"
        7 -> "Sabado"
        else -> "Dia invalido"
    }
    println(resultado)
}