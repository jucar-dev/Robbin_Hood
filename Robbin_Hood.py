import os
distange_menssage = """
1. Azules
2. Blancas
3. Rojas
4. Amarillas

Por favor, escoja el numero correspondiente a las marcas de las que juega el golfista: """

distange = ["Azules", "Blancas", "Rojas", "Amarillas"]

class Player:
  def __init__(self, name, handicap, brands):
    self.name = name
    self.handicap = handicap
    self.brands = brands

  def score(self, hole, score_hole, puts):
    self.hole = hole
    self.score_hole = score_hole
    self.puts = puts

  def show_round(self):
    print(f"Este es su score en el hoyo {self.hole}: golpes {self.score_hole} puts {self.puts}")

def number_players(number):  
  golfer = []  
  for i in range (number):
    os.system("cls")
    print(f"Cantidad de Golfistas {number}")
    print(f"Jugador {i+1}")
    name = input("Ingrese el nombre del jugador: ")
    handicap = number_verification("Ingrese el handicap del jugador: ")
    brands = number_verification(distange_menssage, 1, 4)
    player = Player(name.capitalize(), handicap, distange[brands-1])
    golfer.append(player)

  return golfer

def score_players(player):
  print(f"Por favor, Ingrese el score del jugador {player}")
  hole = int(input("Ingrese el hoyo: "))
  score = int(input("Ingrese el score: "))
  puts = int(input("Ingrese los puts: "))
  
def number_verification(menssage, value_min = None, value_max = None):
  while True:
    try:
      number = int(input(menssage))
      if value_max is not None and value_min is not None:
        if value_min <= number <= value_max:
          break
        else:
          os.system("cls")
          print(f"Ingrese un valor entero entre {value_min} y {value_max}")
      else:
        break
    except ValueError:
      print("Ingrese un valor numerico")

  return number      

if __name__ == "__main__":

  player_number = number_verification("Ingrese el numero de jugadores (maximo 4): ", 1, 4)
  
  game = number_players(player_number)
  i = 1;
  os.system("cls")
  for golfer in game:
    print(f"Jugador {i}\nNombre: {golfer.name} \nHandicap: {golfer.handicap} \nMarcas: {golfer.brands}")
    i+=1