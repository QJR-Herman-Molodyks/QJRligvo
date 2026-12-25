
<style>
    body {
        font-family: Consolas, Arial, sans-serif;
    }
    a {
        /*color: #4CAF50;*/
        color: #eeeeee;
        /*color: #000000;*/
        background-color: #4CAF50;
        /*text-decoration: underline;*/

        padding-top: 8px;
        padding-bottom: 7px;
        padding-left: 9px;
        padding-right: 9px;

        border-radius: 10px; 
        /*margin-top: 2000px;*/
    }
    a:hover {
        background-color: #033811;

        /*padding-top: 15px;*/
        /*padding-bottom: 15px;*/
        /*padding-left: 15px;*/
        /*padding-right: 15px;*/
    }
    .container {
        background-color: #2b303b;
        border-radius: 6px;
        color: #eeeeee;
        padding-left: 20px;
        padding-right: 20px;
        padding-top: 8px;
        padding-bottom: 5px;
    }

</style>

# QJRligvo v3.0
### Module tracking system
### Written <ins>FULLY</ins> by human

<hr>

### What is QJRligvo? (Philosophy)
**QJRligvo** is a System and is a modular unit.   
It is connected with a **QJRecosystem** (to **QJRphysicalEnvironment**)

<hr>

### QJRligvo Parameters

1. **Ligvo Name** - Name of QJRligvo
2. **Width** - Width of QJRligvo (in meters)
3. **Length** - Length of QJRligvo (in meters)
4. **Height** - Height of QJRligvo (in meters)
5. **QJRpostOffice** - Special component (an extension)
6. **Description** - Description of QJRligvo

<hr>

### Source File Tree

```tree
.
├── README.md
├── __init__.py      # Library Initialization File
├── __pycache__      # Compiled Python Cache
│   ├── __init__.cpython-312.pyc
│   ├── args.cpython-312.pyc
│   ├── management.cpython-312.pyc
│   ├── notifications.cpython-312.pyc
│   ├── parser.cpython-312.pyc
│   └── postOffice.cpython-312.pyc
├── args.py          # Command Arguments Handler
├── management.py    # Main QJRligvo control system
├── notifications.py # QJRligvo notification system
├── parser.py        # JSON Q-J-R Parser and Handler
├── postOffice.py    # Main QJRpostOffice control system
└── ui.py            # User Interface (Interactive REPL Console)
```

<hr>

### Running & QJRligvo API

#### Running a UI for QJRligvo (CLI)

```
python3 ui.py
```

#### Using an API in your Python script

```python
from management import * # Import QJRligvo Management API System
from postOffice import * # Import QJRpostOffice Management API System

PATH = "ligvo_db.qjr"

qjrligvo = QJRligvo(PATH)

# Then you can execute any command.
# Or even use ui.py to execute a console (REPL) commands, provided below.

```

**💡TIP** - You can use path ":memory:" to get a temporary in-memory database

<hr>

### System Documentation

<hr>

#### 1. Add (create QJRligvo)

<div class="container">
    Creates a new QJRligvo with a specified parameters.
</div>

**Parameters and usage**

**add** - command name    
**ligvo_name** - specify the name of the QJRligvo to be created   
**width** - specify the width of the QJRligvo    
**length** - specify the length of the QJRligvo    
**height** - specify the height of the QJRligvo     
**description** - specify the description of the QJRligvo    
**modules_name_1_and_then_unlimited** - specify the names of the modules to be added to the QJRligvo **(you can specify unlimited modules with scopes)**

```
add "<ligvo_name>" <width> <length> <height> "<description>" "<modules_name_1_and_then_unlimited>"
```

**Example**
```
add "My Ligvo" 10.4 5.3 1 "Ligvo Description" "Module1" "Module2" "Module3"
```

<hr>

#### 2. Delete (delete QJRligvo)

<div class="container">
    Deletes the specified QJRligvo.
</div>

**Parameters and usage**

**delete** - command name   
**ligvo_name** - ligvo name   

```
delete "<ligvo_name>"
```

**Example**

```
delete "My Ligvo"
```

<hr>

#### 3. List (QJRligvo list)

<div class="container">
    Shows a list of Ligvos.
</div>

**Parameters and usage**

**list** - command name   

```
list
```

<hr>

#### 4. Rename (Rename QJRligvo)

<div class="container">
    Renames the specified QJRligvo.
</div>

