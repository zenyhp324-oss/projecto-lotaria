# Versao 1.0

ARQUIVO = "dados_lotaria.json"
from datetime import datetime
from rich.console import Console
from rich import print
import time
import random
import json
import os
###########
limite1 = 10
hora_atual = datetime.now().hour
###########
limite2 = 13
###########
limite3 = 16
###########
limite4 = 19


def ajuda():
   print(f"""Nos sorteiamos 5 numeros em 3 em 3 horas
Se desejas jogar clica no menu o numero 2 e mete os dados do seu sorteio e a nossa aplicacao vai gerar um codigo de 13 digitos este codigo voce ira usar para consultar

{"[red]"}ATENCAO:{"[/]"}
{"[red]"}Nao permitimos Agendar Um sorteio quando a hora desejada passar{"[/]"}
{"[green]"}
As Horas Dos sorteios sao:
Primeiro: 10:00
Segundo:13:00
Terceiro:16:00
Quarto e ultimo do dia: 19:00 """)




def consultar_lotaria():
   dados = carregar_dados()

   if not dados["dados"]:
      print("Vazio.")
      return


   codigo = input("Digite o seu codigo:")
   if isinstance(codigo, str) and len(codigo) == 13:
      resultado1 = [dados1 for dados1 in dados["dados"] if codigo in dados1["codigo"] ]

      if resultado1:
         for seu_dados in resultado1:
          print("- " * 40)
          print(f"""Emissao:{seu_dados["Emissao"]}
Sorteio das: {seu_dados["Sorteio das"]}
Valor Apostado: {seu_dados["Valor Apostado"]}
codigo:  {seu_dados["codigo"]}
numeros_escolhidos: {seu_dados["numeros_escolhidos"]}
Ganhou: pendente
--------------------------------------------------------------------------------""""")
      else:
         print("Codigo errado")

   else:
         print("Codigo errado.")
# Aqui ainda nao tem a verificacao do pendente entao para todos vira isto

def menu_principal():
   print("""
1 - Consultar
2 - Agendar Sorteio Jogar
3 - Ajuda
0 - Sair""")
def main_principal():
   while True:
      menu_principal()

      Escolha = input("Escolha:")

      # Para Escolha 1 deve pedir o codigo gerado
      # Para 3 mostra Sorteios disponiveis os que permitido
      if Escolha == "1":
         consultar_lotaria()

      elif Escolha == "2":
         main_horario()
      elif Escolha == "3":
         ajuda()
      elif Escolha == "0":
         print("Thank you for play came again soon.")
         return
      else:
         print("Funcionalidade Pendente.")

def carregar_dados():
   if not os.path.exists(ARQUIVO):
      return {"dados":[]}

   with open(ARQUIVO, "r", encoding="utf-8") as arquivo:


      try:
         dados2 = json.load(arquivo)
      except json.JSONDecodeError:
         return {"dados": []}
   if not isinstance(dados2, dict):
      return {"dados":[]}
   return dados2   







def salvar_dados(dados):
   with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
      json.dump(dados, arquivo)




def processar():
   console = Console()

   with console.status(
      "Gerando um codigo de consulta...",
      spinner="dots"
   ):
      time.sleep(2)






def menu_horario():
    print("""
1 - 10:00
2 - 13:00
3 - 16:00
4 - 19:00""")

def main_horario():
  while True:
    menu_horario()


    Escolha = input("Escolha o horario 'voltar':").strip().lower()
    if Escolha == "voltar":
       return

    if Escolha == "1":

        if hora_atual >= limite1:
            print("Ja nao eh possivel ajendar o sorteio das 10:00")
        else:
          hora = "10:00"
          main_dinheiro(hora)
                      
          
    elif Escolha == "2":      
         
         if hora_atual >= limite2:
            print("Ja noa eh possivel ajendar o sorteio das 13:00")
         else:
            hora = "13:00"
            main_dinheiro(hora)
                       
             
    elif Escolha == "3":
        if hora_atual >= limite3:
            print("Ja nao eh possivel ajendar o sorteio das 16:00")
        else:
            hora = "16:00"
            main_dinheiro(hora)


    elif  Escolha == "4":
        if hora_atual >= limite4:
            print("Ja nao eh possivel ajendar o sorteio das 19:00")
        else:
          hora = "19:00"
          main_dinheiro(hora)
            
                 
    else:
       print("Indice invalido.")








