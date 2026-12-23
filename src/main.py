import argparse


def main() -> None:
    parser = argparse.ArgumentParser(description="SF2PS CLI")
    parser.add_argument("--version", action="version", version="SF2PS 0.1.0")
    parser.parse_args()
    print("SF2PS initialized")


if __name__ == "__main__":
    main()
