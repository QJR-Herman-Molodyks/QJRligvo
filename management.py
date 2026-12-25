
import json
import os
from math import isfinite

from parser import load_db, save_db, isValidModules
from notifications import error
from postOffice import postOffice

class QJRligvo:
    def __init__(self, filename: str):
        self.db = load_db(filename)
        self.filename = filename

        self.MAX_PARAMETER = 16 # QJRligvo option: We use higher parameters
        self.MIN_PARAMETER = 0.2

        self.MAX_PARAMETER_POSTOFFICE = 10

        self.postOffice = postOffice(self.filename, self.db)

        self.PROG_NAME = "QJRligvo"
        self.PROG_VERS = "3.0"
        self.MEASUREMENT_UNITS = "m"

        self.errs = 0

    # Size parameters
    def check_parameters(self, width: int | float, length: int | float, height: int | float) -> bool:
        try:
            parameters = (width, length, height)

            if not all(type(value) in (int, float) for value in parameters): return False # 1. Type Validation
            if not all(isfinite(value) for value in parameters): return False # 2. Finite number validation
            if not all(self.MIN_PARAMETER <= value <= self.MAX_PARAMETER for value in parameters): return False # 3. Range validation

            return True

        except (TypeError, ValueError, OverflowError):
            return False 

    # Check size parameter
    def check_parameter(self, size: int | float):
        try:
            if not type(size) in (int, float): return False # 1. Type Validation
            if not isfinite(size): return False # 2. Finite number validation
            if not (self.MIN_PARAMETER <= size <= self.MAX_PARAMETER): return False # 3. Range validation

            return True

        except (TypeError, ValueError, OverflowError):
            return False


    # Add QJRligvo
    def add(self, name: str,
            width: float,
            length: float,
            height: float,
            modules: list,
            postOffice,
            description: str,

            userConsoleLog: bool = False):

        try:
            if name in self.db.keys():
                print(f"\033[93mLigvo with name -> '{name}' is already exists.\033[0m")
                return

            format_1 = True if type(name) is str and bool(name.strip()) else False  # Ligvo Name
            format_2 = True if type(width) is float or type(width) is int else False  # Width
            format_3 = True if type(length) is float or type(length) is int else False  # Length
            format_4 = True if type(height) is float or type(height) is int else False  # Height
            format_5 = True if type(modules) is list else False # Modules

            format_6 = False
            self.errs = 0

            if not self.check_parameters(width, length, height):
                print(f"\033[91m[QJRligvo] [Add] Invalid dimension! Allowed range -> {self.MIN_PARAMETER} - {self.MAX_PARAMETER}m.\033[0m")
                return

            if postOffice is not None and not isinstance(postOffice, dict):
                print(f"\033[91m[QJRligvo] [QJRpostOffice] Wrong QJRpostOffice configuration -> {type(postOffice)}\033[0m")
                format_6 = False
            else:
                if postOffice is not None and isinstance(postOffice, dict):
                    # Check some command syntax usage errors
                    self.errs = 0

                    if "width" in postOffice.keys():
                        if type(postOffice["width"]) is not int and type(postOffice["width"]) is not float:
                            print("\033[91m[QJRpostOffice] Wrong command format!!! Width must be an integer or float!!!\033[0m")
                            self.errs += 1
                    else:
                        self.errs += 1

                    if "length" in postOffice.keys():
                        if type(postOffice["length"]) is not int and type(postOffice["length"]) is not float:
                            print("\033[91m[QJRpostOffice] Wrong command format!!! Length must be an integer or float!!!\033[0m")
                            self.errs += 1
                    else:
                        self.errs += 1

                    if "height" in postOffice.keys():
                        if type(postOffice["height"]) is not int and type(postOffice["height"]) is not float:
                            print("\033[91m[QJRpostOffice] Wrong command format!!! Height must be an integer or float!!!\033[0m")
                            self.errs += 1
                    else:
                        self.errs += 1

                    if "modules" in postOffice.keys():
                        if type(postOffice["modules"]) != list:
                            print("\033[91m[QJRpostOffice] Wrong command format!!! Modules must be a list!!!\033[0m")
                            self.errs += 1
                    else:
                        self.errs += 1

                    if self.errs > 0:
                        print(f"\033[91m[QJRpostOffice] Command format errors -> {self.errs}!\033[0m")
                        self.errs = 0
                        format_6 = False

                    else:
                        format_6 = True

                else:
                    if postOffice is None:
                        format_6 = True
                    else:
                        format_6 = False

            format_7 = True if type(description) is str and bool(description.strip()) else False  # Description

            if not all([format_1, format_2, format_3, format_4, format_5, format_6, format_7]):
                print("\033[91m[QJRligvo] Wrong input types provided!\033[0m")
                return

            if not all(isfinite(value) for value in (width, length, height)):
                print("\033[91mGiven number is wrong!\033[0m")
                return

            if postOffice is not None:
                if not all(isfinite(postOffice[key]) for key in ("width", "length", "height")):
                    print("\033[91m[QJRpostOffice] Given number is wrong!\033[0m")
                    return

            if not isValidModules(modules):
                print("\033[91mInvalid modules provided. They must be a STRINGS!!!\033[0m")
                return

            else:
                if type(postOffice) != dict and postOffice is not None:
                    print(f"\033[91m[QJRpostOffice] Wrong QJRpostOffice configuration -> {type(postOffice)}\033[0m")
                    return

                else:
                    self.db[name] = {
                        "width": width,
                        "length": length,
                        "height": height,
                        "modules": modules,
                        "postOffice": postOffice,
                        "description": description
                    }
                    self.save()

                    if userConsoleLog:
                        print(f"""Name -> {name}
Width -> {width} m
Length      -> {length} m
Height      -> {height} m
Modules     -> {modules}
Description -> {description}
QJRpostOffice -> {postOffice}
                    """)

                print(f"\033[32mLigvo with name -> '{name}' is created successfully.\033[0m")

        except TypeError:
            print("\033[91m[QJRligvo] Wrong command format given! Use 'help' to get more information.\033[0m")

        except ValueError as e:
            print(f"\033[91m[QJRligvo] Detected wrong operations with data values! Error -> {e}\033[0m")

        except KeyError:
            print(f"\033[91m[QJRligvo] QJRligvo is not found!\033[0m")

        except Exception as e:
            print(f"\033[91m[QJRligvo] ERROR -> {e}\033[0m")

    def delete(self, name: str):
        try:
            if name not in self.db:
                print(f"\033[91mLigvo '{name}' doesn't exist.\033[0m")
                return

            del self.db[name]
            self.save()
            print(f"Ligvo with name -> '{name}' is \033[91mdeleted\033[0m successfully.")

        except KeyError as e:
            print(f"\033[91m[QJRligvo] [DELETE] ERROR (Type Error) -> {e}\033[0m")

        except Exception as e:
            print(f"\033[91m[QJRligvo] [DELETE] ERROR -> {e}\033[0m")


    def rename(self, old_name: str, new_name: str):
        try:
            if old_name == new_name:
                print("\033[93mNames are identical!\033[0m")

            elif new_name in self.db.keys():
                print(f"\033[91mQJRligvo with a target name -> '{new_name}' already exists.\033[0m")

            else:
                self.db[new_name] = self.db[old_name]
                del self.db[old_name]
                self.save()
                print(f"Ligvo with name -> '{old_name}' is renamed to '{new_name}'.")

        except KeyError:
            print(f"\033[91mLigvo with name -> '{old_name}' is not found.\033[0m")

    def list(self):
        if len(self.db.keys()) == 0:
            print("No Ligvos have been created yet.")
        else:
            try:
                # print(" === QJRligvo List === ")
                print(f"+{'-'*124}+")
                print(f"|{'Ligvo List':^124}|")
                print("+-----+-------------------------+---------+--------+--------+---------------+---------+------------+-------------------------+")
                print("|  N  |           NAME          |  WIDTH  | LENGTH | HEIGHT |     VOLUME    | MODULES | POSTOFFICE |       DESCRIPTION       |")

                count = 0
                for name, info in self.db.items():
                    count += 1
                    print(f"| {count:^3} | {f"{name if len(name) <= 23 else name[:20] + '...'}":<23} | {f"{info["width"]} m":<7} | {f"{info["length"]} m":<6} | {f"{info["height"]} m":<6} | {f'{info["width"] * info["length"] * info["height"]:.3f} m**3':<13} | {len(info["modules"]):<7} | {f'Yes ({len(info['postOffice']['modules'])})' if info["postOffice"] is not None else 'No':<10} | {info["description"][:20]:<20}{'...' if len(info["description"]) > 18 else '   '} |")
                print(f"+{'-'*124}+")
                # print(f"Total -> {count}\n")
                print(f"| Total -> {count:<114}|")
                print(f"+{'-'*124}+")
                print(f"\n")

            except KeyError:
                print("\033[91m[QJRligvo] [List] Wrong Ligvo DB format for QJRligvo!!!\033[0m")

            except TypeError as e:
                print(f"\033[91m[QJRligvo] [List] ERROR -> '{e}'\033[0m")

            except Exception as e:
                print(f"\033[91m[QJRligvo] [List] ERROR -> '{e}'\033[0m")

    def module_list(self, ligvoName: str):
        try:
            if ligvoName in self.db.keys():
                print(f""" \033[1m=== MODULE LIST FOR LIGVO '{ligvoName}' ===\033[0m """)
                for i, module in enumerate(self.db[ligvoName]["modules"], start=1):
                    print(f" {i} | {module}")
                print(f"\nTotal -> {len(self.db[ligvoName]["modules"])}")

            else:
                print(f"\033[91mLigvo with name -> '{ligvoName}' is not found.\033[0m")
        except KeyError:
            print(f"[QJRligvo] [MODULE LIST] ERROR -> Target Ligvo is not found -> '{ligvoName}'\033[0m")

    def module_add(self, ligvoName: str, moduleName: str):
        try:
            if type(ligvoName) is str and type(moduleName) is str:
                self.db[ligvoName]["modules"].append(moduleName)
                self.save()
                print(f"Module '{moduleName}' added to Ligvo '{ligvoName}'")
            else:
                print(f"\033[91m[QJRligvo] [Add Module] Wrong data types! They both must be strings!\033[0m ")

        except KeyError:
            print("\033[91m[QJRligvo] [Add Module] Ligvo not found!\033[0m")

        except Exception as e:
            print(f"\033[91m[QJRligvo] [Add Module] ERROR -> {e}\033[0m")

    def module_remove(self, ligvoName: str, moduleName: str):
        try:
            if type(ligvoName) is str and type(moduleName) is str:
                if moduleName in self.db[ligvoName]["modules"]:
                    self.db[ligvoName]["modules"].remove(moduleName)
                    self.save()

                    print(f"[QJRligvo] [Remove Module] Module '{moduleName}' removed from Ligvo '{ligvoName}' successfully.")
                else:
                    print("\033[91m[QJRligvo] [Remove Module] Target module for removal is not found!\033[0m")

        except KeyError:
            print("\033[91m[QJRligvo] [Module Removal] Target ligvo is not found!!!\033[0m")

        except Exception as e:
            print(f"\033[91m[QJRligvo] [Module Removal] ERROR -> {e}")

    def info(self, name: str):
        if name in self.db.keys():
            print(f""" \033[1m=== LIGVO INFO ===\033[0m 
\033[1mName   -> \033[0m {name}

\033[1mWidth  -> \033[0m {self.db[name]["width"]} m
\033[1mLength -> \033[0m {self.db[name]["length"]} m
\033[1mHeight -> \033[0m {self.db[name]["height"]} m

\033[1mVolume -> \033[0m {self.db[name]["width"] * self.db[name]["length"] * self.db[name]["height"]:.3f} m**3

\033[1mLigvo Modules: \033[0m""")
            count = 0
            for module in self.db[name]["modules"]:
                count += 1
                print(f"{count}. {module}")

            print(f"\033[1mTotal modules ->\033[0m {count}")
            print(f"\n\033[1mDescription:\033[0m\n{self.db[name]['description']}\n")

            if self.db[name]["postOffice"] is not None:
                po_count = 0
                # print(f"""\n\033[1mPost Office: \033[0m
                print(f""" === \033[1mPOST OFFICE\033[0m === 

 - Width  -> {self.db[name]["postOffice"]["width"]} m
 - Length -> {self.db[name]["postOffice"]["length"]} m
 - Height -> {self.db[name]["postOffice"]["height"]} m
 
 - Volume -> {self.db[name]["postOffice"]["width"] * self.db[name]["postOffice"]["length"] * self.db[name]["postOffice"]["height"]:.3f} m**3

 - QJRpostoffice Modules:""")
                for module in self.db[name]["postOffice"]["modules"]:
                    po_count += 1
                    print(f"    {po_count} | {module}")
                print(f"\nTotal QJRpostoffice modules -> {po_count}\n")

        else:
            print(f"\033[91mLigvo with name -> '{name}' is not found.\033[0m")

    def edit(self, ligvoName: str, parameter: str, newValue: str | int | float):
        try:
            correctTypesDB = {
                # "ligvoName": [str],
                "width": [int, float],
                "length": [int, float],
                "height": [int, float],
                "description": [str]
            }

            format1 = type(ligvoName) is str and ligvoName in self.db.keys()
            format2 = type(parameter) is str and parameter in correctTypesDB.keys()
            format3 = type(newValue) in correctTypesDB[parameter]
            # format3 = True

            if all([format1, format2, format3]):
                isFits = True
                if type(newValue) == int or type(newValue) == float: isFits = self.check_parameter(newValue)

                if isFits:
                    self.db[ligvoName][parameter] = newValue
                    self.save()

                else:
                    print(f"\033[91m[QJRligvo] [EDIT] -> Following value doesn't fit into allowed limits! Allowed range -> {self.MIN_PARAMETER} - {self.MAX_PARAMETER} m.\033[0m")

            else:
                print(f"\033[91m[QJRligvo] Wrong arguments!\033[0m")

        except KeyError:
            print("\033[91m[QJRligvo] [Edit] Target QJRligvo or prarameter doesn't exist!\033[0m")

        except Exception as e:
            print(f"\033[91m[QJRligvo] [Edit] ERROR -> {e}\033[0m") 

    def description(self, ligvoName):
        try:
            if ligvoName in self.db:
                descr = self.db[ligvoName]["description"]
                print(f" === DESCRIPTION OF LIGVO '{ligvoName}' === ")
                print(descr, "\n")

            else:
                print(f"\033[91m[QJRligvo] [Description] Target QJRligvo doesn't exist!\033[0m")

        except KeyError:
            print(f"\033[91m[QJRligvo] [DESCRIPTION] '{ligvoName}' -> Wrong QJRligvo configuration!\033[0m")

        except Exception as e:
            print("f\033[91m[QJRligvo] [DESCRIPTION] ERROR -> '{e}'")

    def save(self):
        # if self.filename == ":memory:":
        #     pass
        # else:
        #     with open(self.filename, 'w') as f:
        #         json.dump(self.db, f, indent=4)
        save_db(self.filename, self.db)
        self.postOffice.update_postOffice_DB(self.db)

