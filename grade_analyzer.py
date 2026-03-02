# Task 1 — Process the Scores
def process_scores(students):
    averages = {}
    
    for name, scores in students.items():
        total = 0
        for score in scores:
            total += score
        
        avg = total / len(scores)
        averages[name] = round(avg, 2)
    
    return averages


# Task 2 — Classify the Grades
def classify_grades(averages):
    classified = {}
    
    
    grade_A = 90
    grade_B = 75
    grade_C = 60
    
    for name, avg in averages.items():
        if avg >= grade_A:
            grade = 'A'
        elif avg >= grade_B:
            grade = 'B'
        elif avg >= grade_C:
            grade = 'C'
        else:
            grade = 'F'
        
        classified[name] = (avg, grade)
    
    return classified


# Task 3 — Generate the Report
def generate_report(classified, passing_avg=70):
    passed = 0
    failed = 0
    total_students = len(classified)
    
    print("===== Student Grade Report =====")
    
    for name, (avg, grade) in classified.items():
        if avg >= passing_avg:
            status = "PASS"
            passed += 1
        else:
            status = "FAIL"
            failed += 1
        
        print(f"{name:<10} | Avg: {avg:.2f} | Grade: {grade} | Status: {status}")
    
    print("================================")
    print(f"Total Students : {total_students}")
    print(f"Passed         : {passed}")
    print(f"Failed         : {failed}")
    
    return passed



if __name__ == "__main__":
    students = {
        "Sumit": [85, 90, 84],
        "Rohit": [60, 65, 62],
        "Sanju": [95, 98, 96]
    }
    
    
    averages = process_scores(students)
    
    
    classified = classify_grades(averages)
    
    
    generate_report(classified)