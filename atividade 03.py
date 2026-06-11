#NOME: Juliana Barbosa Ferreira
#Data: 11/06/2026
#Professor: Rodrigo vilela
#Python básico

nome_bruto = input("Digite seu nome completo: ")
nome_sem_tracos = nome_bruto.replace("-" , " " )
nome_cracha = nome_sem_tracos.upper()
tamanho = len(nome_cracha)

print("CRACHÁ GERADO: " + nome_cracha)
print("Caracteres utilizados: ", tamanho)
