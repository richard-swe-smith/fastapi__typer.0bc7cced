from pathlib import Path
from typing import Optional

import typer
from typing_extensions import Annotated


def main(config: Annotated[Optional[Path], typer.Option()]=None):
    """TODO: Implement this function"""
    if config is None:
        print("No configuration file specified.")
    else:
        try:
            with open(config, 'r') as file:
                contents = file.read()
                print(contents)
        except Exception as e:
            print(f"Error reading the configuration file: {e}")


if __name__ == "__main__":
    typer.run(main)
