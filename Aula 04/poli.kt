import java.time.Year

/*
Polimorfismo: permite que direfentes casses sejam tratadas
comoinstancias da mesma classe base
 */
//Classe base:

open class Filmes(val titulo:String, val ano:Int){
    open fun descrição():String{
        return "Filme: $titulo, Ano: $ano"
    }
}

class FilmeTerror(titulo: String, ano: Int, val nota:Int):Filmes(titulo, ano){
    override fun descrição(): String { //polimorfismo
        return "${super.descrição()}, Nota $nota" //super execulta o metodo constrotor da clase base
    }
}

class FilmeAção(titulo: String, ano: Int, val acrobacias: Int):Filmes(titulo, ano){
    override fun descrição(): String {
        return "${super.descrição()}, acrobacias: $acrobacias"
    }
}

class FilmeRomance(titulo: String, ano: Int, val beijo:Int):Filmes(titulo, ano){
    override fun descrição(): String {
        return "${super.descrição()}, numeros de beijos: $beijo"
    }
}

fun main(){
    //criando um lista de filmes, //<> == lista
    val Filmes: List <Filmes> = listOf(
        FilmeTerror("Centopeia Humana", 2009, 5),
        FilmeAção("Missão Impossível", 2020, 199),
        FilmeRomance("A culpa é das estrelas", 2014, 2),
        FilmeTerror("O Exorcista", 1973, 5),
        FilmeAção("John Wick", 2014, 729),
        FilmeRomance("O amor é cego", 1999, 5)
    )
    //println(Filmes)_ mostra o endereço memoria
    //Exibindo descrição de todos os filmes
    for (filme in Filmes){
        println(filme.descrição())
    }
}
