student_data = {
    "id1" : {
        "Student": ["Sara"],
        "Class" : ["V"],
        "Integration" : ["Maths, English, Science"]
        },
    "id2" : {
        "Student" : ["Mathew"],
        "Class" : ["V"],
        "Integration" : ["Cricket, Art, Piano"]
        },
    "id3" : {
        "Student": ["Sara"],
        "Class" : ["V"],
        "Integration" : ["Maths, English, Science"]
        },
    "id4" : {
        "Student" : ["Surya"],
        "Class" : ["V"],
        "Integration" : ["Painting, Football, Physics"]
        },
    }

result = {}
for key,value in student_data.items():
    if value not in result.values():
        result[key] = value

print(result)
