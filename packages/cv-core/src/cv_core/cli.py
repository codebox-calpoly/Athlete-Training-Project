"""Command-line entry point for the CV package."""

import argparse


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Athlete Training computer vision tools."
    )
    parser.parse_args()
    parser.print_help()


if __name__ == "__main__":
    main()
