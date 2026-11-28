import itertools
import random


class Minesweeper():
    """
    Minesweeper game representation
    """

    def __init__(self, height=8, width=8, mines=8):

        # Set initial width, height, and number of mines
        self.height = height
        self.width = width
        self.mines = set()

        # Initialize an empty field with no mines
        self.board = []
        for i in range(self.height):
            row = []
            for j in range(self.width):
                row.append(False)
            self.board.append(row)

        # Add mines randomly
        while len(self.mines) != mines:
            i = random.randrange(height)
            j = random.randrange(width)
            if not self.board[i][j]:
                self.mines.add((i, j))
                self.board[i][j] = True

        # At first, player has found no mines
        self.mines_found = set()

    def print(self):
        """
        Prints a text-based representation
        of where mines are located.
        """
        for i in range(self.height):
            print("--" * self.width + "-")
            for j in range(self.width):
                if self.board[i][j]:
                    print("|X", end="")
                else:
                    print("| ", end="")
            print("|")
        print("--" * self.width + "-")

    def is_mine(self, cell):
        i, j = cell
        return self.board[i][j]

    def nearby_mines(self, cell):
        """
        Returns the number of mines that are
        within one row and column of a given cell,
        not including the cell itself.
        """

        # Keep count of nearby mines
        count = 0

        # Loop over all cells within one row and column
        for i in range(cell[0] - 1, cell[0] + 2):
            for j in range(cell[1] - 1, cell[1] + 2):

                # Ignore the cell itself
                if (i, j) == cell:
                    continue

                # Update count if cell in bounds and is mine
                if 0 <= i < self.height and 0 <= j < self.width:
                    if self.board[i][j]:
                        count += 1

        return count

    def won(self):
        """
        Checks if all mines have been flagged.
        """
        return self.mines_found == self.mines


class Sentence():
    """
    Logical statement about a Minesweeper game
    A sentence consists of a set of board cells,
    and a count of the number of those cells which are mines.
    """

    def __init__(self, cells, count):
        self.cells = set(cells) #(x,y) coord pair
        self.count = count #how many are definitely mines?

    def __eq__(self, other):
        return self.cells == other.cells and self.count == other.count

    def __str__(self):
        return f"{self.cells} = {self.count}"

    def known_mines(self):
        """
        Returns the set of all cells in self.cells known to be mines.
        """
        if self.count == len(self.cells):
            return self.cells.copy() #if # of cells == # of mines, all must be mines
        return set() #return empty set, idk which for sure are mines

        
    def known_safes(self):
        """
        Returns the set of all cells in self.cells known to be safe.
        """
        if self.count == 0: #all must be safe. if not... none are safe
            return self.cells.copy()
        return set()
        
    def mark_mine(self, cell):
        """
        Updates internal knowledge representation given the fact that
        a cell is known to be a mine.
        """
        if cell in self.cells:
            self.cells.remove(cell) #is known, so removed
            self.count-=1   #since removed and is known mine, 1 less mine

    def mark_safe(self, cell):
        """
        Updates internal knowledge representation given the fact that
        a cell is known to be safe.
        """
        if cell in self.cells:
            self.cells.remove(cell)


