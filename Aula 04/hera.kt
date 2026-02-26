/* Herança:
> superclasse(classe pai/mãe) -. classe base
> é a classe modelo

> subclasse (classe filha)
> é a classe que herda da superclasse
 */

//Classe base:
open class Animal(val name: String, val cor: String, val brinquedo: String){
    open fun fazSom(){
        println("O animal faz um som")
    }
    open fun suaCor(){
        println("Sua cor é")
    }
    open fun brinFav(){
        println("O brinquedo favorito é: ")
    }
}

//Classe derivada:
class gato(name: String, cor: String, brinquedo: String): Animal(name, cor, brinquedo){
    override fun fazSom() {
        println("A gato $name faz: Miau, miau")
    }

    override fun suaCor() {
        println("Sua cor é: $cor")
    }

    override fun brinFav() {
        println("O brinquedo favorito da $name é: $brinquedo")
    }
}

class vaca(name:String, cor: String, brinquedo: String): Animal(name, cor, brinquedo){
    override fun fazSom() {
        println("A vaca $name faz: muuu ")
    }

    override fun suaCor() {
        println("Sua cor é: $cor")
    }

    override fun brinFav() {
        println("O brinquedo favorito da $name é: $brinquedo")
    }
}

class cachorro(name: String, cor: String, brinquedo: String): Animal(name, cor, brinquedo){
    override fun fazSom() {
        println("O carrorro $name faz: au au")
    }

    override fun suaCor() {
        println("Sua cor é: $cor")
    }

    override fun brinFav() {
        println("O brinquedo favorito do $name é: $brinquedo ")
    }

}
fun main(){
    val gato = gato("Kiara", "Branco", "Arranhador")
    val vaca = vaca("Mimosa", "Malhada", "Coçador")
    val cachorro = cachorro("Brutos", "Preto", "Ossos")

    gato.fazSom()
    gato.suaCor()
    gato.brinFav()
    println("-=-=-=-=-=-=-=-=-=-")
    vaca.fazSom()
    vaca.suaCor()
    vaca.brinFav()
    println("-=-=-=-=-=-=-=-=-=-")
    cachorro.fazSom()
    cachorro.suaCor()
    cachorro.brinFav()
}