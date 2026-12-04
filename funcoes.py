import json
import os
import random
import hashlib
import time
from rich.console import Console
from rich import print
import getpass
premios = {"Meu premio1":"um ingresso para assistir jogo de Robos.Oferta da Robofootball",
"Meu premio2":"um lugar para comandar Robos e participar num torneio",
"Meu premio3":"um lugar para comandar Robos durante um ano em todos campeonatos Amador",
"Meu premio4": "um Robo e participar para comandar Robos em um campeonato durante um mes (Oferta do Zeny Ceo da Robofootball e dono)",
"Meu premio5": "muitos premios como : Um carro da Tesla (Oferta do Elon musk Ceo da Tesla e dono) Um robo teu e Ter uma formacao para Ser jogador e comandar Robos, e Com direito a manutencao durante 4 campeonatos Oferta do Zeny Ceo da Robofootball e dono"

}

SORTEIOS = "sorteios.json"
from datetime import datetime
#hora_atual = datetime.now().hour
#minuto_atual = datetime.now().minute
ARQUIVO = "dados_lotaria.json"

def carregar_sorteios():
   if not os.path.exists(SORTEIOS):
      return {"numeros": []}
      
   with open(SORTEIOS, "r", encoding="utf-8") as numeros:
      try:
         numeros = json.load(numeros)

      except json.JSONDecodeError:
         return {"numeros": []}
   if not isinstance(numeros, dict):
      return {"numeros": []}
   
   return numeros


def carregar_dados():
   if not os.path.exists(ARQUIVO):
      return {"dados":[]}

   with open(ARQUIVO, "r", encoding="utf-8") as arquivo:


      try:
         dados = json.load(arquivo)
      except json.JSONDecodeError:
         return {"dados": []}
   if not isinstance(dados, dict):
      return {"dados":[]}
   return dados   

dados = carregar_dados()


def salvar_dados(dados):
   with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
      json.dump(dados, arquivo)



def ajuda():

   print(f"""
{"[yellow]"}Dica de sorteio{"[/]"}: Sorteiamos 5 numeros em 3 em 3 horas
{"[yellow]"}Como Agendar{"[/]"}: Se desejas jogar clica no menu o numero 2 e mete os dados do seu sorteio e a nossa aplicacao vai gerar um codigo de 13 caracteres este codigo voce ira usar para consultar

{"[red]"}ATENCAO:
Nao permitimos Agendar Um sorteio quando a hora desejada passar{"[/]"}
{"[green]"}
As Horas Dos sorteios sao:
Primeiro: 10:00
Segundo:13:00
Terceiro:16:00
Quarto e ultimo do dia: 19:00

{"[blue]"}Premios Disponiveis:{"[/]"}

Se acertares 1 numero Voce ganhara um ingresso para assistir jogo de Robos.Oferta da Robofootball
Se acertares 2 numeros voce ganhara um lugar para comandar Robos e participar num torneio
Se acertares 3 numeros  voce ganhara Um lugar para comandar Robos durante um ano em todos campeonatos Amador
Se acertares 4 Voce ganhara um Robo e participar para comandar Robos em um campeonato durante um mes (Oferta do Zeny Ceo da Robofootball e dono)
Se acertares 5 Voce ira ganhar muitos premios como : Um carro da Tesla (Oferta do Elon musk Ceo da Tesla e dono) Um robo teu e Ter uma formacao para Ser jogador e comandar Robos, e Com direito a manutencao durante 4 campeonatos Oferta dos mesmo""")



