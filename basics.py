#Variables
print("Hello world")
x = 6;
x= "Ak"; # dynamicall typed
age = 26;
check = False;
print(x,age,check);

# Conditions
print("Conditions");
x = 5;
if x > 18:
    print("Perfect : He can vote")
elif x == 18:
    print("Now he is eligible")
else:
    print("No wait for some years")

# Loops
print("Loops")
#Normal Loops
for i in range(5):
    print(i);
# Range with gap
for i in range(10,0,-2):
    print(i);

print("List, arr");
#List,arr
l = [11,22,33,44];
#One way
for x in l:
    print(x);
#2nd way: by accessing index
for i in range(len(l)):
    print(l[i]);
#3rd way:Both index and value: use enumerate
for i,x in enumerate(l):
    print(i, x);

# Break pass continue keywords
arr= [1,2,3,4];
for x in arr:
    if(x == 1): pass; # Like empty braces: moving to next line do nothing
    if(x == 2): continue;    
    if(x == 4): break;
    print(x);

# printing on the screens well
print(f"hi {x}");
print(f"trying to print values in pythn{age} and also {check}");

# Function
def calculator(a, b):
    print(f"sum:{a+b}");
    print(f"sub: {a-b} ");
    print(f"prod{a*b}");
    print(f"div{a/b}");

calculator(1,2);

#Exception handling
def safe_divide(a,b):
    ans = None;
    try:
        ans = a/b;
    except ZeroDivisionError:
        print("trying to divide by 0: pls check and try again!");
    finally:
        print(f"always executes:{ans}");

    return ans;


ans = safe_divide(1,0); # new varaible: above one is scope in method only
print(f"ans from func call is {ans}");

# Classes and Object
class A:
    def __init__(self,nam="def",ag=1):
        self.name = nam;
        self.ag = ag;
        print(f"Default constructor: age:{self.ag} and name:{self.name}");

obj = A();
obj2 = A("Chetan");
obj3 = A("Chetan", 7);


# List tupes dic set map
lst = [1,2,"Ak", 12, True];
for x in lst:
    print(x);

lst[2]="CB";
print(lst[2]);
print("Checking for inbuilt method");
lst.append(7);
lst.remove("CB");
for x in lst:
    print(x);
#Tuples
twoval = (1,2);
x, y = twoval # unpacking
print(f"tuples unpacked val:{x} and{y}");

#twoval[0] = 1; # Not allowed:immutable

# Dictonary
print("Starting Dict");
di ={}; #Empty declartion of a dictonary

di = {
    "Che":1,
    "Ak":2,
    "P":3
};
print(f"printing {di['Che']},{di['Ak']},{di['P']}");
di["Che"] = 7; # Key is case sensitive
print(f"printing after update {di['Che']},{di['Ak']},{di['P']}");
if("Che" in di):
    print("Yes, able to find that this key exist in dict");

# Accesing dictonary elements using loops
for key,value in di.items():
    print(key,value);
    
print(di.get("Che"));
print(di.get("P",0));
print(di.get("A",0)); # 0 is fall back value

# Sets
print("Starting sets");
s1 = set(); # Empty declartion of a set
s = {1,2,3,4}; # since right side is {} it is telling that this will be set only
j = {6,4,8};
print(f"Intersect:{s & j}");
print(f"Union:{s | j}"); # 4 will come only one time
print(f"Except:{s - j}");
s.add(1); #  since already exist nothing will change
s.add(78);
#s[0] = 12; # MUTUABLE but use add or append function
print(f"printing set: {s}");

# Strings
print("Starting strings");
s = "        cheTan batra        "
print(f"before strip, the original one:{s}");
x = s.strip();
print(f"after strip, the new one:{x}");
t = s[::-1];
print(f"Reverse string of s: {t}");
print(f"Uppder: {s.upper()}, lower:{s.lower()}");
print(s);
x = s.replace("batra", "Ak");
print(x);

#Slicing
l = [11,12,13,14,15];
print(f"slicing start and end(which is not included):{l[1:2]}");
print(f"only end(which is not included):{l[:2]}");
print(f"slicing from back:{l[-2:]}");
print(f"reverse:{l[::-1]}");

#Comprehensions : Shorter way of writing some logic
li = [1,2,3,4];
ans = [x*x for x in li]; # squaring the list and storing it in ans
ans1 = [x+3 for x in li if x > 2];
print(f"Checking ans: Square{ans} and sum{ans1}");
