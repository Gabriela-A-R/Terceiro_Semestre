// função de printar
fun testeFunction(){
    println("Programação é DIVERSÃO")
}
// função de entrada e manipulação de dados
fun nomeFunction(fname: String, fanos: Int){
    println(fname + "Silva Santos tem " +fanos+ " Anos")
}
// funão clasica de soma
fun somaFunction(x:Int, y:Int):Int {
    return (x+y)
}

// funão principal
fun main(){
    println("Função principal")
    testeFunction()
    println("-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=")
    nomeFunction("Maria ", 22)
    nomeFunction("Nathalia ", 23)
    nomeFunction("Olivia ", 24)
    nomeFunction("Pietra ", 25)
    println("-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=")
    var resultado = somaFunction(5, 4)
    println(resultado)
}

