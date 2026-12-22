# Complete examples that combine the list tools from Chapter 3.
# Guess what each print shows before you run the file.

# Example 1: To-Do List
# Uses: append, insert, remove, pop, len
print("--- 1. To-Do List ---")
tasks = ["study python", "buy milk"]
tasks.append("call mom")                  # new task at the end
tasks.insert(0, "pay rent")               # urgent task at the front
print(tasks)                              # ['pay rent', 'study python', 'buy milk', 'call mom']

tasks.remove("buy milk")                  # cancelled: remove by value
done = tasks.pop(0)                       # finished: remove it, but keep its name
print(f"Done: {done}")                    # Done: pay rent
print(f"Next: {tasks[0]}")                # Next: study python
print(f"Tasks left: {len(tasks)}")        # Tasks left: 2

# Example 2: Waiting Line (first in, first out)
# Uses: append, pop(0)
print("\n--- 2. Waiting Line ---")
line = []
line.append("sara")
line.append("omar")
line.append("lina")
served = line.pop(0)                      # the person who came first
print(f"Now serving: {served.title()}")   # Now serving: Sara
print(f"Still waiting: {line}")           # Still waiting: ['omar', 'lina']

# Example 3: Undo Button (last in, first out)
# Uses: append, pop()
print("\n--- 3. Undo Button ---")
actions = []
actions.append("type hello")
actions.append("make it bold")
actions.append("delete a line")
undone = actions.pop()                    # the most recent action
print(f"Undo: {undone}")                  # Undo: delete a line
print(f"Last action now: {actions[-1]}")  # Last action now: make it bold

# Example 4: Test Scores
# Uses: sorted, min, max, sum, len, append
print("\n--- 4. Test Scores ---")
scores = [72, 95, 88, 60]
scores.append(85)
ranked = sorted(scores, reverse=True)     # new list; scores keeps its order
average = sum(scores) / len(scores)
print(f"In order taken: {scores}")        # In order taken: [72, 95, 88, 60, 85]
print(f"Best to worst: {ranked}")         # Best to worst: [95, 88, 85, 72, 60]
print(f"Highest: {max(scores)}")          # Highest: 95
print(f"Lowest: {min(scores)}")           # Lowest: 60
print(f"Average: {average:.1f}")          # Average: 80.0

# Example 5: Race Results
# Uses: sort, indexing, index
print("\n--- 5. Race Results ---")
times = [12.8, 11.4, 13.1, 11.9]          # seconds, so the smallest wins
times.sort()
print(f"Gold: {times[0]}")                # Gold: 11.4
print(f"Silver: {times[1]}")              # Silver: 11.9
print(f"Bronze: {times[2]}")              # Bronze: 12.8
place = times.index(12.8) + 1             # positions start at 0, places start at 1
print(f"12.8 finished in place {place}")  # 12.8 finished in place 3

# Example 6: Swapping Two Items
# Uses: changing items, assigning two values at once
print("\n--- 6. Swapping ---")
seats = ["ana", "ben", "cy"]
seats[0], seats[2] = seats[2], seats[0]
print(seats)                              # ['cy', 'ben', 'ana']

# Example 7: Playlist with a Backup
# Uses: copy, extend, sort, reverse
print("\n--- 7. Playlist ---")
playlist = ["yesterday", "imagine"]
backup = playlist.copy()                  # a separate list
playlist.extend(["thriller", "hello"])
playlist.sort()
print(playlist)                           # ['hello', 'imagine', 'thriller', 'yesterday']
playlist.reverse()
print(playlist)                           # ['yesterday', 'thriller', 'imagine', 'hello']
print(backup)                             # ['yesterday', 'imagine'] (not affected)

# Example 8: From Text to List and Back
# Uses: split, sort, join, count (split and join are string methods)
print("\n--- 8. Text and Lists ---")
text = "banana apple cherry apple"
words = text.split()                      # split() with nothing inside splits on spaces
print(words)                              # ['banana', 'apple', 'cherry', 'apple']
print(words.count("apple"))               # 2
words.sort()
print(", ".join(words))                   # apple, apple, banana, cherry

# Example 9: A List Inside a List
# The first index picks the row, the second picks the item in that row.
print("\n--- 9. Tic-Tac-Toe Board ---")
board = [
    ["X", "O", "X"],
    ["-", "X", "O"],
    ["O", "-", "-"],
]
print(board[0])                           # ['X', 'O', 'X'] (first row)
print(board[1][2])                        # O (second row, third item)
board[2][2] = "X"                         # play in the bottom right corner
print(board[2])                           # ['O', '-', 'X']

# Practice: change the code above, then run it again
# 1. Example 1: add "clean kitchen" as the second task. Which method do you need?
# 2. Example 2: serve one more person. Who is left in the line?
# 3. Example 4: print the second-highest score.
# 4. Example 5: print the slowest time without using max().
# 5. Example 7: replace playlist.copy() with playlist. What happens to backup, and why?
