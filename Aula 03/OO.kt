/* Classe: um molde para criaçõa de obj; uma "fabrica" de obj

 * Objeto: Abstração do mundo real
  -> intância de uma classe
  -> Atributos: caracteristicas dos obj.
  -> Métodos: Açoes

 */

fun main() {
    class Vingadores {
        //Atributos:
        //Inicializando
        var nome = ""
        var idade = 0
        var poder = ""
        var peso = 0.0
    }

    val homeDeFerro = Vingadores()
    homeDeFerro.nome = "Tony Stark"
    homeDeFerro.idade = 48
    homeDeFerro.poder = "Playboy, Bilionário, Gênio e Filamtopro "
    homeDeFerro.peso = 200.0

    val capitãoAmerica = Vingadores()
    capitãoAmerica.nome = "Steve Rogers"
    capitãoAmerica.idade = 114
    capitãoAmerica.poder = "Soro do super soldado"
    capitãoAmerica.peso = 110.0

    println(homeDeFerro)//mostra o endereço da memoria do obj
    println()
    println("Nome do vingador: ${homeDeFerro.nome}") // mostra o valor do obj
    println("idade do vingador: ${homeDeFerro.idade}")
    println("Poder do vingador: ${homeDeFerro.poder}")
    println("Peso do vingador: ${homeDeFerro.peso}")
    println("-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=")
    println("Nome do vingador: ${capitãoAmerica.nome}")
    println("idade do vingador: ${capitãoAmerica.idade}")
    println("Poder do vingador: ${capitãoAmerica.poder}")
    println("Peso do vingador: ${capitãoAmerica.peso}")
}
