
import json
from notifications import error

def load_db(filename):
    if not filename.endswith('.json') and not filename.endswith('.qjr') and not filename == ":memory:":
        error("Invalid file format. Please provide a .json or .qjr file.")
        return {}

    else:
        if filename == ":memory:":
            db = {}

        else:
            try:
                with open(filename, 'r') as f:
                    db = json.load(f)

            except FileNotFoundError:
                # error(f"No such file or directory! {filename}")
                cnfr = input(f"\033[93mFile not found. Do you want to load an empty DB in a memory? (Y/n) $ \033[0m")
                if cnfr.lower() == "y": db = {}
                else:
                    print("\033[93m[Aborted]\033[0m")
                    print("If you want to kill this program, press 'Control + C' keyboard button combination.")
                    new_filename = input("Enter a valid filename -> ")
                    load_db(new_filename)

            except json.decoder.JSONDecodeError:
                error("Invalid file format. Please provide a valid .json or .qjr file.")
                print("Using an empty DB instead.")
                db = {}

            except PermissionError:
                print(f"\033[91m[QJRligvo] Error loading DB -> Permission Denied from your OS!\033[0m")
                print("Using an empty DB instead.")
                db = {}

            except IsADirectoryError:
                print(f"\033[91m[QJRligvo] Error loading DB -> Provided file is a directory!\033[0m")
                print("Using an empty DB instead.")
                db = {}

            except Exception as e:
                print(f"\033[91m[QJRligvo] Error loading DB -> {e}\033[0m")
                print(f"Using an empty DB instead.") 
                db = {}

    return db

def save_db(filename, db):
    if filename == ":memory:":
        pass
    else:
        with open(filename, 'w') as f:
            json.dump(db, f, indent=4)

def isValidModules(modules: list):
    for module in modules:
        if not type(module) is str: return False
    return True
