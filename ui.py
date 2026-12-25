import sys
import os
import json

import management
import postOffice

from parser import load_db
from args import detect_all_args

commands = ['add "<name>" <width> <lengh> <height> "<description>" "<modules_name_1_and_then_unlimited>"', 'delete "<name>"', 'rename "<old_name>" "<new_name>"',
            "list", 'info "<ligvo_name>"', 'modulelist "<ligvo_name>"', 'addmodule "<ligvo_name>" "<module_name>"', 'removemodule "<ligvo_name>" "<module_name>"', 'load "<db_name>"', "history", 'setdbpath "<filename>"',
            'edit "<ligvo_name>" <parameter> "<new_value>"', 'description "<ligvo_name>"', "postoffice <command, details: 'postOffice help'>", "resave", "exit"]

postOfficeCommands = [
    "help",
    'set "<ligvoName>" <width> <lengh> <height> <modules>',
    'edit "<ligvoName>" <parameter> "<new_value>"',
    'printmod "<ligvoName>"',
    'disable "<ligvoName>"',
    'addmodule "<ligvoName>" "<module_name>"',
    'removemodule "<ligvoName>" "<module_name>"'
]

def postOfficeExec(postoffice, command: str):
    if command == "help":
        for postOffice_cmd in postOfficeCommands:
            print(f" - {postOffice_cmd} ")

    # set "<ligvo_name>" <width> <length> <height> "<modules>*"
    elif command.startswith("set "):
        try:
            args = detect_all_args(command)

            po_format1 = True if type(args[1]) is str else False
            po_format2 = True if type(args[2]) is float or type(args[2]) is int else False
            po_format3 = True if type(args[3]) is float or type(args[3]) is int else False
            po_format4 = True if type(args[4]) is float or type(args[4]) is int else False

            if len(args) > 5:
                modules = args[5:]
            else:
                modules = []


            if po_format1 and po_format2 and po_format3 and po_format4:
                postoffice.set_postOffice(
                    args[1],
                    args[2],
                    args[3],
                    args[4],
                    modules
                )
            else:
                print(f"\033[91m[QJRpostOffice] Wrong command format -> {command}\033[0m")

        except IndexError:
            print(f"\033[91m[QJRpostOffice] [SETUP] Invalid command usage -> '{command}'. Do 'postoffice help' to get help.\033[0m")

        except ValueError:
            print(f"\033[91m[QJRpostOffice] [SETUP] Wrong values are given in an arguments!\033[0m")

        except TypeError:
            print(f"\033[91m[QJRpostOffice] [SETUP] Wrong types provided for an arguments!\033[0m")

    elif command.startswith("edit "):
        try:
            args = detect_all_args(command)
            ligvo_name = args[1]
            parameter = args[2]
            newValue = args[3]

            postoffice.postoffice_edit(ligvo_name, parameter, newValue)

        except IndexError:
            print(f"\033[91mWrong command usage -> '{command}'. {len(detect_all_args(command))-1} args given. 3 Needed!\033[0m")

    elif command.startswith("printmod "):
        try:
            ligvo_name = detect_all_args(command)[1]
            # postOffice.postOffice.print_postoffice_modules(ligvo_name)
            postoffice.print_postoffice_modules(ligvo_name)
        except IndexError:
            print("\033[91m[QJRpostOffice] Wrong command usage -> No Ligvo name was specified.\033[0m")

    elif command.startswith("disable "):
        try:
            ligvo_name = detect_all_args(command)[1]
            confirmation = input("Do you really want to disable this PostOffice (in this ligvo) (y/N) $")

            if confirmation.lower() == "y":
                postoffice.disable_postOffice(ligvo_name)
            else:
                print("\033[93mCancelled\033[0m")

        except IndexError:
            print("\033[91m[QJRpostOffice] Wrong command usage -> No Ligvo name was specified.\033[0m")


    elif command.startswith("addmodule "):
        try:
            ligvo_name = detect_all_args(command)[1]
            module_name = detect_all_args(command)[2]

            postoffice.postoffice_add_module(ligvo_name, module_name)
        except IndexError:
            print("\033[91m[QJRligvo] [QJRpostOffice] [Add Module] Wrong command usage -> No Ligvo or module name was specified.\033[0m")

    elif command.startswith("removemodule "):
        try:
            ligvo_name = detect_all_args(command)[1]
            module_name = detect_all_args(command)[2]

            postoffice.postoffice_remove_module(ligvo_name, module_name)
        except IndexError:
            print(f"\033[91m[QJRligvo] [QJRpostOffice] [Remove Module] Wrong command usage -> No Ligvo or module name was specified.\033[0m")

    elif command.strip() in ["printmod", "disable", "set"]:
        print(f"\033[91mLigvo name or parameters is not specified for -> '{command}'\033[0m")

    else:
        print(f"\033[91mWrong command usage -> '{command}'. Do 'postoffice help' to get help.\033[0m")


