
questions = (("Q1. Which is the largest planet in our solar system ?"),
             ("Q2. Who is the father of 'Computer' ?"),
             ("Q3. What is the national flower of Nepal ?"),
             ("Q4. Which gas is essential for Living being ?"),
             ("Q5. Who discovered gravity ?"),
             ("Q6. Which is the capital city of Australia ?"),
             ("Q7. Which Country is known as the 'The land of rising sun' ?"),
             ("Q8. Which part of a computer is called its 'Brain' ?"),
             ("Q9. In which year World War 2 end ?"),
             ("Q10. What is the name of fastest land animal in the World ?"))

options = (("a. Earth \nb. Jupiter \nc. Saturn \nd. Neptune"),
           ("a. Charles Babbage \nb. Alan Turing \nc. John von Neumann \nd. Bill Gates"),
           ("a. Lotus \nb. Rhododendron \nc. Jasmine \nd. Sunflower"),
           ("a. Carbon dioxide \nb. Oxygen \nc. Nitrogen \nd. Hydrogen"),
           ("a. Albert Einstein \nb. Galileo Galilei \nc. Isaac Newton \nd. Nikola Tesla"),
           ("a. Sydney \nb. Melbourne \nc. Canberra \nd. Perth"),
           ("a. China \nb. Japan \nc. Thailand \nd. South Korea"),
           ("a. RAM \nb. Hard Disk \nc. CPU \nd. Monitor"),
           ("a. 1940 \nb. 1945 \nc. 1950 \nd. 1939"),
           ("a. Lion \nb. Horse \nc. Cheetah \nd. Tiger"))


answers = ("b","a","b","b","c","c","b","c","b","c")
guesses = []
score = 0
Correct = 0
Incorrect = 0

for i in range (10):
    question = questions[i]
    option = options[i] + "\n"
    print("--------------------------------------------------------------------\n")
    print(question)
    print(option)
    User_answer = input("Enter your answer (a-b-c-d): ")
    guesses.append(User_answer)
    if answers[i] == User_answer.lower():
        print("Correct Answer👏")
        Correct +=1
        score += 1
    
    else: 
        print(f"Incorrect!! \nThe correct answer is {answers[i]}")
        Incorrect +=1
    
    i += 1
    

total_score = score * 10
print("\n--------------------------------------------------------------------")
print("---------------------------- Result --------------------------------\n")

print("Answers: ", end="")
for answer in answers:
    print(answer, end=" | ")
    
print()

print("Guesses: ", end="")
for guess in guesses:
    print(guess, end=" | ")

print()

print(f"Correct   : {Correct}")
print(f"Incorrect : {Incorrect}")
print (f"Your total score is: {total_score}%")
print("--------------------------------------------------------------------\n")