
fun main() {
    println("Frase qualquer") // Comentario_ o print só funciona com "", comentario de varias linhas: /* BLABLABLA **/
    println("Frase qualquer 2") // toda vez que vc quer pular uma linha o print fica println

    var name: String = "Gabs" // : string é pra "cetar" que a variavel é string
    var lastName = " Araujo" //para separer é uma puta gambiarra
    var fullName = name + lastName

    val birthYear: Int = 2002  // o val é variavel imutavel, var da pra mudar sempre
    val number: Float = 2.34F; //para não dar errinho é nescessario colocar o F no numero
    val num: Double = 2.3      // usando o Duubler o cod roda.

    println(name);
    println(birthYear);
    println("Meu nome é $fullName e nasci em $birthYear");
    println("$name tem ${name.length} letras")
    println("com o float: $number, com o double: $num")


    var n = 17
    ++n //implementa de 1 em 1
    n+=2  //implementa de 2 em 2

    println("A idade é $n")

    // Operadores Comparação: >, <, >=, <=, ==, !=
    // Operadores Aritmeticos: +, -, *, /, %, ++, --
    // Operadores Logicos: &&, ||, !

}