import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.jpg"), "rb") as f:
        data = f.read()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.png", "wb") as f:
        f.write(data)
if __name__ == "__main__":
    main()
