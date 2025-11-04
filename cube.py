from math import factorial
import json

fact = [factorial(i) for i in range(8)]
state = [0, 1, 2, 3, 4, 5, 6, 7]
co = [0, 0, 0, 0, 0, 0, 0, 0]
tempco = [0, 0, 0, 0, 0, 0, 0, 0]
temp = [0, 0, 0, 0, 0, 0, 0, 0]
list_of_moves = ["F","FFF","R","RRR","D","DDD"]
prime = 0
scramble = input("Enter the scramble:") # U D F R L B Tperm:RUR'U'R'FR2U'R'U'RUR'F'
                                                #Yperm :FRU'R'U'RUR'F'RUR'U'R'FRF'

with open("key.txt") as f:
    key = [json.loads(line) for line in f]


correction = {
    0:[0, 1, 2, 3, 4, 5, 6, 7],
    1:[3, 0, 1, 2, 7, 4, 5, 6],
    2:[2, 3, 0, 1, 6, 7, 4, 5],
    3:[1, 2, 3, 0, 5, 6, 7, 4],
    4:[4, 7, 6, 5, 0, 3, 2, 1],
    5:[5, 4, 7, 6, 1, 0, 3, 2],
    6:[6, 5, 4, 7, 2, 1, 0, 3],
    7:[7, 6, 5, 4, 3, 2, 1, 0]
}

correction_2 = {
    0:[0, 1, 2, 3, 4, 5, 6, 7],
    1:[0, 3, 7, 4, 1, 2, 6, 5], 
    2:[0, 4, 5, 1, 3, 7, 6, 2]
}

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

#formating the use's input

scramble = list (scramble)
for i,n in enumerate(scramble):
    if n =="'":
        scramble[i] = 2*scramble[i-1]
    if n =="2":
        scramble[i] = scramble[i-1]
expanded = []
for m in scramble:
    if len(m) > 1:
        expanded.extend(list(m))  # turn "UU" → ["U","U"]
    else:
         expanded.append(m)
scramble=expanded.copy()

#turning the cube

for m in list(scramble):
    for i,n in enumerate(state):
        temp[i+move[m]["cp"][i]]=n
        tempco[i]=co[i+move[m]["iv"][i]]+move[m]["co"][i]
    state = temp.copy()
    co = tempco.copy()



#anchoring a piece

adjust_i = co[0]%3
anchor = 0 if state[0] in [0,2,5,7] else 1

if adjust_i == 1:
    for i,n in enumerate(co):
        piece = 0 if state[i] in [0,2,5,7] else 1
        if abs(anchor-piece) == 0:
            co[i]+=2
        else:
            co[i]+=1

if adjust_i == 2:
    for i,n in enumerate(co):
        piece = 0 if state[i] in [0,2,5,7] else 1
        if abs(anchor-piece) == 0:
            co[i]+=1
        else:
            co[i]+=2

for i,n in enumerate(co):
    co[i] = (n%3)

origin = state[0]
for i,n in enumerate(state):
    state[i] = correction[origin][n]
for i,n in enumerate(state):
    state[i] = correction_2[adjust_i][n]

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

#finding the root 

def turn_needed(a,b):
    s1,c1 = decode(a)
    for n in list_of_moves:
        e,f = one_move(s1,c1,n)
        if encode(e,f) == b :
            n = {"F":"F","D":"D","R":"R","FFF":"F'","DDD":"D'","RRR":"R'"}[n]
            return n
    return "Not found"
        
    
def one_move(state,co,m):
    for moves in list(m):
        for i,n in enumerate(state):
            temp[i+move[moves]["cp"][i]] = n
            tempco[i] = co[i+move[moves]["iv"][i]]+move[moves]["co"][i]
        state = temp.copy()
        co = tempco.copy()
    for i,n in enumerate(co):
        co[i] = n%3
    return state,co

def generating_solution(x):
    solution = [x]
    position = x
    while position != 0:
        solution.append(key[position])
        position = key[position]
    return solution

def translate_solution(solution):
    global k
    answer = []
    k = solution.copy()
    for i in range(len(solution)-1):
        answer.append(turn_needed(solution[i],solution[i+1]))
    return answer
    

Solution = translate_solution(generating_solution(encode(state,co)))

# formating the solution


double = 0
for i in range(len(Solution)-1):
    if Solution[i]==Solution[i+1]:
        if Solution[i].endswith("'"):
            Solution[i] = Solution[i][:-1]+"2"
        else:
            Solution[i] = Solution[i]+"2"
        Solution[i+1] = " "
        double +=1
for _ in range(double):
    Solution.remove(" ")



print("Solution:",*Solution)