import os

FILE_NAME = "tasks.txt"

def load_tasks():
    tasks = []
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            for line in file:
                line = line.strip()
                if "|" in line:
                    title, status = line.split("|", 1)
                    tasks.append({"title": title, "done": status == "Done"})
    return tasks

def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        for task in tasks:
            status = "Done" if task["done"] else "Pending"
            file.write(f"{task['title']}|{status}\n")

def show_tasks(tasks):
    if not tasks:
        print("\nAbhi koi task nahi hai.")
        return
    print("\n--- Aapki To-Do List ---")
    for i, task in enumerate(tasks, 1):
        status = "✓ Done" if task["done"] else "⏳ Pending"
        print(f"{i}. {task['title']} [{status}]")

def main():
    tasks = load_tasks()
    
    while True:
        print("\n=== To-Do List Menu ===")
        print("1. Task Add karein")
        print("2. Saare Tasks dekhein")
        print("3. Task Completed mark karein")
        print("4. Task Delete karein")
        print("5. Save & Exit")
        
        choice = input("Apni choice enter karein (1-5): ")
        
        if choice == "1":
            title = input("Naya task likhein: ").strip()
            if title:
                tasks.append({"title": title, "done": False})
                save_tasks(tasks)
                print("Task add aur save ho gaya!")
            else:
                print("Empty task add nahi ho sakta.")
                
        elif choice == "2":
            show_tasks(tasks)
            
        elif choice == "3":
            show_tasks(tasks)
            if tasks:
                try:
                    num = int(input("Kaunse task number ko completed mark karna hai? "))
                    if 1 <= num <= len(tasks):
                        tasks[num - 1]["done"] = True
                        save_tasks(tasks)
                        print("Task completed mark ho gaya!")
                    else:
                        print("Sahi task number enter karein.")
                except ValueError:
                    print("Kripya sirf number enter karein.")
                    
        elif choice == "4":
            show_tasks(tasks)
            if tasks:
                try:
                    num = int(input("Kaunsa task number delete karna hai? "))
                    if 1 <= num <= len(tasks):
                        removed = tasks.pop(num - 1)
                        save_tasks(tasks)
                        print(f"Deleted: {removed['title']}")
                    else:
                        print("Sahi task number enter karein.")
                except ValueError:
                    print("Kripya sirf number enter karein.")
                    
        elif choice == "5":
            save_tasks(tasks)
            print("Saare tasks save ho gaye. Bye!")
            break
            
        else:
            print("Invalid choice! 1 se 5 ke beech number daalein.")

if __name__ == "__main__":
    main()

