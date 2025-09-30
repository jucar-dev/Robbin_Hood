import os

distance_menssage = """
1. Azules
2. Blancas
3. Rojas
4. Amarillas

Por favor, escoja el numero correspondiente a las marcas de las que juega el golfista: """

options_menssage = """
1. Agregar Score
2. Ver Score Gross
3. Ver Score Neto
"""

distance = ["Azules", "Blancas", "Rojas", "Amarillas"]


m_blue =  ["18","14","6","16","10","2","4","8","12","17","7","3","9","1","11","5","13","15"]

m_white = ["18","14","6","16","10","2","4","8","12","17","7","3","13","1","15","11","5","9"]

m_yellow =["16","6","14","18","12","2","4","8","10","17","11","3","7","13","1","5","9","15"]

m_red =   ["14","10","4","6","18","12","2","16","8","13","15","3","1","9","7","5","17","11"]

#---------------------------------------------------------------------------------------------------------------------------------------------------
class Player:                                               #Clase jugador
  def __init__(self, name, handicap, brands):
    self.name = name
    self.handicap = handicap
    self.brands = brands
    self.holes = []
    self.scores = []
    self.putts = []
    self.scores_round = []
    self.putts_round = []

#---------------------------------------------------------------------------------------------------------------------------------------------------
  def score(self, hole, score_hole, putts):                 #Agregar el score de cada hoyo con los putts
    self.holes.append(hole)
    self.scores.append(score_hole)
    self.putts.append(putts)

#---------------------------------------------------------------------------------------------------------------------------------------------------
  def scores_gross(self):                                   #Llenar la tarjeta con el score gross
    self.scores_round = [0 for i in range(18)]              #llena la lista con "0"
    self.putts_round  = [0 for i in range(18)]

    for i, hole in enumerate(self.holes):                   #Recorre los hoyos que ingrese el usuario devolviendo 2 valores i el indice, hole el valor
        self.scores_round[hole-1] = self.scores[i]          #En la posicion del hoyo -1 (por la lista) se escribe el score que ingreso el usuario 
        self.putts_round[hole-1]  = self.putts[i]

#---------------------------------------------------------------------------------------------------------------------------------------------------
  def scores_neto(self):                                    #Llenar la tarjeta con el score neto
    
    camp_brands = {                                         #Crea un diccionario con el indice segun la marca y la lista de las ventajas por hoyo
      "Azules" :      m_blue,
      "Blancas" :     m_white,
      "Rojas" :       m_red,
      "Amarillas" :   m_yellow
    }

    advantages = camp_brands.get(self.brands)              #Guarda en la variable advantages las ventajas corresponientes de cada jugador

    points = max(0, self.handicap)                         #Guarda el handicap, y en caso de ser menor a 0 sera 0

    for i in range(points):                                #For para recorrer el handicap 
      strokes = (i % 18) + 1                               #Se realiza el modulo de cada recorrido y se le suma 1 para determinar en que hoyo tiene ventaja
      pos = advantages.index(str(strokes))                 #Retorna la posicion correspondiente a cada ventaja
      if self.scores_round[pos] > 0:                       #Evalua que el score sea diferente de 0 de ser asi le resta el valor correspondiete 
        self.scores_round[pos] -= 1

#---------------------------------------------------------------------------------------------------------------------------------------------------
  def show_round(self):
    sum_sr1 = sum(self.scores_round[:9])                   #Toma los valores de 0 a 9 de los scores 
    sum_sr2 = sum(self.scores_round[9:])                   #Toma los valores de 10 a 18 de los scores
    sum_st = sum_sr1 + sum_sr2                             #Suma el valor gross

    sum_pr1 = sum(self.putts_round[:9])                    #Toma los valores de 0 a 9 de los putts
    sum_pr2 = sum(self.putts_round[9:])                    #Toma los valores de 10 a 18 de los putts
    sum_pt = sum_pr1 + sum_pr2                             #Suma el valor de los putts
    
    score_str = list(map(str, self.scores_round))          #Convierte en una lista de str los valores de cada ronda
    putts_str = list(map(str, self.putts_round))           #Convierte en una lista de str los valores de los puts
    card = []

    #Imprime la tarjeta en un formato estatico que permite concatenar el valor de los scores y putts sin que se muevan las casillas independientemente de los dijitos
    camp =     [" HOLE |" + "".join(f" {i:<2}|"for i in range(1, 10)) + " TOTAL |" + "".join(f" {i:<3}|"for i in range (10, 19)) +" TOTAL | SCORE |"]
    p_score  = ["SCORE |" + "".join(f" {i:<2}|"for i in score_str[:9]) + f"   {sum_sr1:<3} |" + "".join(f" {i:<2} |"for i in score_str[9:])+ f"   {sum_sr2:<3} |" + f"   {sum_st:<3} |"]
    p_putts =  ["PUTTS |" + "".join(f" {i:<2}|"for i in putts_str[:9]) + f"   {sum_pr1:<3} |" + "".join(f" {i:<2} |"for i in putts_str[9:])+ f"   {sum_pr2:<3} |" + f"   {sum_pt:<3} |"]

    card.append(camp)
    card.append(p_score)
    card.append(p_putts)

    for j in card:                                         #Imprime la tarjeta que va llenando
      print(j)    

