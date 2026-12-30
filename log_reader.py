filename="app.txt"

try:
    with open(filename,'r') as f:
        total_lines=0
        error_lines=0
        for line in f:
            total_lines+=1
            if "ERROR" in line:
                error_lines+=1
except FileNotFoundError:
    print("File not found",filename)
else:
    with open("Summary.txt",'w') as out:
        out.write(f"Total number of lines in log file :{total_lines}\n")
        out.write(f"Total Number of lines containing ERROR :{error_lines}\n")
    print("Summary file created successfully")