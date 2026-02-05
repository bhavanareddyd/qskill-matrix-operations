import numpy as np

def input_matrix(rows, cols):
    matrix = []
    print(f"Enter values for {rows}x{cols} matrix:")
    for i in range(rows):
        row = list(map(float, input(f"Row {i+1}: ").split()))
        matrix.append(row)
    return np.array(matrix)

print("MATRIX OPERATIONS TOOL")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Transpose")
print("5. Determinant")

choice = int(input("Enter your choice (1-5): "))

if choice in [1, 2, 3]:
    r1 = int(input("Enter number of rows for Matrix A: "))
    c1 = int(input("Enter number of columns for Matrix A: "))
    A = input_matrix(r1, c1)

    r2 = int(input("Enter number of rows for Matrix B: "))
    c2 = int(input("Enter number of columns for Matrix B: "))
    B = input_matrix(r2, c2)

    if choice == 1:
        if A.shape == B.shape:
            print("Result (Addition):")
            print(A + B)
        else:
            print("Addition not possible")

    elif choice == 2:
        if A.shape == B.shape:
            print("Result (Subtraction):")
            print(A - B)
        else:
            print("Subtraction not possible")

    elif choice == 3:
        if A.shape[1] == B.shape[0]:
            print("Result (Multiplication):")
            print(np.dot(A, B))
        else:
            print("Multiplication not possible")

elif choice == 4:
    r = int(input("Enter rows: "))
    c = int(input("Enter columns: "))
    A = input_matrix(r, c)
    print("Transpose:")
    print(A.T)

elif choice == 5:
    r = int(input("Enter rows: "))
    c = int(input("Enter columns: "))
    if r == c:
        A = input_matrix(r, c)
        print("Determinant:")
        print(np.linalg.det(A))
    else:
        print("Determinant only possible for square matrix")

else:
    print("Invalid choice")
