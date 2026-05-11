from elements import elements
from orbitals import orbitals

valid_orbital = ["s", "p", "d", "f"]
while True :
    print("Here We Calculate The Effective Nuclear charge On An Electron...")
    print()
    element = input("Enter The Symbol Of Your Element : ").strip()
    element = element.replace(" ","")
    x = input("Enter The Subshell : ").strip()
    x = x.replace(" ","")

    if not x:
        print("Input cannot be empty!")
        continue

    i = 0
    while i < len(x) and x[i].isdigit():
        i = i + 1

    if i == 0 or i == len(x):
        print("Invalid Format")
        continue

    shell = int(x[:i])
    orbital = x[i:].lower()

    if shell > 7 or shell < 1:
        print("Invalid Shell")
        continue

    if orbital not in valid_orbital:
        print("Enter a valid orbital")
        continue
    if element not in elements :
        print("Invalid element")
        continue

    break
    

# electronic config where key is the subshell(eg - 1s) amnd value is the number of electron it contains(eg - 2)
atomic_number = elements[element]
config = {}
capacity = atomic_number
for key, value in orbitals.items():
    if capacity <= 0 :
        break
    if value <= capacity:
        config[key] = value
        capacity = capacity - value
    else:
        if capacity != 0 :
            config[key] = capacity
            capacity = 0

# calculate screening const
screening_const = 0
n = 0

if element == "H" :
    screening_const = 0.01

# when valence electron in s or p orbital
elif orbital == "s" or orbital == "p" :
    for key, value in reversed(list(config.items())):
        
        i = 0
        while i < len(key) and key[i].isdigit():
            i = i + 1

        current_shell = int(key[:i]) # eg - 1,2,3,4,5
        current_orbital = key[i:] # eg - s,p,d
        current_electrons = 0

        if current_shell > shell :
            continue
                    
        if current_shell == shell :
            if current_orbital == "s" or current_orbital == "p":
                if current_orbital == orbital:
                    current_electrons = value - 1
                else:
                    current_electrons = value
            
                n = 0.35 * current_electrons
                screening_const = screening_const + n

        if current_shell == shell - 1:
            current_electrons = value
            n = 0.85 * current_electrons
            screening_const = screening_const + n
            
        if current_shell < shell - 1:
            current_electrons = value
            n = 1 * current_electrons
            screening_const = screening_const + n

# when valence electron in d or f orbital
elif orbital == "d" or orbital == "f" :
    keys_list = list(config.keys())

    for key, value in reversed(list(config.items())):
        current_index = keys_list.index(key)
        target_key = f"{shell}{orbital}"
        if target_key not in config:
            continue
        target_index = keys_list.index(f"{shell}{orbital}")
        
        i = 0
        while i < len(key) and key[i].isdigit():
            i = i + 1

        current_shell = int(key[:i]) # eg - 1,2,3,4,5
        current_orbital = key[i:] # eg - s,p,d
        current_electrons = 0

        if current_shell > shell :
            continue
                    
        if current_shell == shell :
            if current_orbital == orbital :
                current_electrons = value - 1
                n = 0.35 * current_electrons
                screening_const = screening_const + n
            else:
                current_electrons = value
                n = 1 * current_electrons
                screening_const = screening_const + n
            
                

        elif current_index < target_index :
            current_electrons = value
            n = 1 * current_electrons
            screening_const = screening_const + n

z_eff = atomic_number - screening_const
print(f"Effective Nuclear Charge on {x} electron of {element} is {z_eff : .2f}")

    