def consultar_lotaria():
   
   codigo = input("Digite o seu codigo 'voltar':").strip()
   os.system("clear")
   total = 0
   if codigo == "voltar":
      os.system("clear")
      return
   registros_encontrados = None
   if  len(codigo) == 13:
       
       for dados1 in dados["dados"]:
          if codigo == dados1["codigo"]:
           registros_encontrados = dados1        

           break
           
       
       if registros_encontrados  is not None: 
          
          print(f"Emissao: {registros_encontrados['Emissao']}")
          print(f"Sorteio das: {registros_encontrados['Sorteio das']}:00")
          print(f"Valor Apostado: {registros_encontrados['Valor Apostado']}")
          print(f"codigo: {registros_encontrados['codigo']}")
          print(f"numeros_escolhidos: {registros_encontrados['numeros_escolhidos']}")


          sorteios_numeros = carregar_sorteios()
          hora_user = registros_encontrados["Sorteio das"]
                  
          encontrei_hora = None
          for sorteio in sorteios_numeros["numeros"]:
                  if sorteio["Data dos sorteios"] == hora_user:
                    encontrei_hora = sorteio
                    break

          if encontrei_hora is not None:

                 
                 numeros = encontrei_hora["sorteios"]
 
                 for num in numeros:
                  for num_choose in registros_encontrados["numeros_escolhidos"]:
                     if num_choose == num:
                        total += 1
                     


                 if total == 1: 
                  registros_encontrados["ganhou"] = f"{premios['Meu premio1']}"
                  print(f"[green]Ganhou: {registros_encontrados["ganhou"]}[/]")
                  print(f"Os numeros  sorteiados foram: {encontrei_hora["sorteios"]}")
                  print(f"Acertaste: {total}")
                  salvar_dados(dados)

                 elif total == 2:
                  registros_encontrados["ganhou"] = f"{premios['Meu premio2']}"
                  print(f"[green]Ganhou: um {registros_encontrados["ganhou"]}[/]")
                  print(f"Os numeros  sorteiados foram: {encontrei_hora["sorteios"]}")      
                  print(f"Acertaste: {total}")
                  salvar_dados(dados)

                 elif total == 3:
                  registros_encontrados["ganhou"] = f"{premios['Meu premio3']}"
                  print(f"[green]Ganhou {registros_encontrados["ganhou"]}[/]")
                  print(f"Os numeros  sorteiados foram: {encontrei_hora["sorteios"]}")
                  print(f"Acertaste: {total}")         
                  salvar_dados(dados)

                 elif total == 4:
                  registros_encontrados["ganhou"] = f"{premios["Meu premio4"]}"
                  print(f"[green]Ganhou {registros_encontrados["ganhou"]}[/]")
                  print(f"Os numeros  sorteiados foram: {encontrei_hora["sorteios"]}")
                  print(f"Acertaste: {total}")                      
                  salvar_dados(dados)

                 elif  total == 5:
                  registros_encontrados["ganhou"]= f"{premios["Meu premio5"]}"
                  print(f"[green]Ganhou {registros_encontrados["ganhou"]}[/]")
                  print(f"Os numeros  sorteiados foram: {encontrei_hora["sorteios"]}")
                  print(f"Acertaste: {total}")
                  salvar_dados(dados)

                 else:
                  registros_encontrados["ganhou"] = "[red]Voce perdeu nao acertou nenhum.[/]"
                  print(f"[red]{registros_encontrados["ganhou"]}[/]")
                  print(f"Os numeros  sorteiados foram: {encontrei_hora["sorteios"]}")
                  print(f"Acertaste: [red]nenhum[/]")
                  salvar_dados(dados)   

          else:
                 print("Pendente.")
       else:       
        print("Codigo errado.")

   else:
    print("Apenas codigos de 13 caracteres.") 
    

def resultado(valor, hora):
   hora_atual1 = datetime.now().hour
   numero = escolher_numero()
   
   codigo = codigo_consulta()

   processar()   
   os.system("clear")
   minuto = datetime.now().minute
   
   novo_registro = {
      "Emissao": f"{hora_atual1}:{minuto}",
      "Sorteio das": hora ,
      "Valor Apostado": valor,
      "codigo": codigo,
      "numeros_escolhidos": numero,
   }
   
   
   for chave, valor1 in novo_registro.items():
      print(f"{chave}: {valor1}")
   dados["dados"].append(novo_registro)
   salvar_dados(dados)

# Simula gerar um codigo   
def codigo_consulta():
    Alfa = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numeros = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    simbolos = ['!', '#',  '@', '$']
    
    
    while True: 
     codigo_existe = False
     letras = random.sample(Alfa, 5)
     digitos = random.sample(numeros, 4)
     caracteres_especiais = random.sample(simbolos, 4)
     
     
     codigo = letras + digitos + caracteres_especiais
     random.shuffle(codigo)
     codigo_str = ''.join(codigo)
     
     for registro in dados["dados"]:
        if registro["codigo"] == codigo_str:
           codigo_existe = True
           break

     if codigo_existe:
        continue
     else:
        return codigo_str       
        
        




def ver_jogadores():
   senha = ["844be8bf3b4e91b1c5235acf51aa1496f0b82db1a9d183888c3b9e9577af777e"]

   senha_user = getpass.getpass("Digite a senha 'voltar':").strip().lower()
   if senha_user == "voltar":
      os.system("clear")
      return
   code = senha_user.encode("utf-8")
   hash = hashlib.sha256(code).hexdigest()

   if hash in senha:
    if not dados["dados"]:
      print("Sem resultado.")
    else:
      quantidade = len(dados["dados"])
      if quantidade <= 5:
         msg = f"Apenas jogaram {quantidade} Jogadores  "
         print(msg)
      else:
         print(f"Muito bem temos {quantidade} jogadores")
   else:
      print("nao tem permissao para visualizar estes dados.")         


def processar():
   console = Console()

   with console.status(
      "Gerando um codigo de consulta...",
      spinner="dots"
   ):
      time.sleep(2)






def escolher_numero():
  contador = 0
  numeros_permitidos = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90]
  numeros_escolidos = []
  while  contador < 5:
   numero = input("Digite os numeros:").strip()

   if numero.isdigit():
     numero = int(numero)
     if numero not in numeros_permitidos:
      print("Este numero nao eh valido apenas de 1 a 90")
     else:
        
        if numero in numeros_escolidos:
           print("nao pode repetir.")
           continue
        else:
         numeros_escolidos.append(numero)
         contador += 1


   else:
      print("Apenas numeros inteiros.")
  
  else:
     return numeros_escolidos