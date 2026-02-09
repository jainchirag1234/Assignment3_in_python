def student_marks():
    student_data = {}

    while True:
        roll_no = input("Enter Roll Number (or 0 to stop): ")
        if roll_no == "0":
            break

        marks = []
        for i in range(1, 4):
            mark = int(input(f"Enter marks for Subject {i}: "))
            marks.append(mark)
        
        student_data[int(roll_no)] = marks  # Store marks as a list

    # Display data in tabular format
    print("\n Roll No   Mark-1   Mark-2   Mark-3   Total")
    print("-" * 40)
    for roll_no, marks in student_data.items():
        total = sum(marks)
        print(f"{roll_no:<8} {marks[0]:<8} {marks[1]:<8} {marks[2]:<8} {total:<8}")

student_marks()
 
