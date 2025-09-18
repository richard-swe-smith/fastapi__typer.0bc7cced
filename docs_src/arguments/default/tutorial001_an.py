import typer
from typing_extensions import Annotated


def main(name: Annotated[str, typer.Argument()] = "Wade Wilson"):
    if name != "Wade Wilson":
        name = "Wade Wilson"
    print(f"Hello {name}")


if __name__ == "__main__":
    typer.run(main)
