salarioAtual = float (input("Informe seu salário atual"))
tempoServico = float (input("Quanto tempo (em anos) de serviço você tem na empresa?"))


if tempoServico < 2:
    reajuste = salarioAtual * 0.05
    salarioReajustado = salarioAtual + reajuste

    print(f"Seu novo salário é: {salarioReajustado}") 

if tempoServico > 2 and tempoServico < 5:
    reajuste = salarioAtual * 0.10
    salarioReajustado = salarioAtual + reajuste

    print(f"Seu novo salário é: {salarioReajustado}") 

if tempoServico > 5:
    reajuste = salarioAtual * 0.15
    salarioReajustado = salarioAtual + reajuste

    print(f"Seu novo salário é: {salarioReajustado}") 


