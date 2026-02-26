// Metodo constrututor em Kotlin é o que fica em: ()
class Vingadores(var nome:String, var idade:Int, var poder:String, var peso:Double){
    //criar metodo:
    fun soltarTeia(){
        println("Lamça teia: Tchuuuuu tchuuuuu")
    }
    fun superForca(){
        println("Hulk grita: ai, que dlc o verão ")
    }

    fun pular(nome:String){
        println("$nome diz: Iupi")
    }
}



fun main(){
    val miranha = Vingadores("Peter Parker", 16, "lançar teia", 60.0)
    val hulk = Vingadores("Bruce Banner", 54, "Super Força", 500.0)


    println("Nome do Vingador: ${miranha.nome}")
    println("idade do Vingador: ${miranha.idade}")
    println("poder do Vingador: ${miranha.poder}")
    println("peso do Vingador: ${miranha.peso}")
    miranha.soltarTeia()

    println()
    println("Nome do Vingador: ${hulk.nome}")
    println("idade do Vingador: ${hulk.idade}")
    println("poder do Vingador: ${hulk.poder}")
    println("peso do Vingador: ${hulk.peso}")
    hulk.superForca()

    println()
    miranha.pular("Miranha")
    hulk.pular(hulk.nome)

}