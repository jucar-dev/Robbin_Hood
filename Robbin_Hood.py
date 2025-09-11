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

class Player:                                                                       #Clase jugador
  def __init__(self, name, handicap, brands):
    self.name = name
    self.handicap = handicap
    self.brands = brands
    self.holes = []
    self.scores = []
    self.putts = []
    self.scores_round = []
    self.putts_round = []

  def score(self, hole, score_hole, putts):                                         #Agregar el score de cada hoyo con los putts
    self.holes.append(hole)
    self.scores.append(score_hole)
    self.putts.append(putts)

  def scores_gross(self):                                                           #Llenar la tarjeta con el score gross
    self.scores_round = [0 for i in range(18)]
    self.putts_round  = [0 for i in range(18)]
    
    for i, hole in enumerate(self.holes):
        self.scores_round[hole-1] = self.scores[i]
        self.putts_round[hole-1]  = self.putts[i]

  def scores_neto(self, golfer):                                                    #Llenar la tarjeta con el score neto
    
    camp_brands = {
      "Azules" :      m_blue,
      "Blancas" :     m_white,
      "Rojas" :       m_red,
      "Amarillas" :   m_yellow
    }

    advantages = camp_brands.get(self.brands)

    points = max(0, self.handicap)

    for i in range(points):
      strokes = (i % 18) + 1
      pos = advantages.index(str(strokes))
      if self.scores_round[pos] > 0:
        self.scores_round[pos] -= 1

  def show_round(self):
    sum_sr1 = sum(self.scores_round[:9])
    sum_sr2 = sum(self.scores_round[9:])
    sum_st = sum_sr1 + sum_sr2

    sum_pr1 = sum(self.putts_round[:9])
    sum_pr2 = sum(self.putts_round[9:])
    sum_pt = sum_pr1 + sum_pr2   
    
    score_str = list(map(str, self.scores_round))
    putts_str = list(map(str, self.putts_round))
    card = []

    camp =     [" HOLE |" + "".join(f" {i:<2}|"for i in range(1, 10)) + " TOTAL |" + "".join(f" {i:<3}|"for i in range (10, 19)) +" TOTAL | SCORE |"]
    p_score  = ["SCORE |" + "".join(f" {i:<2}|"for i in score_str[:9]) + f"   {sum_sr1:<3} |" + "".join(f" {i:<2} |"for i in score_str[9:])+ f"   {sum_sr2:<3} |" + f"   {sum_st:<3} |"]
    p_putts =  ["PUTTS |" + "".join(f" {i:<2}|"for i in putts_str[:9]) + f"   {sum_pr1:<3} |" + "".join(f" {i:<2} |"for i in putts_str[9:])+ f"   {sum_pr2:<3} |" + f"   {sum_pt:<3} |"]

    card.append(camp)
    card.append(p_score)
    card.append(p_putts)

    for j in card:
      print(j)    

def number_players(number):  
  golfer = []  
  for i in range (number):
    os.system("cls")
    print(f"Cantidad de Golfistas {number}")
    print(f"Jugador {i+1}")
    name = input("Ingrese el nombre del jugador: ")
    handicap = number_verification("Ingrese el handicap del jugador: ", -5, 40)
    brands = number_verification(distance_menssage, 1, 4)
    player = Player(name.capitalize(), handicap, distance[brands-1])
    golfer.append(player)

  return golfer

def score_players(golfer):
  for player in golfer:
    os.system("cls")
    print(f"Jugador {player.name}")
    hole = number_verification("Ingrese el hoyo que esta jugando: ", 1, 18)
    score = number_verification("Ingrese la cantidad de golpes del hoyo (maximo 9): ", 0, 9)
    putts = number_verification("Ingrese la cantidad de putts: ", 0, 9)
    player.score(hole, score, putts)
  
def number_verification(menssage, value_min = None, value_max = None):
  while True:
    try:
      number = int(input(menssage))
      if value_max is not None and value_min is not None:
        if value_min <= number <= value_max:
          break
        else:
          print(f"Ingrese un valor entero entre {value_min} y {value_max}")
      else:
        break
    except ValueError:
      print("Ingrese un valor numerico")

  return number      

def star_game(golfer):
  while True:
    print(options_menssage)
    option = number_verification("Ingrese la opcion que desea realizar: ", 1, 3)
    if option == 1:
      score_players(golfer)
    elif option == 2:
      for player in golfer:
        os.system("cls")
        print(f"  Jugador {player.name}")
        player.scores_gross()
        player.show_round()
    elif option == 3:
      for player in golfer:
        os.system("cls")
        print(f"  Jugador {player.name}")
        player.scores_gross()
        player.scores_neto(golfer)
        player.show_round()

if __name__ == "__main__":

  player_number = number_verification("Ingrese el numero de jugadores (maximo 4): ", 1, 4)
  
  golfer = number_players(player_number)
  i = 1;
  os.system("cls")
  for j in golfer:
    print(f"Jugador {i}\nNombre: {j.name} \nHandicap: {j.handicap} \nMarcas: {j.brands}\n")
    i+=1 
  star_game(golfer)
  
  