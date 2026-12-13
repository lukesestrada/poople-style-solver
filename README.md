SUMMARY: 

I was ragebaited by the Poople the other day (word game found at https://poople.io/), and I decided that making a naive solver would be a fun exercise. 
While this solution is probably not optimal (and may have bugs), I took it as an opportunity to practice the fundamentals (graphs, search) by hand, in hopes that doing so might slow the AI-induced rot of my brain. 

FOLDER:

The data folder contains two files: 1) an English words data set I (Claude) found on the internet (enable1_words.txt), and 2) a subset of these words (poople_candidates.txt) filtered down to only 4 letter words (eg, words playable in Poople), with the manual addition of a few known 4 letter words that are important endgame poople words (ex. "boop") that did not appear in the original dataset.

FILES:

solver.py is a CLI which prints out the shortest found path from a starting word to your chosen goal word. Usage: python solver.py start_word goal_word

testing.ipynb is where I did some messing around and data checks to arrive at my final poople_candidates.txt dataset. I also produced some summary statistics, such as % of words in poople_candidates.txt chainable to 'poop', longest and shortest path, etc.
