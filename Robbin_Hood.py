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
    print(f"Jugador {i+1}")
    name = input("Ingrese el nombre del jugador: ")
    handicap = verify_number(0,1,0)
    brands = verify_number(0, 0, 1)
    player = Player(name.capitalize(), handicap, distange[brands-1])
    golfer.append(player)

  return golfer

def score_players(player):
  print(f"Por favor, Ingrese el score del jugador {player}")
  hole = int(input("Ingrese el hoyo: "))
  score = int(input("Ingrese el score: "))
  puts = int(input("Ingrese los puts: "))
  
def verify_number(golfer, handicap, blands):

  if golfer != 0:
    menssage = "Por favor, ingrese el número de jugadores (máximo 4): "
    option = True
  elif handicap != 0:
    menssage = "Por favor, ingrese el handicap del jugador: "
    option = False
  elif blands != 0:
    menssage = distange_menssage
    option = True

  while True:
    try:
      number = int(input(menssage))
      if option:
        if 1 <= number <= 4:
          break
        else:
          print("\nEl número debe estar entre 1 y 4. Intente de nuevo.")
      else:
        break
    except ValueError:
      print("\nPor favor ingrese un valor numerico entero")

  return number
      

if __name__ == "__main__":

  player_number = verify_number(1, 0, 0)
  
  game = number_players(player_number)
  i = 1;
  for golfer in game:
    print(f"\nJugador {i}\nNombre: {golfer.name} \nHandicap: {golfer.handicap} \nMarcas: {golfer.brands}")
    i+=1