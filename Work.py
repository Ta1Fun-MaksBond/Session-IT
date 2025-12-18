m = 3
n = 3
matrix = []

def sum(matrix):
    n = len(matrix)
    main_d = 0
    secondary_d = 0
    for i in range(n):
        main_d += matrix[i][i]
        secondary_d += matrix[i][n - 1 - i]
        
    return main_d, secondary_d

def rotate(matrix):
    n = len(matrix)
    r = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            r[j][n - 1 - i] = matrix[i][j]
    return r

for i in range(m):
    row = list(map(int, input(f"Рядок {i + 1}: ").split()))
    matrix.append(row)

print("Матриця:")
for row in matrix:
    print(row)
result = sum(matrix)
print("Сума по діагоналям (головна, побічна):", result)

rotated = rotate(matrix)
print("Повернута на 90 градусів матриця:")
for row in rotated:
    print(row)