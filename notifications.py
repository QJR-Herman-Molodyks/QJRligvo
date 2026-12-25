
from datetime import datetime

def error(msg: str):
    # print(f"\033[91m[QJRligvo] [{datetime.now()}] [ERROR] {msg}\033[0m")
    print(f"\033[91m[QJRligvo] [ERROR] {msg}\033[0m")

def warning(msg: str):
    # print(f"\033[93m[QJRligvo] [{datetime.now()}] [WARNING] {msg}\033[0m")
    print(f"\033[93m[QJRligvo] [WARNING] {msg}\033[0m")

# Testing
if __name__ == "__main__":
    error("Fatal error!!!")
    warning("Something...")