**Parameters and usage**

**rename** - command name   
**old_name** - old QJRligvo name
**new_name** - new QJRligvo name

```
rename "<old_name>" "<new_name>"
```

**Example**

```
rename "My Ligvo" "My new QJRligvo name"
```

<hr>

#### 5. Info (Information about QJRligvo)

<div class="container">
    Gives an information about specified QJRligvo.
</div>

**Parameters and usage**

**info** - command name   
**ligvo_name** - name of the QJRligvo for which to display information

```
info "<ligvo_name>"
```

**Example**

```
info "My Ligvo"
```

<hr>

#### 6. Module List (List of modules in QJRligvo)

<div class="container">
    Shows a list of modules in a specified QJRligvo.
</div>

**Parameters and usage**

**modulelist** - command name  
**ligvo_name** - specify the name of the QJRligvo for which to display a list of the modules

```
modulelist "<ligvo_name>"
```

**Example**

```
modulelist "My Ligvo"
```

<hr>

#### 7. Add Module (Add Module to QJRligvo)

<div class="container">
    Adds a module to a specified QJRligvo
</div>

**Parameters and usage**

**addmodule** - command name   
**ligvo_name** - name of the QJRligvo to which to add the module    
**module_name** - name of the module to add    

```
addmodule "<ligvo_name>" "<module_name>"
```

**Example**

```
addmodule "My Ligvo" "Computer"
```

<hr>

#### 8. Remove Module (Remove module from QJRligvo)

<div class="container">
    Removes a module from a specified QJRligvo
</div>

**Parameters and usage**

**removemodule** - command name
**ligvo_name** - name of QJRligvo
**module_name** - name of the module to remove

```
removemodule "<ligvo_name>" "<module_name>"
```

**Example**

```
removemodule "My Ligvo" "Computer"
```

<hr>

#### 9. Edit (Edit QJRligvo parameters)

<div class="container">
    Edits a specified parameters of QJRligvo (specified)
</div>

**Parameters and usage**

**edit** - command name   
**ligvo_name** - name of the QJRligvo to edit   
**parameter_name** - name of the parameter to edit  
**new_value** - new value  

```
edit "<ligvo_name>" <parameter> "<new_value>"
```

**Example**

```
edit "My Ligvo" width 10.4
```

<hr>

#### 10. Description (Description of QJRligvo)

<div class="container">
    Prints a description of a specified QJRligvo
</div>

**Parameters and usage**

**description** - command name  
**ligvo_name** - QJRligvo name

```
description "<ligvo_name>"
```

**Example**

```
description "My Ligvo"
```

<hr>

#### 11. Set DB Path (Set Database Path)

<div class="container">
    Sets Database path.
</div>

**Parameters and usage**

**setdbpath** - command name   
**db_path** - new path to the database

```
setdbpath "<db_path>"
```

**Example**

```
setdbpath "~/QJRligvo/my_ligvo_database.qjr"
```

<hr>

#### 12. QJRpostOffice (An Extension for QJRligvo)

<div class="container">
    QJRpostOffice - An Extension for QJRligvo.
</div>

<a href="https://github.com/QJR-Herman-Molodyks/QJRpostOffice">QJRpostOffice Repository with detailed information</a>

**Parameters and usage**

**postoffice** - command name  
**args** - arguments for an execution

```
postoffice <args>
```

**Example**

```
postoffice set "My Ligvo" 1.0 1.0 1.0 "USB Type-C Cable" "Keyboard"
```

<hr>

#### 13. Load (Load QJRligvo-DB)

<div class="container">
    Loads a Database of Ligvos
</div>

**Parameters and usage**

**load** - command name    
**db_path** - QJRligvo database path

```
load "<db_path>"
```

**Example**

```
load "~/QJRligvo/my_ligvo_database.qjr"
```

<hr>

#### 14. Resave (Resave DB)

<div class="container">
    Re-saves a database of Ligvos into a Path
</div>

**Parameters and usage**

**resave** - command name

```
resave
```

#### 15. History (Command history)

<div class="container">
    Prints the command history
</div>

**Parameters and usage**

**history** - command name

```
history
```

#### 16. Exit (Exit the program (system))

<div class="container">
    Exits the program (with code 0)
</div>

**Parameters and usage**

**exit** - command name

```
exit
```

<hr>

Developed by Q-J-R - Non Commercial Use Only, written fully by human.