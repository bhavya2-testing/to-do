from dotenv import load_dotenv
import google.generativeai as genai
import os

FILENAME = os.path.join(os.path.dirname(__file__),"Tasks.txt")
load_dotenv("Keys.env")
api_key = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=api_key)
model = genai.GenerativeModel("gemini-2.5-flash")
tasks = []
#-------------------Functions------------------#
def show_tasks(): 
    if not tasks: 
        print("\nNo tasks available\n") 
    else: 
        for index, task in enumerate(tasks,start=1): 
            print(f"\n{index}. {task}")

def add_task(): 
    task = input("Enter task:\n") 
    if task == "": 
        print("Please provide a task") 
        return False 
    else: tasks.append(task)
    ai_response = get_ai_response(task) 
    print("AI Suggestion:", ai_response)
    print("This is the task added : ", task) 
    print() 
    print("Task added") 
    return True

def remove_task(): 
    show_tasks() 
    if not tasks: 
        return 
    try: 
        task_num = int(input("\nEnter task number to remove\n")) 
        if 1 <= task_num <= len(tasks): 
            removed = tasks.pop(task_num-1) 
            print(f"\n Removed - {removed}") 
        else: print("Invalid Task number") 
    except ValueError: 
        print("Enter a valid number") 

def save_tasks(): 
    file = open(FILENAME,"w") 
    for task in tasks: 
        file.write(task + "\n")

def load_tasks(): 
    tasks.clear() 
    file = open(FILENAME,"r") 
    for line in file: 
        tasks.append(line.strip()) 
    file.close()
def get_ai_response(task): 
    prompt = f"Give a short category for this task{task}" 
    response = model.generate_content(prompt) 
    return response.text

#---------------------MAIN LOOP----------------
load_tasks()
print("Tasks loaded -",tasks)
while True: 
    options = input('''
--- TO DO APP ---
1. View tasks
2. Add task
3. Remove task
4. Exit
\n''') 
    
    if options == '1': 
        show_tasks() 
    elif options == '2': 
        add_status = add_task() 
        save_tasks() 
        print("Satus returned ", add_status) 
    elif options =="3": 
        remove_task() 
        save_tasks() 
    elif options =="4":
        break 
    else: print("You enetered the wrong option")