class MinesweeperAI():
    """
    Minesweeper game player
    """

    def __init__(self, height=8, width=8):

        # Set initial height and width
        self.height = height
        self.width = width

        # Keep track of which cells have been clicked on
        self.moves_made = set()

        # Keep track of cells known to be safe or mines
        self.mines = set()
        self.safes = set()

        # List of sentences about the game known to be true
        self.knowledge = []

    def mark_mine(self, cell):
        """
        Marks a cell as a mine, and updates all knowledge
        to mark that cell as a mine as well.
        """
        self.mines.add(cell)
        for sentence in self.knowledge:
            sentence.mark_mine(cell)

    def mark_safe(self, cell):
        """
        Marks a cell as safe, and updates all knowledge
        to mark that cell as safe as well.
        """
        self.safes.add(cell)
        for sentence in self.knowledge:
            sentence.mark_safe(cell)

    def add_knowledge(self, cell, count):
        """
        Called when the Minesweeper board tells us, for a given
        safe cell, how many neighboring cells have mines in them.

        This function should:
            1) mark the cell as a move that has been made
            2) mark the cell as safe
            3) add a new sentence to the AI's knowledge base
               based on the value of `cell` and `count`
            4) mark any additional cells as safe or as mines
               if it can be concluded based on the AI's knowledge base
            5) add any new sentences to the AI's knowledge base
               if they can be inferred from existing knowledge
        """
        #1
        self.moves_made.add(cell)
        #2
        self.mark_safe(cell)
        #3, finding neighbors
        neighbors = set()

        for i in range(cell[0] - 1, cell[0] + 2): #basically x-1,x,x+1; in range() is exclusive of right val
            for j in range(cell[1] - 1, cell[1] + 2): #basically y-1,y,y+1; in range() is exclusive of right val

            
                if 0 <= i < self.height and 0 <= j < self.width: #if in boundaries

                    if (i, j) == cell: #re loop if is clicked cell
                        continue
                    if (i, j) in self.mines: #re loop if known
                        count -= 1
                    elif (i, j) in self.safes: #re loop if known
                        continue
                    else:
                        neighbors.add((i, j))

        if neighbors: #if there is stuff in neighbors
            sentence = Sentence(neighbors, count)
            if sentence not in self.knowledge: #if it's new and therefore useful
                self.knowledge.append(sentence)

        #4, updating knowledge with new sentences

        loop = True #while loop so that it infers everything. new inferences actively generated during this process.
        while loop:

            new_mines = set()
            new_safes = set()

            for sentence in self.knowledge:
                new_mines.update(sentence.known_mines()) #sentence is object of class Sentence which has methods known_mines and known_safes
                new_safes.update(sentence.known_safes()) #add all known stuff for specific sentence

            new_mines -= self.mines #take away known
            new_safes -= self.safes

            for mine in new_mines:
                self.mark_mine(mine)

            for safe in new_safes:
                self.mark_safe(safe)

            self.knowledge = [
                sentence for sentence in self.knowledge
                if sentence.cells] #if non empty sentence
            

            #5, repeated inference from sentences
            new_sentences = []

            for sentence1 in self.knowledge:

                for sentence2 in self.knowledge:

                    if sentence1.cells < sentence2.cells: #so things don't go negative

                        difference_cells = sentence2.cells - sentence1.cells #find intersection
                        difference_count = sentence2.count - sentence1.count #must intersection be safe/full of mines?
                        inferred = Sentence(difference_cells, difference_count)
                        if inferred not in self.knowledge and inferred not in new_sentences: #if inferred smth new
                            new_sentences.append(inferred)

            self.knowledge.extend(new_sentences)

            if not new_mines and not new_safes and not new_sentences: #if no changes, nothing new can be inferred so stop looping
                break

            
        


        

    def make_safe_move(self):
        """
        Returns a safe cell to choose on the Minesweeper board.
        The move must be known to be safe, and not already a move
        that has been made.

        This function may use the knowledge in self.mines, self.safes
        and self.moves_made, but should not modify any of those values.
        """
        choices = self.safes-self.moves_made

        if choices:             # in case safe move DNE
            return next(iter(choices)) 
        return None

    def make_random_move(self):
        """
        Returns a move to make on the Minesweeper board.
        Should choose randomly among cells that:
            1) have not already been chosen, and
            2) are not known to be mines
        """
        choices = set()
        for i in range(self.height):
            for j in range(self.width):
                cell = (i,j)
                if cell not in self.moves_made and cell not in self.mines:
                    choices.add(cell)
        if choices:
            return random.choice(list(choices))
        return None
