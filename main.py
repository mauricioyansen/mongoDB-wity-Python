from src.configs.env import MONGO_URL, DATABASE_NAME, DEBUG


def main():
    print(f"MONGO_URL: {MONGO_URL}")
    print(f"DATABASE_NAME: {DATABASE_NAME}")
    print(f"DEBUG: {DEBUG}")


if __name__ == "__main__":
    main()
