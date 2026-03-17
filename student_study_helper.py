# ============================================================
# Student Study Helper & Grade Tracker
# Author: Arpit Pareek | Shrimadhopur, Rajasthan, India
# Purpose: A tool for students — especially in rural areas —
#          to track grades, set goals, and stay motivated.
#          Inspired by my vision of using AI for education.
# ============================================================

# ---- DATA STORAGE ----
subjects = {}
study_goals = []
motivational_quotes = [
    "The secret of getting ahead is getting started. — Mark Twain",
    "Education is the most powerful weapon to change the world. — Nelson Mandela",
    "Small daily improvements lead to stunning results. — Kaizen Philosophy",
    "The expert in anything was once a beginner. — Helen Hayes",
    "Dream big, start small, but most of all — start. — Simon Sinek",
    "Success is the sum of small efforts repeated day in and day out.",
    "Don't watch the clock; do what it does — keep going. — Sam Levenson",
    "Your limitation is only your imagination.",
    "Push yourself, because no one else is going to do it for you.",
    "The harder you work for something, the greater you'll feel when you achieve it."
]

# ---- FUNCTIONS ----

def add_subject():
    """Add a new subject"""
    name = input("Enter subject name: ").strip()
    if not name:
        print("Subject name cannot be empty!")
        return
    
    if name in subjects:
        print(f"Subject '{name}' already exists!")
        return
    
    subjects[name] = []
    print(f"✅ Subject '{name}' added successfully!")

def add_marks():
    """Add marks for a subject"""
    if not subjects:
        print("No subjects added yet! Add a subject first.")
        return
    
    print("\nAvailable subjects:")
    for i, subject in enumerate(subjects.keys(), 1):
        print(f"  {i}. {subject}")
    
    name = input("Enter subject name: ").strip()
    
    if name not in subjects:
        print(f"Subject '{name}' not found!")
        return
    
    try:
        marks = float(input(f"Enter marks for {name} (0-100): "))
        if marks < 0 or marks > 100:
            print("Marks must be between 0 and 100!")
            return
        
        test_name = input("Enter test/exam name (e.g. Unit Test 1): ").strip()
        if not test_name:
            test_name = f"Test {len(subjects[name]) + 1}"
        
        subjects[name].append({"test": test_name, "marks": marks})
        print(f"✅ {marks} marks added for {name} ({test_name})")
        
    except ValueError:
        print("Please enter a valid number!")

def calculate_average(marks_list):
    """Calculate average from list of mark records"""
    if not marks_list:
        return 0
    total = sum(record["marks"] for record in marks_list)
    return total / len(marks_list)

def get_grade(average):
    """Convert percentage to grade"""
    if average >= 90:
        return "A+ (Outstanding)"
    elif average >= 80:
        return "A  (Excellent)"
    elif average >= 70:
        return "B+ (Very Good)"
    elif average >= 60:
        return "B  (Good)"
    elif average >= 50:
        return "C  (Average)"
    elif average >= 40:
        return "D  (Pass)"
    else:
        return "F  (Fail — Study harder!)"

def view_report():
    """Show full grade report"""
    if not subjects:
        print("No subjects added yet!")
        return
    
    print("\n" + "="*55)
    print("           GRADE REPORT CARD")
    print("           Student: Arpit Pareek")
    print("="*55)
    
    all_averages = []
    
    for subject, marks_list in subjects.items():
        if marks_list:
            avg = calculate_average(marks_list)
            all_averages.append(avg)
            grade = get_grade(avg)
            
            print(f"\n📚 {subject}")
            print(f"   Tests taken: {len(marks_list)}")
            
            for record in marks_list:
                print(f"   • {record['test']}: {record['marks']}/100")
            
            print(f"   Average: {avg:.2f}%")
            print(f"   Grade:   {grade}")
        else:
            print(f"\n📚 {subject}")
            print("   No marks recorded yet.")
    
    if all_averages:
        overall = sum(all_averages) / len(all_averages)
        print("\n" + "="*55)
        print(f"  OVERALL AVERAGE: {overall:.2f}%")
        print(f"  OVERALL GRADE:   {get_grade(overall)}")
        
        # Find best and weakest subject
        best = max(subjects.items(), key=lambda x: calculate_average(x[1]) if x[1] else 0)
        weak = min(subjects.items(), key=lambda x: calculate_average(x[1]) if x[1] else 101)
        
        if best[1]:
            print(f"  BEST SUBJECT:    {best[0]} ({calculate_average(best[1]):.1f}%)")
        if weak[1]:
            print(f"  NEEDS WORK:      {weak[0]} ({calculate_average(weak[1]):.1f}%)")
        print("="*55)

