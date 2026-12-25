import json
global App
App=True
id_count=0
info_dict={

}
bin=[]


def export(Name="todolist"):
    with open(f"{Name}.json","w") as file:
        json.dump(info_dict,file,indent=4)

def load(filename):
    with open(filename,"r") as file:
        temp_dict=json.load(file)
        for x in temp_dict:
            info_dict[int(x)]=temp_dict[x]
        else:
            global id_count
            id_count=(max(info_dict, default=0))
            print(info_dict)
        
            
        


def m_input():
    #find the arguments needed
    u_input=input("todo-list ").strip()
    command=u_input.split(maxsplit=1)[0]
    if command in methods:
        args=methods[command][1]

        #split the input for the amount of args
        u_method=u_input.split(maxsplit=args)
        u_method.pop(0)

        #pack the args into a tuple/list to be executed in the function
        try:
            methods[command][0](*u_method)
        except TypeError:
            print(f"Missing Argument for {command}, type 'help' for commands")
            
        print("Command not found, type 'help' for list of commands")
    return

    
    #print(var)

def valid_state_check(state,default_state=False):
    if state!="pending" and state!="completed" and state!="not completed":
            if default_state!=False:
                print(f"Not a valid state, defaulting to '{default_state}'")
            return default_state
    else:
        return state

def None_check(item):
    if item is None:
        print(f"{item} was not given")
        return False
    else:
        return True

def add(item=None):
    if item is None:
        print("'add' requires an Item")
        print("None was given")
        return
    global id_count
    id_count+=1
    info_dict.update({id_count: {"state": "not completed", "content": str(item).strip()}})
    

def update(id=None,item=None):
    if id is None:
        print("'update' requires an ID")
        print("None was given")
        return
    try:
        id=int(id)
        if item is None: 
            print("No New value was given.")
            print("No changes made.")
            return
        try:
            info_dict[id]["content"]=str(item)
        except KeyError:
            print("ID does not exist.")
    except ValueError:
        print("No/Non ID given")

    
   

def update_state(id=None,state=None):
    try:
        if id is None:
            print("'update_state' requires an ID")
            print("None was given")
            return
        id=int(id)
        if state is None:
            print("No state value was given.")
            print("No changes made.")
            return
        else:
            state=valid_state_check(state,"not completed")
        try:
            info_dict[id]["state"]=state
        except KeyError:
            print("ID does not exist")
        except:
            print("Unknown Error occured")
    except ValueError:
        print("No/Non ID given")
    
    

def delete(id=None):
    if id is None:
        print("No/Non ID given")
        return
    try:
        id=int(id)
    except ValueError:
        print("Invalid ID given")
        return
    try:
        info_dict.pop(id)
    except KeyError:
        print("ID does not exist.")
    

    
    

def view(type="list"):
    if type=="list":
        for x in info_dict:
            print(f"ID {x}: {info_dict[x]['content']} // {info_dict[x]['state']}")
    else:
        if valid_state_check(type):
            for x in info_dict:
                if info_dict[x]["state"]==type:
                    print(info_dict[x]["content"])
        else:
            print("Not a valid state, type 'help' for valid states")

def view_bin():
    print(bin)

def help():
    print("Valid states are: 'not completed','pending','completed'")
    print("'*' means an argument is optional")
    for x in methods:
        try:
            print(methods[x][2])
        except IndexError:
            continue
def exit():
    global App
    App=False
   

methods={
    "add":[add,1,"add [item]: add a new list item"],
    "update":[update,2,"update [ID][item]: update the content of an ID, state is by default not completed"],
    "update_state":[update_state,2,"update_state [ID][state]: update an ID's state to one of the three valid states"],
    "delete":[delete,1,"delete [ID]: delete a specific ID"],
    "view":[view,1,"view [*state]: view list or only certain states"],
    "help":[help,0,"help: gives a list of valid commands"],
    "exit":[exit,0,"exit: stops the application"],
    "export":[export,1,"export [*name]: export your todolist as a json"],
    "load":[load,1,"load [filename]: Load in a saved Json file"]
    #"view_bin":[view_bin,0,"view bin: view bin content"]
}

print("type 'help' for a list of commands")
while App:
    m_input()
    
