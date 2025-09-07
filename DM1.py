fichier = "mots_meles.txt"

class GridReader:
    def __init__(self, f: str, bavard: bool=False):
        self.f = []
        self.data=[]
        try:
            with open(f, "r") as data:
                contenu = data.read().strip().split("\n\n")  # Sépare les grilles par bloc
                for bloc in contenu:
                    lignes = bloc.strip().split("\n")
                    bloc_data=self.__determiner_bloc(lignes)
                    for bloc in bloc_data:
                        if bloc == []:  
                            continue
                        mot_grille_solution=self.__recuperaation_mots(bloc)
                        solution=[]
                        mot=mot_grille_solution[0].split()
                        gride= mot_grille_solution[1].split()
                        line=len(gride)
                        column=len(gride[0])
                        if len(mot_grille_solution)==3:
                            solution=mot_grille_solution[2].split()
                        self.data.append({
                                "words": list(map(lambda x: x.upper() if isinstance(x, str) else x, mot)),
                                "grid": list(map(lambda x: x.upper() if isinstance(x, str) else x, gride)),
                                "line": list(map(lambda x: x.upper() if isinstance(x, str) else x, line)),
                                "column": list(map(lambda x: x.upper() if isinstance(x, str) else x, column)),
                                "solution": list(map(lambda x: x.upper() if isinstance(x, str) else x, solution))
                            })
                if bavard:
                        print(f"mots trouvées")
        except FileNotFoundError:
            print(f"pas bon")
        except Exception as e:
            print('pas trouver')
    def __determiner_bloc(self,lignes:list):    ##des fonctions privee utilise pour le bon fonctionnement de la classe
        bloc_data=[]
        nombre=0
        for x in range(nombre,len(lignes)):
                    tab=[]
                    for y in range(nombre,len(lignes)):
                        if lignes[y] =="# ****":
                            tab.append(lignes[y])
                            nombre+=1
                            break
                        else:
                            tab.append(lignes[y])
                            nombre+=1
                    bloc_data.append(tab)
        return bloc_data
    def __recuperaation_mots(self,bloc_data_index):
        mot_grille_solution=[]
        for x in range(1,len(bloc_data_index)):
            if (bloc_data_index[x]=="# mots" or 
            bloc_data_index[x]=="# grille" or 
            bloc_data_index[x]=="# ****" or
            bloc_data_index[x]=="# solution"):
                continue
            else:
                mot_grille_solution.append(bloc_data_index[x])
        return mot_grille_solution
    def get_sample(self, index: int) -> dict:
        return self.data[index] if 0 <= index < len(self.data) else {}

    def words(self, index: int) -> list:
        return self.data[index].get("words", []) if 0 <= index < len(self.data) else []

    def grid(self, index: int) -> list:
        return self.data[index].get("grid", []) if 0 <= index < len(self.data) else []

    def size(self, index: int) -> tuple:
        if 0 <= index < len(self.data):
            return (self.data[index]["line"], self.data[index]["column"])
        return (-1, -1)

    def solution(self, index: int) -> list:
        return self.data[index].get("solution", []) if 0 <= index < len(self.data) else []

    def verify(self, index: int) -> bool:
        if not (0 <= index < len(self.data)):
            print("Grille inexistante.")
            return False

        sample = self.data[index]
        line, column = sample["line"], sample["column"]
        grid = sample["grid"]
        words = sample["words"]

        # Vérification dimensions
        if not all(len(row) == column for row in grid):
            print("Erreur : La grille n'a pas des dimensions cohérentes.")
            return False

        # Vérification taille des mots
        somme_tailles = sum(len(mot) for mot in words)
        lettres_grille = line * column

        for mot in words:
            print(f"Mot '{mot}' - Taille : {len(mot)}")

        print(f"Somme des tailles des mots : {somme_tailles}")
        print(f"Nombre total de lettres dans la grille : {lettres_grille}")

        if any(len(mot) > max(line, column) for mot in words):
            print("Erreur : Un mot est trop grand pour la grille.")
            return False

        return True
    d= {'words': 'words', 'line': 'line', 'column':'column', 'solution':'solution'}
    def acces(d:dict, val:any):
        if 'clef' in d: return d['clef']
        else: return val
        r = d[clef] if clef in d else val



if __name__ == "__main__":
    g = GridReader(fichier)
    print(len(g.data))
    print(g.get_sample(5))
    print(g.get_sample(-1))
    print(g.verify(-1))
    print(g.grid(3))
    print(g.words(3))
    print(g.size(3))
    print(g.verify(3))