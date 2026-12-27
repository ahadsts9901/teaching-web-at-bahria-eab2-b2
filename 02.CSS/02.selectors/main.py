# Ek list banayi hai jiska naam 'students' hai aur isme 6 naamon ko store kiya gaya hai
students = ["absar", "saqlain", "ibrahim", "hasan", "umar", "ali"]

# --- Indexing aur Slicing ---
print(students[0])    # Index 0 par maujood pehla naam print karega ("absar")
print(students[2])    # Index 2 par maujood teesra naam print karega ("ibrahim")
print(students[1:4])  # Index 1 se shuru hokar index 3 tak ke naam print karega (index 4 shamil nahi hota)
print(students[:4])   # Shuru (index 0) se lekar index 3 tak ke naam print karega
print(students[2])    # Dobara index 2 wala naam print karega ("ibrahim")
print(students[-1])   # Aakhri naam print karega (minus index peeche se ginti karta hai: "ali")
print(students[-3])   # Aakhir se teesra naam print karega ("hasan")

# --- List ki Length (Tadaad) ---
print(len(students))  # List mein total kitne students hain, unki tadaad print karega (yahan 6 aayega)

# --- List se Data Hatana (Removing) ---
students.pop()        # List ke aakhri item ("ali") ko delete kar dega
print(students)       # Update hui list print karega

students.pop(3)       # Index 3 par maujood item ("hasan") ko delete kar dega
print(students)       # Update hui list print karega

# --- List mein Data Shamil Karna (Adding) ---
students.append("fahad")  # List ke aakhir mein "fahad" ko add kar dega
students.append("hamza")  # List ke aakhir mein "hamza" ko add kar dega
print(students)           # Update hui list print karega

students.insert(2, "awais")  # Index 2 ki jagah par "awais" ko add karega (baqi naam aagay khisak jayenge)
print(students)              # Update hui list print karega

# --- Aakhri Length ---
print(len(students))  # Tamam tabdeeliyon ke baad list mein total students ki nayi tadaad print karega (7)