# Fake_Coin_Finder 


An interactive Python-based game that simulates the classical **Fake Coin Detection Problem** using a virtual spring scale. ]

Developed using **Python** and **Tkinter GUI** 

---

# Project Description

In this game, there are multiple identical-looking coins where:
- all genuine coins have the same weight g,
- one coin is counterfeit so w is not = g,
- the fake coin may either be lighter or heavier.

The player must use the weighing scale to identify the counterfeit coin using the minimum possible number of weighings.

The project also demonstrates two major algorithmic approaches:
- **Brute Force**
- **Divide & Conquer**

Both algorithms can be visualized through automated solving modes inside the game.

---

#  Features

## Interactive Gameplay
- Select between **1–50 coins**
- Click coins to select/deselect them
- Weigh selected coins using a virtual spring scale
- Manually identify the fake coin
- Interactive Guess Mode

---

##  Automated Solvers
### Brute Force Solver
- Checks coins one by one
- Demonstrates sequential searching

### Divide & Conquer Solver
- Divides coins into halves
- Efficiently narrows down the search space

---

##  Performance Tracking
- Real-time timer
- Move/weighing counter
- Detailed operation log
- Complexity comparison display

---

## Brute Force Approach
Checks each coin individually until the fake coin is found.

### Time Complexity
```text
O(n)
```

---

## Divide & Conquer Approach
Repeatedly divides the coins into smaller subsets to identify the counterfeit coin efficiently.

### Time Complexity
```text
O(log2n)
```
# How to Play

1. Start the game.
2. Enter the number of coins.
3. Click coins to select them.
4. Press **Weigh Selected** to test weights.
5. Analyze the weighing results.
6. Continue testing until confident.
7. Press **Guess Fake** and select the counterfeit coin.

You can also use:
- **Auto BF** → to watch Brute Force solving
- **Auto D&C** → to watch Divide & Conquer solving

---

