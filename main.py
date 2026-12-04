versao = "Versao 1.0"
# Em evolucao
from datetime import datetime
import os

###########
limite1 = 10
###########
limite2 = 19
###########
limite3 = 16
###########
limite4 = 20

from funcoes import(
   ajuda,
   consultar_lotaria,
   resultado,
   ver_jogadores,


)



def menu_principal():
   print(f"""
   {versao}


1 - Consultar
2 - Agendar Sorteio Jogar
3 - Ajuda
4 - Ver quantos jogaram
0 - Sair""")
def sair():
   print("Obrigado por usar o meu sistema.")   
   raise SystemExit
def main_principal():
  try:
      opcoes = {
         "1": consultar_lotaria,
         "2": main_horario,
         "3":ajuda,
         "4": ver_jogadores,
         "0": sair
      }
      while True:
       menu_principal()

       Escolha = input("Escolha:").strip().lower()
       funcao = opcoes.get(Escolha)
       if funcao:
          funcao()
       else:
          print("Indice invalido.")
  except KeyboardInterrupt:
     print("\nSistema encerrado.")
     return
  




def menu_horario():
    print("""
 __________________
|                  |
|   1 - 10:00      |
|   2 - 13:00      |
|   3 - 16:00      |
|   4 - 19:00      |
|__________________|

""")     

def main_horario():
  while True:
    hora_atual = datetime.now().hour
    menu_horario()
    ano = datetime.now().year
    mes = datetime.now().month
    dia = datetime.now().day
    hora = datetime.now().hour



    Escolha = input("Escolha o horario 'voltar':").strip().lower()
    if Escolha == "voltar":
       os.system("clear")
       return

    elif Escolha == "1":

        if hora_atual >= limite1:
            print("Ja nao eh possivel ajendar o sorteio das 10:00")
        else:
          hora = f"{dia} {mes} {ano} 10"
          main_dinheiro(hora)
                      
          
    elif Escolha == "2":      
         
         if hora_atual >= limite2:
            print("Ja noa eh possivel ajendar o sorteio das 13:00")
         else:
            hora = f"{dia} {mes} {ano} 13"
            main_dinheiro(hora)
                       
             
    elif Escolha == "3":
        if hora_atual >= limite3:
            print("Ja nao eh possivel ajendar o sorteio das 16:00")
        else:
            hora = f"{dia} {mes} {ano} 16"
            main_dinheiro(hora)


    elif  Escolha == "4":
        if hora_atual >= limite4:
            print("Ja nao eh possivel ajendar o sorteio das 19:00")
        else:
          hora = f"{dia} {mes} {ano} 19"
          main_dinheiro(hora)
    else:
       print("Indice invalido.")








def menu_dinheiro(hora):
    print(f"""
 Sorteio Sera : {hora}:00
    ----------------
   | Apenas 500kz  |
   |               |
   |  1 - 500kz    |
    ----------------
     """)
def main_dinheiro(hora):
   while True:
    menu_dinheiro(hora)
    Escolha = input("Precione tecla  1 para obter o valor de 500kz 'voltar':").strip().lower()
    if Escolha == "voltar":
       os.system("clear")
       return
    elif Escolha == "1":       
       resultado(valor=500, hora=hora)
       return

    else:
        print("Indice invalido.")

if __name__ == "__main__":
 main_principal()















# Objetivos:
# Sorteiar
# 5 numeros nas hora escolhidas quando chegar a hora do sorteio 
# Guardar um json assim para consultar:
# Se ganhou: True
# Se perdeu: False
# Sorteia 5 numeros em 3 em 3 hora
# Se Ainda nao chegou a hora: Pendente
# na versao 2.0 Tera organizacao E vamos premia os vencedores
# Deve permitir agendar sorteios dos dias seguintes

# Entregar com carteira digital  quando o usuario joga disconta na conta dele
# O sistema deve ter conta onde vai o dinheiro dos sorteios


# Projecao de outra funcao que eh banco virtual:

# funcoes
# 1 - Criar conta: Pede o nome completo do usuario e senha
# 2 - Entrar na minha conta: Pede seu nome utilizado para criar conta e senha verifica se o usuario pertence a mesma senha e se ambos existem no banco de dados
    # Depois de logar:
    # O usuario pode fazer compra
   # Jogar a Lotaria o valor sera descontado na sua conta
   # Alterar senha

# Dica se o valor for maior que esta na conta nao pode dar certo
   # nao pode comprar um produto maior que o valor da conta
   # Senha tem de ter somente 6 caracteres ou mais

# dados do sorteio sera armazenado na tua conta tera uma funcao ver codigo lotaria pede senha e verificas se a senha considem
# Sera basicamente uma loja virtual

def menu():
   print("""
1 - Criar Conta
2 - Entrar na minha conta""")

