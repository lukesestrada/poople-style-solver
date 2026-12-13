from collections import deque 
import argparse 
from pathlib import Path

#################################################################################
#                    1) DATA LOADING 
#################################################################################

DATA_DIR = Path(__file__).parent / "data"
WORDS_PATH = DATA_DIR / "enable1_words.txt"
CANDIDATES_PATH = DATA_DIR / "poople_candidates.txt" 

def read_words(path, length=None):
    """Read one word per line -> set of lowercase alphabetic words (optionally of a given length)."""
    with open(path, encoding="utf-8") as f:
        words = {line.strip().lower() for line in f}
    return {w for w in words if w.isalpha() and (length is None or len(w) == length)}


def load_words(goal_word):
    if goal_word == "poop":
        # 4-letter enable1 words plus hand-added Poople words missing from enable1
        return read_words(WORDS_PATH, length=4) | read_words(CANDIDATES_PATH)
    return read_words(WORDS_PATH, length=len(goal_word))

#################################################################################
#                    2) TREE AND NODE CLASSES
#################################################################################

class Node():
    def __init__(self, word: str) -> None:
        self.word = word
        self.children = []
        self.parent = None
        self.depth = 0

class Tree():

    def __init__(self, word: str) -> None:
        self.root = Node(word)
        self.frontier = deque([self.root])

    def add_child(self, parent: Node, child: Node) -> None:
        parent.children.append(child)
        child.parent = parent 
        child.depth = parent.depth + 1 

#################################################################################
#                    3) SEARCH FUNCTION
#################################################################################

def search(start_word: str, goal_word: str, words: set[str]) -> list[str]: 

    #bad input handling 
    if len(start_word) != len(goal_word):
        raise ValueError(f"Start word '{start_word}' must be the same length as {goal_word}.")
    if not start_word.islower() or not goal_word.islower():
        raise ValueError(f"Start word {start_word} and goal word {goal_word} need to be all lower case")
    if start_word not in words:
        raise ValueError(f"Start word '{start_word}' not in word list.")
    if goal_word not in words: 
        raise ValueError(f"Goal word '{goal_word}' not in word list.")

    tree = Tree(start_word)
    seen = set()
    seen.add(start_word)

    while tree.frontier: #while frontier not empty 

        curr_node = tree.frontier.popleft() #get oldest node

        for i in range(len(start_word)): 
            for letter in "abcdefghijklmnopqrstuvwxyz":
                new_word = curr_node.word[0:i] + letter + curr_node.word[i+1:]

                if new_word == goal_word:
                    path = [new_word]

                    #traverse back up path 
                    while not curr_node is None: 
                        path.append(curr_node.word)
                        curr_node = curr_node.parent
                    
                    return path[::-1] 

                elif new_word in words and new_word not in seen:
                    
                    new_node = Node(new_word)
                    tree.add_child(curr_node, new_node)
                    tree.frontier.append(new_node)
                    seen.add(new_word)

    return None # no path found  


#################################################################################
#                    4) CLUSTER EXTRACTION
#################################################################################


#################################################################################
#                    4) INPUT PARSING
#################################################################################

def parse_args(): 
    parser = argparse.ArgumentParser(description="Word bridge solver")
    parser.add_argument("start", help="starting word")
    parser.add_argument("goal", help="word to reach")

    return parser.parse_args()

#################################################################################
#                    5) MAIN
#################################################################################

def main():
    args = parse_args()
    start_word = args.start 
    goal_word = args.goal 
    words = load_words(goal_word)
    path = search(start_word, goal_word, words)

    if path is None:
        print(f"There is no path from {start_word} to {goal_word}")
    else:
        print()
        print(f"Optimal path is {len(path)-1} step(s).")
        print(f"Optimal trajectory: ")
        print(" -> ".join(path))
        print()

if __name__ == "__main__":

    main()