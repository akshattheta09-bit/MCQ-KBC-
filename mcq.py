print("Welcome to the MCQ Quiz!")
print()

print("Question 1: Which country has the highest life expectancy?")
print("A. Hong Kong")
print("B. Nepal")
print("C. Brazil")
print("D. Europe")
x = input("Please enter your choice (A, B, C, or D): ").upper()

if x == "A":
    print("Correct! You won 100 rupees.")
    print("Next question:")
    print()

    print("Question 2: What is the most common surname in the United States?")
    print("A. Smith")
    print("B. Herald")
    print("C. Sweeney")
    print("D. Potter")
    x = input("Please enter your choice (A, B, C, or D): ").upper()

    if x == "A":
        print("Correct! You won 10000 rupees.")
        print("Next question:")
        print()

        print("Question 3: Who was the Ancient Greek God of the Sun?")
        print("A. Apollo")
        print("B. Simon")
        print("C. Nebula")
        print("D. Droid")
        x = input("Please enter your choice (A, B, C, or D): ").upper()

        if x == "A":
            print("Correct! You won 1000000 rupees.")
            print("Next question:")
            print()

            print("Question 4: What is the capital of France?")
            print("A. Paris")
            print("B. London")
            print("C. Berlin")
            print("D. Rome")
            x = input("Please enter your choice (A, B, C, or D): ").upper()

            if x == "A":
                print("Correct! You won 10000000 rupees.")
                print("Next question:")
                print()

                print("Question 5: Which planet is known as the Red Planet?")
                print("A. Mars")
                print("B. Venus")
                print("C. Jupiter")
                print("D. Saturn")
                x = input("Please enter your choice (A, B, C, or D): ").upper()

                if x == "A":
                    print("Correct! You won 100000000 rupees.")
                    print("Next question:")
                    print()

                    print("Question 6: Who wrote Romeo and Juliet?")
                    print("A. Shakespeare")
                    print("B. Dickens")
                    print("C. Austen")
                    print("D. Hemingway")
                    x = input("Please enter your choice (A, B, C, or D): ").upper()

                    if x == "A":
                        print("Correct! You won 1000000000 rupees.")
                        print("Next question:")
                        print()

                        print("Question 7: What is 2 + 2?")
                        print("A. 4")
                        print("B. 3")
                        print("C. 5")
                        print("D. 6")
                        x = input("Please enter your choice (A, B, C, or D): ").upper()

                        if x == "A":
                            print("Correct! You won 10000000000 rupees.")
                            print("Congratulations! You completed the quiz.")
                        elif x in ["B", "C", "D"]:
                            print("Sorry, that's incorrect. Better luck next time!")
                        else:
                            print("Invalid option. Please enter A, B, C, or D.")

                    elif x in ["B", "C", "D"]:
                        print("Sorry, that's incorrect. Better luck next time!")
                    else:
                        print("Invalid option. Please enter A, B, C, or D.")

                elif x in ["B", "C", "D"]:
                    print("Sorry, that's incorrect. Better luck next time!")
                else:
                    print("Invalid option. Please enter A, B, C, or D.")

            elif x in ["B", "C", "D"]:
                print("Sorry, that's incorrect. Better luck next time!")
            else:
                print("Invalid option. Please enter A, B, C, or D.")

        elif x in ["B", "C", "D"]:
            print("Sorry, that's incorrect. Better luck next time!")
        else:
            print("Invalid option. Please enter A, B, C, or D.")

    elif x in ["B", "C", "D"]:
        print("Sorry, that's incorrect. Better luck next time!")
    else:
        print("Invalid option. Please enter A, B, C, or D.")

elif x in ["B", "C", "D"]:
    print("Sorry, that's incorrect. Better luck next time!")
else:
    print("Invalid option. Please enter A, B, C, or D.")

print()
print("Thank you for playing!")

