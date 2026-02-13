# Create a function that displays student details using keyword arguments

def student_info(**args):
    for key, value in args.items():
        print(f"{key}: {value}")

student_info(name="Reman", course="data_Science", city="Mumbai")