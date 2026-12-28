# defining all the characters:

#both:
define doc =Character("Docter")
define A =Character("Angel")

#option A:
define m = Character("Melissa")
define b = Character("Marshall")
define o = Character("Mom")
define d = Character("Dad")
define s = Character("Sirea")
define t = Character("Teacher")
define j = Character("Jack")


#option B:
define M = Character("Me")
define B = Character("Murad")
define O = Character("Mâdar")
define D = Character("Pedar")
define K = Character("Khwahar")
define T = Character("Ostad")
define a = Character("Ahmad")

# for indiviual sprites of option A
#for melissa
image melissa_baby="images/melissa_baby.png"
image melissa_normal="images/melissa_normal.png"
image melissa_excited="images/melissa_excited.png"
image melissa_shocked="images/melissa_shocked.png"
image melissa_sad="images/melissa_sad.png"
image melissa_grad="images/melissa_grad.png"
image melissa_shy="images/melissa_shy.png"

# jack:
image jack="images/jack.png"


# for mom:
image mom="images/mom.png"


# for dad:
image dad="images/dad.png"
image dad_cry="images/dad_cry.png"

# marshall:
image marshall="images/marshall.png"
image marshall_laugh="images/marshall_laugh.png"
image marshall_baby="images/marshall_baby.png"

#Teacher:
image teacher="images/teacher.png"
image teacher_angry="images/teacher_angry.png"

# friend:
image sirea="images/sirea.png"
image sirea_grad="images/sirea_grad.png"
image sirea_happy="images/sirea_happy.png"
image sirea_angry ="images/sirea_angry.png"

# doctor:
image doctor ="images/doctor.png"

# angel:
image angel ="images/angel.png"

#for indiviual sprites of opt B:
#me
image me_burkha="images/me_burkha.png"
image me_normal="images/me_normal.png"
image me_sad="images/me_sad.png"
image me_shocked="images/me_shocked.png"
image me_bride="images/me_bride.png"

#murad:
image murad_normal="images/murad.png"

# Ahmad
image ahmad="images/ahmad.png"
image ahmad_sad="images/ahmad.png"

#Mâdar:
image madar="images/madar.png"
image madar_burkha="images/madar_burkha.png"

#Pedar:
image pedar="images/pedar.png"
image pedar_sad="images/pedar_sad.png"

#Khwahar
image khwahar="images/khwahar.png"

#Ostad:
image ostad="images/ostad.png"
image ostad_angry="images/ostad_angry.png"


# backgrounds:
image hospital ="images/hospital.png"
image home1 ="images/home1.png"
image home2 ="images/home2.png"
image heaven ="images/heaven.png"
image cafeteria ="images/cafeteria.png"








