import sys
def main():
    print("twenty ready — use: python -m twenty --help")
    if sys.argv[1:]: print("args:", " ".join(sys.argv[1:]))
