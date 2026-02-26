open class Funcionario(val nome: String, val salario: Float) {
    open fun exibir_info(): String {
        return "Nome do funcionário é $nome, e seu salário é de R$%.2f ".format(salario)
    }
}

class Gerente(nome: String, salario: Float, val bonus: Double): Funcionario(nome, salario) {
    val novo = salario + (salario * 5 / 100)
    override fun exibir_info() :String {
        print("Gerentes: ")
        return "${super.exibir_info()}, com o aumento de 5%, o salário com bônus fica R$$novo"
    }
}

class Desenvolvedor(nome: String, salario: Float, val linguagem_programacao: String): Funcionario(nome, salario) {
    override fun exibir_info(): String {
        print("Desenvolvedores: ")
        return "${super.exibir_info()} e programa em $linguagem_programacao"
    }
}


fun main() {
    val empresa: List <Funcionario> = listOf(
        Funcionario("Pedro", 1000.00F),
        Funcionario("Gustavo", 1200.00F),

        Gerente("Victor", 4000.00F, 20.00),
        Gerente("Gabriela", 8000.00F, 40.00),

        Desenvolvedor("Yara", 2000.00F, "Kolin"),
        Desenvolvedor("Isabela", 2500.00F, "JavaScript")
    )

    for (funcionario in empresa) {
        println(funcionario.exibir_info())
        }
}