#scene 1:
label start:
    play music "audio/birth.mp3" fadein 1.0

    scene hospital with fade
    "It's 2021"
    "Push harder! harder!"
    show doctor at center:
    doc "One push moree!!"
    hide doctor
    stop music fadeout 2.0

    play music "audio/heaven.mp3" fadein 1.0
    scene heaven with fade
    show angel at center:
    A "It's time gurls!!!"
    A "Pick one option :D"
    hide angel
    stop music fadeout 2.0  

    scene hospital with fade
    # game starts
    menu:
        "Option A":
            jump a:
        "Option B":
            jump b:
    stop music fadeout 2.0  

    play music "audio/normal.mp3" fadein 1.0
    label a:        
            show doctor at center:
            doc "It's a girl!!"
            hide doctor

            show mom at center:
            o "Oh! my beautiful girl :D"
            o "She got eyes and hair"
            show dad_cry at left:
            d "She is just as pretty as you"
            hide dad_cry
            show melissa_baby at center:
            m "aghhh..!!!"
            hide melissa_baby

            #scene 2:
            scene home1 with fade
            "It's been 6 days!"
            show dad at center
            d "What should we name her?"
            show mom at right
            o "Melissa"
            d "Melissa and Marshall"
            show marshall_baby at with moveinleft
            b " Meligaa"
            hide mom
            hide dad
            hide marshall_baby

            #scene 3:
            "After 12 years"
            scene home2 with fade
            show marshall at center
            b "Come fast or i'll go without you"
            show melissa_normal with moveinright
            m "I didn't ask you to wait for me!!"
            show mom with moveinright
            o"Don't forget your lunch kids!!"
            hide melissa_normal
            hide marshall
            hide mom

            #scene 4:
            scene hallway with fade
            show sirea  with moveinleft
            s "So! how was your weekend?"
            show melissa_normal at center 
            m "Oh nthg! Marshall fried my brain all weekend"
            s "Oh quick jack's here"
            hide melissa_normal
            show melissa_shy at center
            m "does my hair look fine? or my dress?"
            show jack with moveinright
            j "Hello gurls!"
            j "Hello Melissa :D"
            hide sirea
            show sirea_happy at left
                menu:
                    "Say a hi back!":
                        m "hi jack! wassup"
                        j "everything is fine! Have you submited your projects?"
                        hide jack
                        show jack_shy at right 
                        j "I have completed everything, you can dm me for help...melissa ann"
                        hide jack_shy
                    "Go to class":
                        j "bye melissa ann"    
                        hide jack

            hide melissa_shy
            show melissa_excited                    
            o"he knows my name!!"
            s "And!! your middle name too!!! aghhhhhhh"
            s "My sixth sense says that he likes you back, also considering the fact that you talked with you in a public space"
            o"Mom is gonna be sooo excited when she hears this!"

            hide sirea_happy
            hide melissa_excited

            #scene 5:
            scene classroom1 with fade 
            show teacher with moveinright 
            t "Soo class!"
            t"Tomorrow is the last date to submit your project work"
            "If you donot submit it tomorrow you won't graduate primary school...and will be stuck there"
            show melissa_shocked at left 
            m"Tomorrow, I thought it was next monday!"
            t "Well, melissa you would have know if you paid more attention!"
            menu:
                "Make a excuse":
                    hide melissa_shocked
                    show melissa_sad at left 
                    m "I was sick and I did't know the answers...."
                    m "Can I please have a extra day?"
                "Apologize":
                    hide melissa_shocked
                    show melissa_sad at left 
                    m "Yes, i should have....."
                    m "Sorry teacher"
            hide teacher
            hide melissa_sad
            show teacher_angry at right         
            t "Class!! I'm gonna give you guys a last chance......till this friday"
            t "If not noone is graduating sixth grade"
            hide teacher_angry

            scene classroom2
            show sirea at center 
            s "That was close...I thought you're gonna get punished..."
            show melissa_normal
            m "aghhh!! thought the same but hey, atleast we get FOUR extra days!!"

            hide sirea
            hide melissa_normal

            scene classroom1
            show teacher at center
            t "Since, noone expect sirea and jack submitted their project..why don't you guys share your future goals with your friends!"
            "Yesss, teacher I was wanna be a doctor....Me engineer!"
            t "why don't you go one by one?"
            menu:
                "Go first":
                    show melissa_excited with moveinright
                    $ dream = renpy.input("What do you want to be when you grow up?")
                    $ dream = dream.strip()
                    if dream == "":
                    $ dream = "something special"
                    m "When I grow up, I wanna be a [dream]!"
                    t "Yess..Melissa..If you study hard you can become anything you dream of!💖"
                    m "Thankyou teacher!"
                    t "What would you like to do for other people?"

                    $ help = renpy.input("How would you like to help other people?")
                    $ help = help.strip()
 
                    if help == "":
                    $ help = "make the world a better place"

                    m "I would like to [help]!"
                    t "That's a wonderful goal, Melissa! 💖"

                    hide melissa_excited

                "Stay quiet":
                    show sirea_happy with moveinright 
                    s "I wanna be a engineer and a dancer...!!!"
                    t "Ofc, sirea.... If you study hard, you can become anything!!"
                    s "Thankyou teacher!"
                    hide sirea_happy

            play music "audio/bell.mp3" fadein 1.0
            stop music fadeout 2.0
            t "Okay class! Boys and girls.....friday is the last day if you all wanna graduate!!"
            "Yes...teacher!!"


            # scene 5: the cafeteria
            show cafeteria with fade
            show sirea with moveinright 
            s "Gross food!"
            show melissa_sad with moveinleft 
            m "That's why I say bring your food from home"
            m "I got yummmy sandwhich"
            scene cafeteria1
                pause 0.2
            scene cafeteria2
                pause 0.2   
            scene cafeteria1
                pause 0.2    
            scene cafeteria
            m "Why do we even have to come to school! "
            m "Wish i could eat and sleep on the couch all day"
            s "Do you know that while we're dreaming about our independent future"
            s "Woman in Afghanistan can't study after the sixth grade soo while we graduate here...."
            s "Life ends for them there"
            hide melissa_sad 
            show melissa_shocked at left 
            m "So no school for them!!!"
            s "Yess! sadly, they can't have a future"
            m "That's awsesome"
            hide sirea
            show sirea_angry at right
            s "What are you saying melissa??"
            s "Is not having a future awsesome for you??!!"
            








            













