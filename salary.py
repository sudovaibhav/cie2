import sys
if len(sys.argv) == 3:
    script_name = sys.argv[0]
    salary = float(sys.argv[1])
    bonus = float(sys.argv[2])
    total = ((bonus/100) * salary + salary)
else:
    print("Using default arguments")
    script_name = sys.argv[0]
    salary = 100000
    bonus = 10
    total = ((bonus/100) * salary + salary)   
    
print(f"Final salary: {total}") 