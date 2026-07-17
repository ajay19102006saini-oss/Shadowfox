completed = 0

for i in range(10):
    completed += 10
    print("You completed", completed, "Jumping jacks")

    tired = input("Are you tired? (yes/no): ")

    if tired == "yes" or tired == "y":

        skip = input("Do you want to skip the rest of the jumping jacks? (yes/no): ")
        if skip == "yes" or skip == "y": 
            print("You completed", completed, "Jumping jacks")
            break

        else:
            remaining = 100 - completed
            print(remaining, "jumping jacks are remaining.")

    else:
        remaining = 100 - completed
        print(remaining, "jumping jacks are remaining.")


if completed == 100:
    print("Congratulations! You completed the workout.")


    