import subprocess
import time
import rich
from rich.panel import Panel
import random

cpu_move = random.randint(1, 3)

# Results print statements

def win_print():
    return rich.print("[green]You win![/green]")

def lose_print():
    return rich.print("[red]You lose.[/red]")

def tie_print():
    return rich.print("[yellow]You tie.[/yellow]")

# Evaluate the result of game

def evaluatewin():
    if cpu_move == 1:
        rich.print("[blue]CPU picked Rock.[/blue]")
        if move == 2:
            time.sleep(0.5)
            win_print()
        if move == 3:
            time.sleep(0.5)
            lose_print()

    if cpu_move == 2:
        rich.print("[blue]CPU picked Paper.[/blue]")
        if move == 1: 
            time.sleep(0.5)
            lose_print()
        if move == 3:
            time.sleep(0.5)
            win_print()

    if cpu_move == 3:
        rich.print("[blue]CPU picked Scissors.[/blue]")
        if move == 1:
            time.sleep(0.5)
            win_print()
        if move == 2:
            time.sleep(0.5)
            lose_print()

    if cpu_move == move:
        time.sleep(0.5)
        tie_print()
    
# ASCII title startup

rich.print(r"""[red]
██████╗  █████╗ ███████╗██████╗ ██████╗ ███████╗██████╗ ██████╗ ██╗   ██╗
██╔══██╗██╔══██╗██╔════╝██╔══██╗██╔══██╗██╔════╝██╔══██╗██╔══██╗╚██╗ ██╔╝
██████╔╝███████║███████╗██████╔╝██████╔╝█████╗  ██████╔╝██████╔╝ ╚████╔╝ 
██╔══██╗██╔══██║╚════██║██╔═══╝ ██╔══██╗██╔══╝  ██╔══██╗██╔══██╗  ╚██╔╝  
██║  ██║██║  ██║███████║██║     ██████╔╝███████╗██║  ██║██║  ██║   ██║   
╚═╝  ╚═╝╚═╝  ╚═╝╚══════╝╚═╝     ╚═════╝ ╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝   ╚═╝   

[/red]""")

time.sleep(1)

options = ["Rock", "Paper", "Scissors"]
rich.print(Panel("\n".join(options), title="Select an option..."))

# Enter move logic and input handling

while True:
    move = input("❯ Select move: ").strip().title()
    if move in options:
        break
    print("❯ Invalid input, please select a valid move: ")
    

# Converting move variable from string into int

if move == "Rock":
    rich.print("[blue]You picked Rock [/blue]")
    move = 1

if move == "Paper":
    rich.print("[blue]You picked Paper [/blue]")
    move = 2

if move == "Scissors":
    rich.print("[blue]You picked Scissors [/blue]")
    move = 3

time.sleep(1)
evaluatewin()
