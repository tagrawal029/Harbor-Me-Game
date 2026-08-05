print("HARBOR ME CHARACTER PERSONALITY QUIZ")
print("by Tanush Agrawal")
print("created using python programming")
print("\nThis is a personality quiz/game that tells you which character you resemble and what percentage of each person you are most like by answering 15-20 questions!\nEnter your answer below the prompts for each question!(ex.a)\nDo not enter a space before your answer!\nHave fun and hope you enjoy!\n")

class Question:
     def __init__(self, prompt, answer):
          self.prompt = prompt
          self.answer = answer

question_prompts = [
     "Do you like doing art?\n(a) Yes\n(b) No\n",
     "If you could, would you want to always remember your friends forever?\n(a) Yes\n(b) No\n",
     "Have you ever heard people tell you that they like something about you that you dislike?\n(a) Yes\n(b) No\n",
     "How open are you to talking to others?\n(a) often shy\n(b) sometimes shy\n(c) open to talking\n(d) extremely open to talking\n",
     "What is you view on racial profiling?\n(a) It needs to change and I will be part of it!\n(b) I want to stop it but I don't know how\n(c) This is a bad thing, but I'm not affected by it so I don't need to do much\n(d)  I don't like it but there's nothing to worry about because it doesn't happen very often\n(e) Racial profiling is good and should continue!\n",
     "Do you sometimes try to avoid talking to people who are opposite gender as you?\n(a) Yes\n(b) No\n",
     "Do you like playing sports, doing athletics, or staying active?\n(a) Yes\n(b) No\n",
     "How easy is it for you to forgive someone, especially if its something big that they had done a long time ago?\n(a) Very difficult\n(b) Difficult\n(c) Not too difficult\n(d) Easy\n(e) I would've already forgiven them by now!\n",
     "Do you dream of becoming a rich person?\n(a) Yes\n(b) No\n",
     "How open would you be to tell a teacher or anyone else about bullying if you were bullied?\n(a) I would tell someone right away\n(b) I wouldn't tell someone unless the bullying continues\n(c) I probably wouldn't have the courage to tell someone\n",
     "Are you facing or have faced any internal conflicts or struggles that make you depressed when you think about them?\n(a) Yes\n(b) No\n",
     "Do you have any pets and/or do you want one?\n(a) Yes\n(b) No\n",
     "Have you ever tried speaking Spanish?\n(a) Yes\n(b) No\n",
     "How much do you like reading or listening to poems?\n(a) a lot\n(b) a bit/kind of\n(c) not much\n(d) not at all\n",
     "Are you a teacher?\n(a) Yes\n(b) No\n"
    
]
question_prompts_1 = [
    "Are they related to family?\n(a) Yes\n(b) No\n"
    
  ]   

question_prompts_2 = [
     "Are they related to bullying?\n(a) Yes\n(b) No\n"
  ]


question_prompts_3 = [
     "Which pet would you prefer most?\n(a) Dog\n(b) Cat\n(c) Fish\n(d) Small Mammals (ex. hamster)\n(e) Rabbits\n(f) Reptiles\n"
     ]

question_prompts_4 = [
     "Do you like speaking Spanish?\n(a) Yes\n(b) No\n"
     ]
question_prompts_5 = [
     "How much do you like writing poems?\n(a) a lot\n(b) a bit/kind of\n(c) not much\n(d) not at all\n"
     ]
question_prompts_6 = [
     "Do you enjoy helping students?\n(a) Yes\n(b) No\n"
     ]
question_prompts_7 = [
     "Have you already or are you open to teaching your students about friendship and social justice issues?\n(a) Yes\n(b) No\n"
     ]

question_prompts_8 = [
     "Are you Ms. Pollock?\n(a) Yes\n(b) No\n"
     ]

questions = [
     Question(question_prompts[0], "a"),
     Question(question_prompts[1], "a"),
     Question(question_prompts[2], "a"),
     Question(question_prompts[3], "a" or "b"),
     Question(question_prompts[4], "c" or "d" or "e"),
     Question(question_prompts[5], "a"),
     Question(question_prompts[6], "a"),
     Question(question_prompts[7], "a" or "b"),
     Question(question_prompts[8], "a"),
     Question(question_prompts[9], "b" or "c"),
     Question(question_prompts[10], "a"),
     Question(question_prompts[11], "a"),
     Question(question_prompts[12], "a"),
     Question(question_prompts[13], "a b"),
     Question(question_prompts[14], "a")
     
]

questions_1 = [
     Question(question_prompts_1[0], "a")
    ]
questions_2 = [
     Question(question_prompts_2[0], "a")
                               ]
questions_3 = [
     Question(question_prompts_3[0], "a")
                               ]
questions_4 = [
     Question(question_prompts_4[0], "a")
                               ]
questions_5 = [
     Question(question_prompts_5[0], "a b")
]
questions_6 = [
     Question(question_prompts_6[0], "a")
                               ]
questions_7 = [
     Question(question_prompts_7[0], "a")
]
questions_8 = [
     Question(question_prompts_8[0], "a")
              ]