def set_goal():
    """Set a study goal"""
    print("\n📎 SET A STUDY GOAL")
    goal = input("What is your goal? (e.g. Score 90% in Maths by March): ").strip()
    
    if goal:
        study_goals.append({"goal": goal, "done": False})
        print(f"✅ Goal saved: '{goal}'")
    else:
        print("Goal cannot be empty!")

def view_goals():
    """View all study goals"""
    if not study_goals:
        print("No goals set yet! Set a goal to stay motivated.")
        return
    
    print("\n🎯 YOUR STUDY GOALS:")
    print("-" * 40)
    
    for i, goal_item in enumerate(study_goals, 1):
        status = "✅ DONE" if goal_item["done"] else "⏳ IN PROGRESS"
        print(f"{i}. {goal_item['goal']} [{status}]")

def mark_goal_done():
    """Mark a goal as completed"""
    view_goals()
    
    if not study_goals:
        return
    
    try:
        num = int(input("\nEnter goal number to mark as done: "))
        if 1 <= num <= len(study_goals):
            study_goals[num-1]["done"] = True
            print(f"🎉 Congratulations! Goal completed: '{study_goals[num-1]['goal']}'")
        else:
            print("Invalid goal number!")
    except ValueError:
        print("Please enter a valid number!")

def motivate():
    """Show a random motivational quote"""
    import random
    print("\n💫 MOTIVATION FOR YOU:")
    print(f'"{random.choice(motivational_quotes)}"')

def data_analysis():
    """Analyse study patterns"""
    if not subjects:
        print("No data to analyse!")
        return
    
    print("\n📊 STUDY PATTERN ANALYSIS")
    print("-" * 45)
    
    subjects_with_data = {k: v for k, v in subjects.items() if v}
    
    if not subjects_with_data:
        print("No marks recorded yet!")
        return
    
    # Count tests per subject
    print("\nTests recorded per subject:")
    for subject, marks in subjects_with_data.items():
        bar = "█" * len(marks)
        print(f"  {subject:15} {bar} ({len(marks)} tests)")
    
    # Performance trend
    print("\nPerformance Summary:")
    for subject, marks in subjects_with_data.items():
        avg = calculate_average(marks)
        if avg >= 75:
            trend = "📈 Strong"
        elif avg >= 55:
            trend = "➡️  Average"
        else:
            trend = "📉 Needs Improvement"
        print(f"  {subject:15} {avg:5.1f}%  {trend}")

def main():
    print("\n" + "="*55)
    print("    STUDENT STUDY HELPER & GRADE TRACKER")
    print("    Built by Arpit Pareek")
    print("    Shrimadhopur, Rajasthan, India")
    print("="*55)
    print("\nThis tool is built for students like me —")
    print("especially those in small towns with big dreams.")
    print("My goal: Use AI to help underserved students learn better.")
    
    # Add some default subjects for demonstration
    subjects["Mathematics"] = []
    subjects["Science"] = []
    subjects["English"] = []
    
    while True:
        print("\n--- MENU ---")
        print("1. Add Subject")
        print("2. Add Marks")
        print("3. View Report Card")
        print("4. Data Analysis")
        print("5. Set Study Goal")
        print("6. View Goals")
        print("7. Mark Goal Done")
        print("8. Get Motivated! 💫")
        print("0. Exit")
        
        choice = input("\nChoose: ").strip()
        
        if choice == '1':
            add_subject()
        elif choice == '2':
            add_marks()
        elif choice == '3':
            view_report()
        elif choice == '4':
            data_analysis()
        elif choice == '5':
            set_goal()
        elif choice == '6':
            view_goals()
        elif choice == '7':
            mark_goal_done()
        elif choice == '8':
            motivate()
        elif choice == '0':
            print("\nKeep studying! Every small step matters.")
            print("- Arpit Pareek | Future AI Researcher 🚀")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
