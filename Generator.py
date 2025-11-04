from math import factorial
import json



new_focus = [0]
key = [-1 for _ in range(3674160)]
key[0] = 0
fact = [factorial(i) for i in range(8)]
state = [0, 1, 2, 3, 4, 5, 6, 7]
co = [0, 0, 0, 0, 0, 0, 0, 0]
tempco = [0, 0, 0, 0, 0, 0, 0, 0]
temp = [0, 0, 0, 0, 0, 0, 0, 0]
order = ["F","FFF","R","RRR","D","DDD"]
prime = 0


move = {
    'U': {
        'cp': [3, -1, -1, -1, 0, 0, 0, 0],  
        'co': [0, 0, 0, 0, 0, 0, 0, 0],  
        'iv': [1, 1, 1, -3 , 0, 0, 0, 0],
    },
    'R': {
        'cp': [0, 0, 1, 4, 0, 0, -4, -1], 
        'co': [0, 0, 1, 2, 0, 0, 2, 1],
        'iv': [0, 0, 4, -1, 0, 0, 1, -4]
    },
    'F': {                              
        'cp': [0, 1, 4, 0, 0, -4, -1, 0], 
        'co': [0, 1, 2, 0, 0, 2, 1, 0],
        'iv': [0, 4, -1, 0, 0, 1, -4, 0]
    },
    'D': {
        'cp': [0, 0, 0, 0, 1, 1, 1, -3], 
        'co': [0, 0, 0, 0, 0, 0, 0, 0], 
        'iv': [0, 0, 0, 0, 3, -1, -1, -1]
    },
    'L': {
        'cp': [1, 4, 0, 0, -4, -1, 0, 0],
        'co': [1, 2, 0, 0, 2, 1, 0, 0],
        'iv': [4, -1, 0, 0, 1, -4, 0, 0]
    },
    'B': {
        'cp': [4, 0, 0, -3, 3, 0, 0, -4],
        'co': [2, 0, 0, 1, 1, 0, 0, 2],
        'iv': [3, 0, 0, 4, -4, 0, 0, -3]
    },
}

#turning the cube


def one_move(state,co,m):
    for moves in list(m):
        for i,n in enumerate(state):
            temp[i+move[moves]["cp"][i]] = n
            tempco[i] = co[i+move[moves]["iv"][i]]+move[moves]["co"][i]
        state = temp.copy()
        co = tempco.copy()
        for i,n in enumerate(co):
            co[i] = (n%3)
    return state,co

# int encoding

def encode(state,co):
    state.pop(0)
    lehmer = [0, 0, 0, 0, 0, 0, 0]
    A = 0
    for i,n in enumerate(state):
        for j in state[i+1:]:
            if n > j:
                lehmer[i]+=1
        
    for i,n in enumerate(lehmer[0:]):
        A+=n*fact[6-i]*729
    for i in range(1,7):
        A+=co[i]*(3**(6-i))
    return A

def decode(x):
    array = [1, 2, 3, 4, 5, 6, 7]
    state = [0, 0, 0, 0, 0, 0, 0, 0]
    orient = x%729
    order = int((x-(x%729))/729)
    base_3 = [730, 243, 81, 27, 9, 3, 1, 1]
    lehmer = [720, 120, 24, 6, 2, 1, 1]
    for i,n in enumerate(lehmer):     
        temp = order//n
        order-=temp*lehmer[i]
        lehmer[i] = temp
    for i,n in enumerate(base_3):
        base_3[i] = orient//n
        orient=orient%n
    base_3[7]=(3-sum(base_3)%3)%3
    for i,n in enumerate(lehmer):
        state[i+1] = array[n]
        array.remove(array[n])
    return state,base_3

#brute force
for _ in range(14):
    focus = new_focus.copy()
    new_focus = []
    for i in focus: 
        pos,ori = decode(i)
        for move_ in order:
            k = one_move(pos,ori,move_)
            number = encode(k[0],k[1])
            if key[number] == -1:
                key[number] = i
                new_focus.append(number)




with open("Map.txt", "w") as f:  
    for item in key:
        f.write(f"{item}\n")



print("Done")