import csv
print("Basic CSV Reading");
with open("drug.csv", "r", newline="", encoding="utf-8") as f:
    text  = f.read();
print(text);

with open("drug.csv", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    #DictReader reads row by row: it makes first row as key of dict and then from next row it map them into values
    data = list(reader);

print("Reading files after store the dict in a list")
for x in range(len(data)):
    print(data[x]["price"])

# Writing into a file using Pythn
print(" Basic Writing in a file")
with open("output.txt", "a", encoding="UTF-8") as f:
    #\n for line break and w: delete the existing content, write fresh
    # a: keeps on adding in the exisitng file, don't delete anything
    f.write("Hello\n");
    f.write("chetan\n");

print("Writing in a csv")
data = [
     {"id": 1, "name": "Paracetamol", "price": 25.5},
    {"id": 2, "name": "Ibuprofen", "price": 40.0}
    ]
with open("output.csv", "w", newline="", encoding="UTF-8")as f:
    writer = csv.DictWriter(f,fieldnames=["id","name","price"]);
    writer.writeheader(); # writes keys
    writer.writerows(data); # writes corresponding values