def run_quiz(questions):
     Ms_Laverne = 0
     Esteban = 0
     Haley = 0
     Tiago = 0
     Amari = 0
     Ashton = 0
     Holly = 0
     for question in questions:
          answer = input(question.prompt)
        
          if question.prompt =="Are you facing or have faced any internal conflicts or struggles that make you depressed when you think about them?\n(a) Yes\n(b) No\n":

              if answer != question.answer:
                  Holly += 5
          
              if answer == question.answer:
                     answer_1 = input (questions_1[0].prompt)

                     if (answer_1 != questions_1[0].answer):
                          Haley += 5
                          Esteban += 5
                          answer_2 = input (questions_2[0].prompt)
                          if (answer_2 == questions_2[0].answer):
                              Ashton += 5

          if question.prompt =="Do you have any pets and/or do you want one?\n(a) Yes\n(b) No\n":

               if answer == question.answer:
                   Tiago += 5
                   answer_3 = input (questions_3[0].prompt)
                   if (answer_3 == questions_3[0].answer):
                         Tiago += 5

          if question.prompt =="Have you ever tried speaking Spanish?\n(a) Yes\n(b) No\n":

               if answer == question.answer:
                   Esteban += 5
                   Tiago += 5
                   answer_4 = input (questions_4[0].prompt)

                   if (answer_4 == questions_4[0].answer):
                         Esteban += 5
                         Tiago += 5

          if question.prompt =="How much do you like reading or listening to poems?\n(a) a lot\n(b) a bit/kind of\n(c) not much\n(d) not at all\n":
                   a = question.answer
                   x = a.split()
                   for ans in x:
                       if answer == ans:
                           Esteban += 5
                           answer_5 = input (questions_5[0].prompt)
                           if (questions_5[0].answer):
                                Esteban += 5
                    
          if question.prompt =="Are you a teacher?\n(a) Yes\n(b) No\n":

               if answer == question.answer:
                    Ms_Laverne += 5
                    answer_6 = input (questions_6[0].prompt)
                    if answer_6 == questions_6[0].answer:
                         Ms_Laverne += 10
                         answer_7 = input (questions_7[0].prompt)
                         if answer_7 == questions_6[0].answer:
                              Ms_Laverne += 5
                              answer_8 = input (questions_8[0].prompt)
                              if answer_8 == questions_8[0].answer:
                                  Ms_Laverne += 55
                                  

          if question.prompt =="Do you like doing art?\n(a) Yes\n(b) No\n":
                if answer == question.answer:
                    Amari += 5
          if question.prompt =="If you could, would you want to always remember your friends forever?\n(a) Yes\n(b) No\n":
                if answer == question.answer:
                    Haley += 5
          if question.prompt =="Have you ever heard people tell you that they like something about you that you dislike?\n(a) Yes\n(b) No\n":
                if answer == question.answer:
                    Holly += 5
          if question.prompt =="How open are you to talking to others?\n(a) often shy\n(b) sometimes shy\n(c) open to talking\n(d) extremely open to talking\n":
                if answer != question.answer:
                    Haley += 5
                    Tiago += 5
                if answer == question.answer:
                    Esteban += 5
                    Holly += 5
                    Ashton += 5
                    Amari += 5
          if question.prompt =="What is you view on racial profiling?\n(a) It needs to change and I will be part of it!\n(b) I want to stop it but I don't know how\n(c) This is a bad thing, but I'm not affected by it so I don't need to do much\n(d)  I don't like it but there's nothing to worry about because it doesn't happen very often\n(e) Racial profiling is good and should continue!\n":
                if answer == question.answer:
                    Ashton += 5
                if answer != question.answer:
                    Amari += 5
          if question.prompt =="Do you sometimes try to avoid talking to people who are opposite gender as you?\n(a) Yes\n(b) No\n":
                if answer == question.answer:
                    Amari += 5
                    Holly += 5
          if question.prompt =="Do you like playing sports, doing athletics, or staying active?\n(a) Yes\n(b) No\n":
                if answer == question.answer:
                    Holly += 5
          if question.prompt =="How easy is it for you to forgive someone, especially if its something big that they had done a long time ago?\n(a) Very difficult\n(b) Difficult\n(c) Not too difficult\n(d) Easy\n(e) I would have already forgiven them by now!\n":
                if answer == question.answer:
                    Haley += 5
          if question.prompt =="Do you dream of becoming a rich person?\n(a) Yes\n(b) No\n":
                if answer == question.answer:
                    Amari += 5
                    Haley += 5
                if answer != question.answer:
                    Holly += 5
                    Tiago += 5
                    Ashton += 5
                    Esteban += 5
                    
          if question.prompt =="How open would you be to tell a teacher or anyone else about bullying if you were bullied?\n(a) I would tell someone right away\n(b) I would not tell someone unless the bullying continues\n(c) I probably wouldn not have the courage to tell someone\n":
                if answer == question.answer:
                    Ashton += 5
     var = {Ms_Laverne:"Ms_Laverne", Holly:"Holly", Ashton:"Ashton", Amari:"Amari", Tiago:"Tiago", Haley:"Haley", Esteban:"Esteban"}
     max_1 = var.get(max(var))
     print("\nCongratulations! You have completed the quiz!")
     print("Here are your results:\n")
     print("Ashton:", Ashton,"%")
     print("Ms. Laverne:", Ms_Laverne,"%")
     print("Holly:", Holly,"%")
     print("Tiago:", Tiago,"%")
     print("Haley:", Haley,"%")
     print("Amari:", Amari,"%")
     print("Esteban:", Esteban,"%")

     print("\nNote: The percentage may not add up and that's completely fine as some questions have multiple characters associated with them.")
     print("\nHope you had a good time playing this!")
run_quiz(questions)