def menu_dinheiro():
    print("""
1 - 50kz
2 - 100kz
3 - 200kz
4 - 300kz
5 - 400kz
6 - 500kz""")
def main_dinheiro(hora):
   while True:
    menu_dinheiro()
    

    Escolha = input("Escolha ou 'voltar':").strip().lower()
    if Escolha == "voltar":
       return
    if Escolha == "1":
       
       resultado(valor=50,hora=hora)
       return
    elif Escolha == "2":
       resultado(valor=100, hora=hora)
       return
    elif Escolha == "3":
       resultado(valor=200, hora=hora)
       return
    elif Escolha == "4":
        resultado(valor=300, hora=hora)
        return
    elif Escolha == "5":
        resultado(valor=400, hora=hora)
        return
    elif Escolha == "6":
       resultado(valor=500, hora=hora)
       return


    else:
        print("Indice invalido.")







def resultado(valor, hora):
   numero = escolher_numero()
   codigo = codigo_consulta()
   


   minuto = datetime.now().minute
   print(f"Emissao: {hora_atual}:{minuto} ")
   print(f"Sorteio das: {hora}")
   print(f"Valor Apostado: {valor} kz")
   print(f"Codigo: {codigo}")
   print(f"numeros escolhidos: {numero}")


   novo_registro = {
      "Emissao": f"{hora_atual}:{minuto}",
      "Sorteio das": hora,
      "Valor Apostado": valor,
      "codigo": codigo,
      "numeros_escolhidos": numero,
      "ganhou": "pendente"
   }

   dados = carregar_dados()
   dados["dados"].append(novo_registro)
   salvar_dados(dados)

   



# Simula um codigo   
def codigo_consulta():
    letras = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numeros = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    simbolos = ['!', '#',  '@', '$']
    
    letras = random.sample(letras, 5)
    digitos = random.sample(numeros, 4)
    caracteres_especiais = random.sample(simbolos, 4)

    codigo = letras + digitos + caracteres_especiais
    random.shuffle(codigo)
    codigo_str = ''.join(codigo) 
    return  codigo_str
sorteios = []
def sorteiar_5_numeros():
   numeros_permitidos = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90]
   random.shuffle(numeros_permitidos)
   sorteios.append(numeros_permitidos)
   
def escolher_numero():
 
  contador = 0
  numeros_permitidos = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90]
  numeros_escolidos = []
  while  contador < 5:
   numero = input("Digite os numeros:")

   if numero.isdigit():
      numero = int(numero)
      
      if numero in numeros_permitidos:
        numeros_escolidos.append(numero)
        contador += 1 
        if contador == 5:
         return numeros_escolidos
        else:
           continue
         

      else:
         print("Erro: este numero nao eh permitido apenas de 1 a 90.")
   else:
      print("Apenas numeros inteiros.")
   
   
  else:  
    processar()
    print("Finalizado.")
     
    return numeros_escolidos
main_principal()

# Objetivos:
# Ter uma funcao que pergunta qual eh a chance e tera chance de 2 a 5 isto eh que indicara quantos numero digitara mais o jogador so pode digitar numeros de 1 a 90
# Sorteiar 5 numeros nas hora escolhidas quando chegar a hora do sorteio 
# Guardar um json assim para consultar:
# Se ganhou: True
# Se perdeu: False
# Sorteia 5 numeros em 3 em 3 hora
# Se Ainda nao chegou a hora: Pendente
# na versao 2.0 Tera organizacao E vamos premia os vencedores
# Deve permitir agendar sorteios dos dias seguintes
'''
dados_sorteio = {

"codigo": s$!7#84x0Jk@Z,
"Hora_do_sorteio": 10:00,
"numeros_escolhidos": 2, 4, 6,6,
"Emissao": "9:56",
"Ganhou": "Pendente"
}


'''