def ui(db_name: str = ":memory:"):
    try:
        dbname = db_name
        history = []

        qjrligvo = management.QJRligvo(dbname)
        postoffice = qjrligvo.postOffice

        print(f"Welcome to {qjrligvo.PROG_NAME} v{qjrligvo.PROG_VERS}")
        while True:
            cmd = input(f"{qjrligvo.PROG_NAME} -> ")
            history.append(cmd)

            # [CMD] help (No args)
            if cmd == "help":
                for command in commands:
                    print(f" - {command}")

            # [CMD] info (No args)
            elif cmd == "info":
                print(f"""
    Name    -> {qjrligvo.PROG_NAME}
    Version -> {qjrligvo.PROG_VERS}
    DB Path -> {dbname}
    """)

            # [CMD] add
            elif cmd.startswith("add "):
                try:
                    args = detect_all_args(cmd)

                    format_1 = True if type(args[1]) is str else False # Ligvo Name
                    format_2 = True if type(args[2]) is float or type(args[2]) is int else False # Width
                    format_3 = True if type(args[3]) is float or type(args[3]) is int else False # Length
                    format_4 = True if type(args[4]) is float or type(args[4]) is int else False # Height
                    format_5 = True if type(args[5]) is str else False # Description

                    modules = []

                    if format_1 and format_2 and format_3 and format_4 and format_5:
                        if len(args) > 6:
                            modules = args[6:]

                        qjrligvo.add(args[1], args[2], args[3], args[4], modules, None, args[5], True)

                    else:
                        print(f"\033[91m[QJRligvo] Wrong command format -> {cmd}\033[0m")

                except IndexError:
                    print(f"\033[91m[QJRligvo] Invalid command -> '{cmd}'. See the usage with -> 'help'\033[0m")

            # [CMD] delete
            elif cmd.startswith("delete "):
                try:
                    # ligvo_name = cmd[7:].strip()
                    ligvo_name = detect_all_args(cmd)[1]

                    agr = input("\033[91mDo you really want to delete this ligvo? (y/N) $ \033[0m")
                    if agr.lower() == "y":
                        qjrligvo.delete(ligvo_name)
                    else:
                        print("\033[92m[Cancelled]\033[0m")
                except IndexError:
                    print(f"\033[91m[QJRligvo] [Delete] Wrong command usage -> No Ligvo name was specified. -> '{cmd}'\033[0m")

            # [CMD] info
            elif cmd.startswith("info "):
                try:
                    # ligvo_name = cmd[5:].strip()
                    ligvo_name = detect_all_args(cmd)[1]
                    qjrligvo.info(ligvo_name)
                except IndexError:
                    print(f"\033[91m[QJRligvo] [Info] Wrong command usage -> No Ligvo name was specified. -> '{cmd}'\033[0m")

            # [CMD] modulelist
            elif cmd.startswith("modulelist "):
                try:
                    ligvo_name = detect_all_args(cmd)[1]
                    qjrligvo.module_list(ligvo_name)

                except IndexError:
                    print(f"\033[91m[QJRligvo] [Module List] Wrong command usage -> No Ligvo name was specified. -> '{cmd}'\033[0m")

            # [CMD] list
            elif cmd == "list":
                qjrligvo.list()

            # [CMD] rename
            elif cmd.startswith("rename "):
                try:
                    args = detect_all_args(cmd)
                    old_name = args[1]
                    new_name = args[2]
                    qjrligvo.rename(old_name, new_name)
                except IndexError:
                    print(f"\033[91m[QJRligvo] [Rename] Wrong command usage -> No Ligvo name/names were specified. -> '{cmd}'\033[0m")
            # [CMD] addmodule (Add module for an existing QJRligvo)

            elif cmd.startswith("addmodule "):
                try:
                    args = detect_all_args(cmd)

                    ligvo_name = args[1]
                    module_name = args[2]

                    qjrligvo.module_add(ligvo_name, module_name)

                except IndexError:
                    print(f"\033[91m[QJRligvo] [Add Module] Wrong command usage -> No Ligvo name or module name were specified -> '{cmd}'\033[0m")

            # [CMD] removemodule (Remove an existing module from QJRligvo)

            elif cmd.startswith("removemodule "):
                try:
                    args = detect_all_args(cmd)

                    ligvo_name = args[1] # Ligvo which we are going to remove some modules from
                    module_name = args[2] # Module name that we are going to remove from a target  QJRligvo

                    qjrligvo.module_remove(ligvo_name, module_name)

                except IndexError:
                    print(f"\033[91m[QJRligvo] [Remove Module] Wrong command usage -> No Ligvo name or module name were provided! -> '{cmd}'\033[0m")

            # [CMD] load
            elif cmd.startswith("load "):
                try:
                    db_name = detect_all_args(cmd)[1]
                    if len(qjrligvo.db) != 0:
                        confirmation = input("You have some ligvos already created in a memory. If you want to load the DB all of the momory-ligvos are going to be destroyed (y/N) $ ")
                        if confirmation.lower() != "y":
                            print("\033[92m[Cancelled]\033[0m")

                        else:
                            # db_name = detect_all_args(cmd)[1]
                            # qjrligvo.db = load_db(db_name)

                            new_db = load_db(db_name)
                            
                            qjrligvo.db = new_db
                            qjrligvo.filename = db_name

                            qjrligvo.postOffice.filename = db_name
                            qjrligvo.postOffice.update_postOffice_DB(qjrligvo.db)

                            dbname = db_name

                    else:

                        qjrligvo.db = load_db(db_name)
                        qjrligvo.filename = db_name

                        qjrligvo.postOffice.filename = db_name
                        qjrligvo.postOffice.update_postOffice_DB(qjrligvo.db)

                        dbname = db_name

                except IndexError:
                    print(f"\033[91m[QJRligvo] [Load DB] Wrong command usage -> No DB name was specified -> '{cmd}'. Use 'postoffice help' to get help.\033[0m")
                except Exception as e:
                    print(f"\033[91m[QJRligvo] [Load DB] ERROR -> '{e}'. Use 'postoffice help' to get help.\033[0m")

            # [CMD] history (No args)
            elif cmd == "history":
                c = 0
                for elem in history:
                    c += 1
                    print(f"{c} | {elem}")
                print(f"\nTotal -> {c}")

            # [CMD] postoffice
            elif cmd.startswith("postoffice "):
                postOfficeExec(postoffice, cmd[11:].strip())

            # [CMD] setdbpath
            elif cmd.startswith("setdbpath "):
                try:
                    filename = detect_all_args(cmd)[1]
                    if os.path.exists(filename):
                        print(f"\033[91mWrong path -> '{filename}'. It's already exists!\033[0m")
                    else:
                        qjrligvo.filename = detect_all_args(cmd)[1]
                        postoffice.filename = qjrligvo.filename
                        dbname = qjrligvo.filename

                        with open(filename, "w") as f:
                            json.dump(qjrligvo.db, f, indent=4, ensure_ascii=False)

                except IndexError:
                    print(f"\033[91m[QJRligvo] [Set DB Path] Wrong command usage -> No DB name was specified -> '{cmd}'. Use 'postoffice help' to get help.\033[0m")
                except Exception as e:
                    print(f"\033[91m[QJRligvo] [Set DB Path] ERROR -> '{e}'. Use 'postoffice help' to get help.\033[0m")
            # [CMD] edit
            elif cmd.startswith("edit "):
                try:
                    args = detect_all_args(cmd)

                    ligvo_name = args[1]
                    param = args[2]
                    new_value = args[3]

                    qjrligvo.edit(ligvo_name, param, new_value)

                except KeyError:
                    print(f"\033[91m[QJRligvo] [Edit Config] Wrong arguments were given! Do 'help' to get help about usage.")

                except Exception as e:
                    print(f"\033[91m[QJRligvo] ERROR -> {e}")

            # [CMD] description
            elif cmd.startswith("description "): qjrligvo.description(detect_all_args(cmd)[1])

            # [CMD] resave
            elif cmd == "resave":
                qjrligvo.save()
                print("Resaved successfully!")

            # [CMD] exit (No args)
            elif cmd == "exit":
                sys.exit(0)

            elif len(cmd.split()) == 0:
                pass

            # elif cmd.lower().strip() in ["set", "printmod", "disable", "addmodule", "removemodule",  
            elif cmd.lower().strip() in ["add", "delete", "rename","info", "modulelist", "addmodule", "removemodule", "postoffice", "load", "setdbpath"]:
                print("\033[92mYou didn't give any arguments for this command. Use 'help' command to get help of usage.\033[0m")

            else:
                print(f"\033[91mInvalid command -> '{cmd}'. Enter 'help' to get more information about a command usage!\033[0m")
    except KeyboardInterrupt:
        print(f"\033[93m\n[Interrupted]\033[0m")


# TESTING / RUNNING
if __name__ == "__main__":
    if len(sys.argv) > 1: ui(sys.argv[1])
    else: ui()
