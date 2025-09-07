from algo import naive_search
from algo import knuth_morris_pratt
from algo import boyer_moore_bad_char #, boyer_moore_good_suffix
#from algo boyer_moore_horspool
from DM1 import GridReader,fichier
from DM2 import GridRunner
class GridSolver:
    def __init__(self, fname:str, meth:callable):
        self.grilles = GridReader(fname)
        self.search = meth
    
    def solve_grid(self, grid_number):
        if not self.grilles.verify(grid_number):
            return ([], {})

        grid = self.grilles.grid(grid_number)
        words = self.grilles.words(grid_number)
        size = self.grilles.size(grid_number)[0]  # Assuming square grid

        runner = GridRunner(size)
        runner.all_paths()

        unused_letters = []
        found_words = {}

        for start, orientations in runner.orient.items():
            for direction, path_info in orientations.items():
                path = path_info['path']
                word = ''.join(grid[y][x] for x, y in path)

                for target_word in words:
                    result = self.search(word, target_word.lower())
                    if result != -1:
                        found_words[target_word.upper()] = (path[result], tuple(-x for x in direction))

        used_positions = set()
        for word, (start, direction) in found_words.items():
            for i in range(len(word)):
                used_positions.add((start[0] + i * direction[0], start[1] + i * direction[1]))

        for y in range(size):
            for x in range(size):
                if (x, y) not in used_positions:
                    unused_letters.append((grid[y][x].upper(), (x, y)))

        return (unused_letters, found_words)

if __name__ == "__main__":
    naive_solver = GridSolver(fichier, naive_search)
    sortie = naive_solver.solve_grid(2)
    print(sortie)