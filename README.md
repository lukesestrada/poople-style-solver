# Poople Style Word Bridge Solver

I was ragebaited by [Poople](https://poople.io/) the other day, and I decided that making a solver would be a fun exercise. I took it as an opportunity to practice the fundamentals (graphs, search) by hand, in hopes that doing so might slow the AI-induced rot of my brain.

After I got the 4-letter-word -> "poop" version working, I extended `solver.py` to find a word bridge between any two words of equal length. I also did some analysis of how connected words of each length are (see below).

The solver uses breadth-first search, so the path it finds is always a shortest one (fewest steps).

## Usage

Requires Python 3.9+. The solver has no other dependencies.

```bash
python solver.py <start_word> <goal_word>
```

```
$ python solver.py cold warm

Optimal path is 4 step(s).
Optimal trajectory:
cold -> wold -> word -> ward -> warm
```

- Both words must be the same length, lowercase, and in the word list.
- When the goal is `poop`, the solver uses the Poople word list (see below). For any other goal it uses every enable1 word of that length.
- If the two words aren't connected, it prints that there's no path.

## Data

- `data/enable1_words.txt`: the [ENABLE](https://everything2.com/title/ENABLE+word+list) word list (~173k English words, public domain), commonly used in word games. **NOTE: some of the words in enable, especially of shorter length, are lowkey questionable (ex. certain non-words like "aah" found in the data), so the solutions and summary statistics are potentially subject to being artificially shortened / well-connected since there are probably more words included than there should be. I didn't much  in depth data checks or cleaning though. 
- `data/poople_candidates.txt`: words Poople accepts that aren't in enable1, mostly slang and endgame words like "boop" and "noob". The Poople word list is the 4-letter enable1 words plus these.

## Analysis (`testing.ipynb`)

The notebook is where I checked the data and collected some statistics. It's a running log rather than a clean script: some early cells use older versions of the code and won't rerun as-is.

To run it, you'll need `jupyter` and `matplotlib`:

```bash
pip install jupyter matplotlib
```

**Poople:** 97.55% of the 3,925 playable words (3,829) can reach "poop". The longest shortest-path is 13 steps.

**Word bridges in general:** grouping words into clusters, where each word can reach every other word in its cluster, shows that connectivity falls apart as words get longer:

| Word length | Words  | Clusters | Largest cluster share |
|-------------|--------|----------|-----------------------|
| 3           | 972    | 6        | 99.5%                 |
| 4           | 3,903  | 78       | 97.5%                 |
| 5           | 8,636  | 912      | 85.6%                 |
| 6           | 15,232 | 4,370    | 55.2%                 |
| 7           | 23,109 | 10,280   | 33.1%                 |
| 8           | 28,420 | 17,442   | 3.0%                  |
| 9           | 24,873 | 18,625   | 0.5%                  |
| 10+         |        |          | < 0.2%                |

Up to about 5 letters, almost any two words can be linked. From 10 letters on, most words have no neighbors at all.
