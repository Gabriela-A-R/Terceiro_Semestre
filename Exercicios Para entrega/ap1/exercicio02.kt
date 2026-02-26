open class ContaBancaria(val nome_titular: String, val saldo_conta: Double){
    var saldo = saldo_conta
    open fun depositar(valor:Double){
        saldo += valor
    }
    open fun sacar(valor:Double){
        saldo -= valor
    }
    open fun exibirSaldo(){
        saldo
        println("O saldo em conta era R$$saldo_conta e agora é: R$%.2f".format((saldo)))
    }
}
class ContaCorrente(nome_titular: String, saldo_conta: Double, val taxaoperacao: Double):ContaBancaria(nome_titular, saldo_conta){
    override fun sacar(valor: Double) {
        saldo -= valor
        saldo -= taxaoperacao
    }

    override fun depositar(valor: Double) {
        super.depositar(valor)
    }

    override fun exibirSaldo() {
        println("o saldo em conta R$$saldo_conta e agora é: R$%.2f".format(saldo))
    }

}
class ContaPoupanca(nome_titular: String, saldo_conta: Double, val rendimento: Double):ContaBancaria(nome_titular, saldo_conta){
    override fun depositar(valor: Double) {
        saldo += valor
        saldo += saldo * rendimento

    }
    override fun sacar(valor: Double) {
        super.sacar(valor)
    }
}

fun main(){

    val clienteCorrente = ContaCorrente("Ana Maria", 100.00, 5.00)
    val clientePoupanca = ContaPoupanca("Victor", 100.00, 0.02)

    println("Cliente conta corrente:")
    println("Deposito:")
    clienteCorrente.depositar(10.0)
    clienteCorrente.exibirSaldo()

    println("Saque:")
    clienteCorrente.sacar(20.0)
    clienteCorrente.exibirSaldo()

    println()

    println("Cliente conta poupança:")
    println("Deposito:")
    clientePoupanca.depositar(10.0)
    clientePoupanca.exibirSaldo()

    println("Saque:")
    clientePoupanca.sacar(20.0)
    clientePoupanca.exibirSaldo()
}
