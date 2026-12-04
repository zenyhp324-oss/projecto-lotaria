SORTEIOS = "sorteios.json"
import os
import json

import random
import time
from datetime import datetime


def carregar_sorteios():
   if not os.path.exists(SORTEIOS):
      return {
         "numeros": [

         ]
      }

   with open(SORTEIOS, "r", encoding="utf-8") as numeros:
      try:
         numeros = json.load(numeros)

      except json.JSONDecodeError:
         return {
            "numeros": [

            ]
         }
   if not isinstance(numeros, dict):
      return {
         "numeros": [

         ]
      }
   
   return numeros


def save_num(numeros_mechidos):
   with open(SORTEIOS, "w", encoding="utf-8") as numeros_sorteiados:
      json.dump(numeros_mechidos, numeros_sorteiados)

dados = carregar_sorteios()

def sorteia_5_numeros():
 while True: 
  horarios = [20, 13, 16, 19]
  
  
  hora_atual = datetime.now().hour
  minuto = datetime.now().minute
  
  if hora_atual in horarios and minuto == 0:
    numeros_sorteiados = random.sample(range(1, 91), 5)
    print(f"Sorteio das: {hora_atual} ja esta no ar.")
    return numeros_sorteiados
  time.sleep(1)  
  
  


numeros = sorteia_5_numeros()
ano = datetime.now().year
mes = datetime.now().month
dia = datetime.now().day
hora = datetime.now().hour


novos_sorteios = {
   "Data dos sorteios":f"{dia} {mes} {ano} {hora}",
   "sorteios": numeros,
   
   } 
 
 

dados["numeros"].append(novos_sorteios)
save_num(dados)
 
 

