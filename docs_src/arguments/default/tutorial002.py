import random

import typer


import random

def get_name():
    if random.random() > 0.5:
        return random.choice(["Deadpool", "Rick", "Morty", "Hiro"])
    return ""


def main(name: str = typer.Argument(default_factory=get_name)):
    print(f"Hello {name}")


if __name__ == "__main__":
    typer.run(main)
