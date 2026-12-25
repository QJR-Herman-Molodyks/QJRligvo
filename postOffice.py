
# from management import QJRligvo
from math import isfinite
from parser import save_db

class postOffice:
    def __init__(self, filename, db):
        self.db = db
        self.MAX_PARAMETER = 10 # for QJRpostOffice we use lower limit of size parameters
        self.MIN_PARAMETER = 0.2
        self.filename = filename
        # self.QJRligvo = QJRligvo(filename)

    def check_parameter(self, size: int | float):
        try:
            if not type(size) in (int, float): return False
            if not isfinite(size): return False
            if not (self.MIN_PARAMETER <= size <= self.MAX_PARAMETER): return False

            return True

        except (TypeError, ValueError, OverflowError):
            return False

    def update_postOffice_DB(self, new_db):
        if not isinstance(new_db, dict):
            print("\033[91mInvalid database format! It must be a dictionary!\033[0m")
            return

        self.db = new_db

    def isPostOffice(self, ligvoName):
        try:
            if ligvoName not in self.db.keys():
                # print(f"\033[91mTarget Ligvo doesn't exist!\033[0m")
                return False
            elif self.db[ligvoName]["postOffice"] is None:
                return False

            elif type(self.db[ligvoName]["postOffice"]) is not dict:
                return False

            else:
                dataKeys = {"width", "length", "height", "modules"}
                if set(self.db[ligvoName]["postOffice"].keys()) == dataKeys:
                    format1 = True if type(self.db[ligvoName]["postOffice"]["width"]) is float or type(self.db[ligvoName]["postOffice"]["width"]) is int else False
                    format2 = True if type(self.db[ligvoName]["postOffice"]["length"]) is float or type(self.db[ligvoName]["postOffice"]["length"]) is int else False
                    format3 = True if type(self.db[ligvoName]["postOffice"]["height"]) is float or type(self.db[ligvoName]["postOffice"]["height"]) is int else False
                    format4 = True if type(self.db[ligvoName]["postOffice"]["modules"]) is list else False

                    wd = self.db[ligvoName]["postOffice"]["width"]   # Width
                    ln = self.db[ligvoName]["postOffice"]["length"]  # Length
                    ht = self.db[ligvoName]["postOffice"]["height"]  # Height
                    ml = self.db[ligvoName]["postOffice"]["modules"] # Module List 

                    if not all([format1, format2, format3, format4]):
                        return False

                    if not isfinite(wd) or not isfinite(ln) or not isfinite(ht):
                        return False

                    if wd > self.MAX_PARAMETER or ln > self.MAX_PARAMETER or ht > self.MAX_PARAMETER or wd < self.MIN_PARAMETER or ln < self.MIN_PARAMETER or ht < self.MIN_PARAMETER:
                        return False 

                    return True

                return False
            # return True

        except KeyError:
            return False

        except TypeError:
            return False

    def set_postOffice(self, ligvoName: str,
                       width: float,
                       length: float,
                       height: float,
                       modules: list):

        format1 = type(ligvoName) is str and bool(ligvoName.strip())
        format2 = True if type(width) is float or type(width) is int else False
        format3 = True if type(length) is float or type(length) is int else False
        format4 = True if type(height) is float or type(height) is int else False
        format5 = True if type(modules) is list else False

        if not all([format1, format2, format3, format4, format5]):
            print(f"\033[91m[QJRligvo] [QJRpostOffice] [Setup] ERROR -> Wrong command usage!\033[0m")
            return

        if ligvoName not in self.db.keys():
            print(f"\033[91m[QJRligvo] [QJRpostOffice] [Setup] ERROR -> Target Ligvo doesn't exist! -> '{ligvoName}'\033[0m")

        elif not all(type(elem) is str and elem.strip() for elem in modules):
            print(f"\033[91m[QJRligvo] [QJRpostOffice] [Setup] ERROR -> Module list must be a list!\033[0m")

        else:
            if self.db[ligvoName]["postOffice"] is None:
                try:
                    if not all(isfinite(value) for value in (width, length, height)):
                        print(f"\033[91m[QJRligvo] [QJRpostOffice] [Setup] ERROR -> Parameters of size are not finite!\033[0m")
                        return

                    # if (width > self.MAX_PARAMETER or
                    #         length > self.MAX_PARAMETER or
                    #         height > self.MAX_PARAMETER or
                    #         width < self.MIN_PARAMETER or
                    #         length < self.MIN_PARAMETER or
                    #         height < self.MIN_PARAMETER):
                    if not all(self.check_parameter(value) for value in (width, length, height)):
                        print(f"\033[91m[QJRligvo] [QJRpostOffice] Invalid dimensions! Allowed range -> {self.MIN_PARAMETER}-{self.MAX_PARAMETER} m.\033[0m")

                    else:
                        self.db[ligvoName]["postOffice"] = {
                            "width": width,
                            "length": length,
                            "height": height,
                            "modules": modules
                        }
                        self.save()
                        print(f"\033[92mSuccessfully\033[0m configured QJRpostOffice for '{ligvoName}' (with {len(modules)} {"module" if len(modules) == 1 else "modules"})")

                except TypeError as e:
                    print(f"\033[91m[QJRligvo] [QJRpostOffice] [Setup] ERROR -> Wrong parameters are used for QJRpostOffice configuration -> {e}!\033[0m")

                except ValueError as e:
                    print(f"\033[91m[QJRligvo] [QJRpostOffice] [Setup] ERROR -> Wrong value usage!\033[0m")

            else:
                print(f"\033[91m[QJRligvo] [QJRpostOffice] [Setup] ERROR -> Target PostOffice for Ligvo '{ligvoName}' already exist!\033[0m")

    def disable_postOffice(self, ligvoName):
        try:
            # if not ligvoName in self.db.keys():
            #     print(f"\033[91m[QJRligvo] [QJRpostOffice] [Disable] ERROR -> Target Ligvo doesn't exist!\033[0m")
            # elif self.db[ligvoName]["postOffice"] is None:
            #     print(f"\033[91m[QJRligvo] [QJRpostOffice] [Disable] ERROR -> Target PostOffice doesn't exist!\033[0m")
            # else:
            #     if isinstance(self.db[ligvoName]["modules"], list):
            #         self.db[ligvoName]["modules"].extend(self.db[ligvoName]["postOffice"]["modules"])
            #     self.db[ligvoName]["postOffice"] = None
            #     self.save()

            # 1. Check QJRligvo existence
            if ligvoName not in self.db.keys():
                print(f"\033[91m[QJRligvo] [QJRpostOffice] [Disable] Target QJRligvo doesn't exist!\033[0m")
                return False

            # 2. Check PostOffice configuration
            if not self.isPostOffice(ligvoName):
                print(f"\033[91m[QJRligvo] [QJRpostOffice] [Disable] QJRpostOffice is not configured or corrupted!\033[0m")
                return False

            # 3. Transfer modules
            self.db[ligvoName]["modules"].extend(self.db[ligvoName]["postOffice"]["modules"])

            # 4. Disable QJRpostOffice
            self.db[ligvoName]["postOffice"] = None

            # 5. Save database
            self.save()

            print(f"\033[92mSuccessfully disabled QJRpostOffice for '{ligvoName}'.\033[0m")
            return True

        except KeyError as e:
            print(f"\033[91m[QJRligvo] [QJRpostOffice] [Disable] ERROR -> '{e}'\033[0m")
            return False

    # QJRpostOffice modules

    # Printing List
    def print_postoffice_modules(self, ligvoName):
        try:
            if ligvoName not in self.db.keys():
                print(f"\033[91m[QJRligvo] [QJRpostOffice] [PrintModules] ERROR -> Target Ligvo doesn't exist!\033[0m")
                return
            elif self.db[ligvoName]["postOffice"] is None:
                print(f"\033[91m[QJRligvo] [QJRpostOffice] [PrintModules] ERROR -> Target PostOffice for Ligvo '{ligvoName}' doesn't exist!\033[0m")
                return
            else:
                print(f"=== Modules in PostOffice for Ligvo '{ligvoName}' ===")
                count_pom = 0
                for module in self.db[ligvoName]["postOffice"]["modules"]:
                    count_pom += 1
                    print(f" {count_pom:<3} | {module}")
                print(f"\nTotal amount -> {count_pom}")

        except KeyError:
            print(f"\033[91m[QJRligvo] [QJRpostOffice] [PrintModules] ERROR -> Target Ligvo doesn't exist!\033[0m")
        except Exception as e:
            print(f"\033[91m[QJRligvo] [QJRpostOffice] [PrintModules] ERROR -> {e}\033[0m")
    # Removing
    def postoffice_remove_module(self, ligvoName, moduleName):
        try:
            # 1). Check if QJRligvo does Exist
            if not ligvoName in self.db.keys():
                print(f"\033[91m[QJRligvo] [QJRpostOffice] [Delete] ERROR -> Target Ligvo doesn't exist!\033[0m")
                return

            # 2). Check if QJRpostOffice does Exist
            if self.db[ligvoName]["postOffice"] is None:
                print(f"\033[93m[QJRligvo] [QJRpostOffice] [Delete] WARNING -> In this QJRligvo QJRpostOffice is not configured! You can use 'postoffice set ...' to set it up or 'postoffice help' for help.\033[0m")
                return

            # 3). Check module list
            if type(self.db[ligvoName]["postOffice"]["modules"]) is not list:
                print(f"\033[91m[QJRligvo] [QJRpostOffice] [Delete] ERROR -> Target module list in QJRpostOffice is corrupted!\033[0m")
                return

            # 4). Check if module exists
            if not moduleName in self.db[ligvoName]["postOffice"]["modules"]:
                print(
                    f"\033[91m[QJRligvo] [QJRpostOffice] [Delete] ERROR -> Target module couldn't be found at '{ligvoName}' PostOffice to remove it.\n"
                    "Do 'postoffice printmod <ligvoName>' to get list of modules in some PostOffice in selected Ligvo\033[0m"
                )

            else:
                self.db[ligvoName]["postOffice"]["modules"].remove(moduleName)
                self.save()

                print(f"\033[93mRemoved\033[0m module '{moduleName}' from postOffice of Ligvo '{ligvoName}' successfully!")

        except KeyError:
            print(f"\033[91m[QJRligvo] [QJRpostOffice] [Delete] ERROR -> Target Ligvo doesn't exist!\033[0m")
        except TypeError:
            print(f"\033[93m[QJRligvo] [QJRpostOffice] [Delete] -> In this QJRligvo QJRpostOffice is not configured! You can use 'postoffice set ...' to set it up or 'postoffice help' for help.\033[0m")
        except Exception as e:
            print(f"\033[91m[QJRligvo] [QJRpostOffice] [ERROR] {e}\033[0m")

    # Adding module (extending module list)
    def postoffice_add_module(self, ligvoName, moduleName):
        try:
            if not ligvoName in self.db.keys():
                print(f"\033[91mTarget Ligvo doesn't exist!\033[0m")
                return

            self.errs = 0

            # if type(self.db[ligvoName]["postOffice"]) is not dict and self.db[ligvoName]["postOffice"]["modules"] is not None:
            #     print(f"\033[91mQJRpostOffice Module Scheme is Corrupted!\033[0m")
            #     return

            if type(moduleName) is not str:
                print("\033[93mFatal -> Module must be a string!\033[0m")
                self.errs += 1

            if not self.isPostOffice(ligvoName):
                print("\033[93mFatal -> Following Ligvo must have a configured PostOffice!\033[0m")
                self.errs += 1

            if isinstance(moduleName, str) and len(moduleName.split()) == 0:
                print(f"\033[93mModule name is empty.\033[0m")
                self.errs += 1

            # Check - how much errors did we get
            if self.errs == 0:
                self.db[ligvoName]["postOffice"]["modules"].append(moduleName)
                self.save()
            else:
                print(f"\033[91m[QJRligvo] [QJRpostOffice] Wrong usage -> {self.errs} {'error' if self.errs == 1 else 'errors'}!")

        except KeyError:
            print(f"\033[91m[QJRligvo] [QJRpostOffice] [Add] ERROR -> Target Ligvo doesn't exist!\033[0m")
        except Exception as e:
            print(f"\033[91m[QJRligvo] [QJRpostOffice] [Add] ERROR -> {e}\033[0m")

    def postoffice_edit(self, ligvoName, parameter, newValue):
        try:
            
            # Check whether the Ligvo actually exists
            if not ligvoName in self.db:
                print(f"\033[91m[QJRligvo] [QJRpostOffice] Target QJRligvo doesn't exist -> '{ligvoName}'")
                return

            # Parameter validation
            if parameter not in ["width", "length", "height"]:
                print(f"\033[91m[QJRligvo] [QJRpostOffice] Target parameter doesn't exist or isn't editable -> '{parameter}'")
                return

            # correctValue = {
            #     "width": [int, float],
            #     "length": [int, float],
            #     "height": [int, float]
            # }
            if "postOffice" in self.db[ligvoName]:
                if self.db[ligvoName]["postOffice"] is None:
                    print("QJRpostOffice isn't configured in this QJRligvo.")
                else:
                    if isinstance(self.db[ligvoName]["postOffice"], dict):
                        if set(self.db[ligvoName]["postOffice"]) == {"width", "length", "height", "modules"}:
                            if self.check_parameter(newValue):
                                self.db[ligvoName]["postOffice"][parameter] = newValue
                                self.save()

                            else:
                                print("\033[91m[QJRligvo] [EDIT] -> Wrong parameter value!!!\033[0m")
                        else:
                            print("\033[91m[QJRligvo] [QJRpostOffice] [EDIT] Wrong QJRpostOffice configuration!!!\033[0m")
                    else:
                        print("\033[91m[QJRligvo] [QJRpostOffice] [EDIT] Wrong QJRpostOffice type and value!\033[0m")
            else:
                print("\033[91m[QJRligvo] [QJRpostOffice] [EDIT] QJRpostOffice doesn't exist.\033[0m")

        except KeyError:
            print("\033[91mWrong value was given!!!\033[0m") 

    # Save DB (Global)
    def save(self):
        save_db(self.filename, self.db)
