students = [
    {"name": "An", "gpa": 7.2},
    {"name": "Bình", "gpa": 9.5},
    {"name": "Cường", "gpa": 6.8},
    {"name": "Dũng", "gpa": 8.4}
]
n =  len(students)
for i in range(n):
    swap = False
    for j in range(n-1-i):
        if students[j]['gpa'] < students[j+1]['gpa']:
            students[j] , students[j+1] = students[j+1] , students[j]
            swap = True

print("BẢNG XẾP HẠNG SINH VIÊN (BUBBLE SORT - GPA GIẢM DẦN)")
for i,student in enumerate(students):
    print(f"TOP {i+1}: {student['name']} - {student['gpa']} điểm")
