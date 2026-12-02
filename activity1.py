total_chore=4
original_count=total_chore
print('Task to finish today ',original_count)

completed_count=0
chore_num=1

while chore_num<=total_chore:
    if chore_num==1: next_chore="Sweep the house"
    elif chore_num==2: next_chore="Wash the dishes"
    elif chore_num==3: next_chore="Mop the floor"
    else: next_chore="Make the bed"
    answer=input(f"Have u finished {next_chore}? (yes/no) ")
    if answer=="yes":
        completed_count +=1
        chore_num +=1
        print("Great job task completed")
    else:
        print("Okay! Finish it and check again")
    print("Chores remaining ",total_chore-completed_count)
print("All tasks completed!")

print("Now lets check an infinite loop")
test_value=0
safety_counter=0
while test_value<=0:
    print("This condition never changes so this will never run forever.")
    safety_counter +=1
    if safety_counter==3:
        print("Breaking the loop to avoid infinite loop")
        break
print("==================Chore Checklist Summary==================")
print("Total chores to finish today ",original_count)
print("Total chores completed ",completed_count)
print("Total chores remaining ",total_chore-completed_count)