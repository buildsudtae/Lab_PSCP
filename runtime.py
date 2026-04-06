# รวมลิสต์ของชื่อและอายุเป็นคู่ทูเพิล
names = ['Alice', 'Bob', 'Charlie']
ages = [25, 30, 22]
combined = list(zip(names, ages))
print(combined)  # Output: [('Alice', 25), ('Bob', 30), ('Charlie', 22)]

# แยกค่าจาก zip กลับมาเป็นลิสต์
zipped = zip(names, ages)
names_unzipped, ages_unzipped = zip(*zipped)
print(names_unzipped)  # Output: ('Alice', 'Bob', 'Charlie')
print(ages_unzipped)   # Output: (25, 30, 22)