#---------------------------------------------------------------------------------------------------------------------------------------------------
#Verifica si es un valor numerico valido, resive el mensaje que se imprime los valores minimos y maximos permitidos que ingresa el usuario
def number_verification(menssage, value_min = None, value_max = None):                  
  while True:
    try:
      number = int(input(menssage))                                           #Solicita el numero con el mensaje que recibe la funcion
      if value_max is not None and value_min is not None:
        if value_min <= number <= value_max:                                  #Evalua que el numero se encuentre dentro del rango
          break
        else:
          print(f"Ingrese un valor entero entre {value_min} y {value_max}")
      else:
        break
    except ValueError:                                                        #En caso de no ingresar un valor valido imprime 
      print("Ingrese un valor numerico")

  return number

#---------------------------------------------------------------------------------------------------------------------------------------------------
#Determina la cantidad de jugadores para la ronda
def number_players(number):  
  golfer = []  
  for i in range (number):
    os.system("cls")
    print(f"Cantidad de Golfistas {number}")
    print(f"Jugador {i+1}")
    name = input("Ingrese el nombre del jugador: ")
    handicap = number_verification("Ingrese el handicap del jugador: ", -5, 40)
    brands = number_verification(distance_menssage, 1, 4)
    player = Player(name.capitalize(), handicap, distance[brands-1])              #Crea un objeto Jugador con las especificaciones que ingresa el usuario
    golfer.append(player)                                                         #Apila los jugadores creados en una lista 

  return golfer                                                                   #Retorna la lista de objetos

#---------------------------------------------------------------------------------------------------------------------------------------------------
#Funcion donde comienza el juego
def star_game(golfer):
  while True:
    print(options_menssage)
    option = number_verification("Ingrese la opcion que desea realizar: ", 1, 3)
    if option == 1:                                                               #Agrega scores a la tarjeta
      score_players(golfer)                                                       #Se envia la lista de objetos a la funcion
    elif option == 2: 
      os.system("cls")                                                            #Se imprime los scores gross
      for player in golfer:                                                       #Recorre la lista de objetos        
        print(f"  Jugador: {player.name}")                                        #Imprime cada jugador de la lista
        player.scores_gross()                                                     #Llama al metodo para almacenar scores
        player.show_round()                                                       #Llama al metodo para mostrar la tarjeta
    elif option == 3:                                                             #Se impime los scores neto
      os.system("cls")                                                           
      for player in golfer:
        print(f"  Jugador: {player.name}")
        player.scores_gross()                                                     #Llama al metodo para restar la cantidad de golpes segun el handicap
        player.scores_neto()                                                      #Llena la tarjeta con los valores ingresados
        player.show_round()                                                       #Imprime la ronda neto

#---------------------------------------------------------------------------------------------------------------------------------------------------
#Funcion que pide los datos del hoyo que quiere llenar el jugador
def score_players(golfer):
  for player in golfer:                                                                           #Recorre la lista de objetos
    os.system("cls")
    print(f"Jugador {player.name}")
    hole = number_verification("Ingrese el hoyo que esta jugando: ", 1, 18)                       #Almacena el hoyo que esta jugando
    score = number_verification("Ingrese la cantidad de golpes del hoyo (maximo 9): ", 0, 9)      #Almacena el score
    putts = number_verification("Ingrese la cantidad de putts: ", 0, 9)                           #Almacena los putts
    player.score(hole, score, putts)                                                              #envia al metodo score los valoes ingresados

#---------------------------------------------------------------------------------------------------------------------------------------------------
#Funcion principal
if __name__ == "__main__":

  player_number = number_verification("Ingrese el numero de jugadores (maximo 4): ", 1, 4)
  
  golfer = number_players(player_number)
  os.system("cls")
  for i, player in enumerate(golfer):
    print(f"Jugador {i+1}\nNombre: {player.name} \nHandicap: {player.handicap} \nMarcas: {player.brands}\n")

  star_game(golfer)