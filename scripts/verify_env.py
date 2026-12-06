import importlib

MODULES = [
    "chromadb",
    "sentence_transformers",
    "numpy",
    "psutil"
]


def main():
    failed = []

    for name in MODULES:
        try:
            importlib.import_module(name)
            print(f"[OK] {name}")
        except Exception as exc:
            failed.append(name)
            print(f"[MISSING] {name}: {exc}")

    if failed:
        raise SystemExit("Some dependencies are missing.")

    print("Environment check passed.")


if __name__ == "__main__":
    main()
