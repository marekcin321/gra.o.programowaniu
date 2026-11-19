todo = ["Zjeść Śniadanie","Pójść do szkoly","Wrócić ze szkoły"]
status = []
for tod in todo:
    pyt = input(f"Czy {tod} zostało wykonane: ")
    status.append(pyt)
for i in range(len(todo)):
    print(f"{todo[i]} - {status[i]}")