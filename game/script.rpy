# defining characters

# both:
define doc = Character("Nurse Eli")
define A = Character("Angel")

# option a:
define m = Character("Melissa")
define b = Character("Marshall")
define o = Character("Mom")
define d = Character("Dad")
define s = Character("Sirea")
define t = Character("Teacher")
define j = Character("Jack")

# option b:
define M = Character("Me")
define S =Character("Dost")
define B = Character("Murad")
define O = Character("Mâdar")
define D = Character("Pedar")
define K = Character("Khwahar")
define T = Character("Ostad")
define a = Character("Ahmad")

# melissa:
image melissa_baby = "images/melissa_baby.png"
image melissa_normal = "images/melissa_normal.png"
image melissa_excited = "images/melissa_excited.png"
image melissa_shocked = "images/melissa_shocked.png"
image melissa_sad = "images/melissa_sad.png"
image melissa_grad = "images/melissa_grad.png"
image melissa_shy = "images/melissa_shy.png"
image melissa_angry = "images/melissa_angry.png"

# jack:
image jack = "images/jack.png"
image jack_shy = "images/jack_shy.png"

# mom:
image mom = "images/mom.png"
image mom_sad = "images/mom_sad.png"
image mom_happy = "images/mom_happy.png"

# dad:
image dad = "images/dad.png"
image dad_cry = "images/dad_cry.png"
image dad_shocked = "images/dad_shocked.png"

# marshall:
image marshall = "images/marshall.png"
image marshall_laugh = "images/marshall_laugh.png"
image marshall_baby = "images/marshall_baby.png"

# teacher:
image teacher = "images/teacher.png"
image teacher_angry = "images/teacher_angry.png"

# sirea:
image sirea = "images/sirea.png"
image sirea_grad = "images/sirea_grad.png"
image sirea_happy = "images/sirea_happy.png"
image sirea_sad = "images/sirea_sad.png"

# doctor:
image doctor = "images/doctor.png"

# angel:
image angel = "images/angel.png"

# me:
image me_burkha = "images/me_burkha.png"
image me_normal = "images/me_normal.png"
image me_sad = "images/me_sad.png"
image me_shocked = "images/me_shocked.png"
image me_bride = "images/me_bride.png"
image me_angry ="images/me_angry.png"
image me_happy ="images/me_happy.png"

# murad:
image murad_normal = "images/murad.png"
image murad_laugh ="images/murad_laugh.png"

# ahmad:
image ahmad = "images/ahmad.png"
image ahmad_shy = "images/ahmad_shy.png"

# mâdar:
image madar = "images/madar.png"
image madar_burkha = "images/madar_burkha.png"
image madar_happy = "images/madar_happy.png"
image madar_sad="images/madar_sad.png"
image madar_shocked="images/madar_shocked.png"

#dost
image dost ="images/dost.png"
image dost_happy="images/dost_happy.png"
image dost_shocked="images/dost_shocked.png"

# pedar:
image pedar = "images/pedar.png"
image pedar_sad = "images/pedar_sad.png"

# khwahar:
image khwahar_burkha = "images/khwahar_burkha.png"
image khwahar_sad="images/khwahar_sad.png"
image khwahar_cry ="images/khwahar_cry.png"

# ostad:
image ostad = "images/ostad.png"
image ostad_angry = "images/ostad_angry.png"
image ostad_awkard="images/ostad_awkard.png"

# backgrounds:
image hospital = "images/hospital.png"
image home1 = "images/home1.png"
image home2 = "images/home2.png"
image heaven = "images/heaven.png"
image cafeteria = "images/cafeteria.png"
image cafeteria1 = "images/cafeteria1.png"
image cafeteria2 = "images/cafeteria2.png"
image class1 = "images/class1.png"
image class2 = "images/class2.png"
image infirmary = "images/infirmary.png"
image bedroom = "images/bedroom.png"
image hallway = "images/hallway.png"
image grad = "images/grad.png"
image grad2 = "images/grad2.png"


# starting
label start:
    play music "audio/birth.mp3" fadein 1.0
    scene hospital with fade

    "2021."
    "Come on, one more push!"

    show doctor at center
    doc "That's it! You're doing great!"
    hide doctor

    stop music fadeout 2.0
    play sound "audio/heaven.mp3"

    scene heaven with fade
    show angel at center

    A "Well, well... It's time!"

    hide angel
    stop sound

    menu:
        "Option A":
            jump a

        "Option B":
            jump option_b


# option a
label a:
    play music "audio/normal.mp3" fadein 1.0
    scene hospital with fade

    show doctor at center
    doc "It's a girl!"
    hide doctor

    show mom at center
    o "Oh my goodness... Look at her!"
    o "She has your eyes."

    show dad_cry at left
    d "And your smile."
    d "She's beautiful."
    hide dad_cry

    show melissa_baby at center
    m "Aghhh...!"
    hide melissa_baby


    # scene 2: few days later
    "Six days later..."

    show dad at center
    d "Have you thought of a name yet?"

    show mom at right
    o "Melissa."

    d "Melissa..."
    d "And Marshall. Melissa and Marshall."

    hide dad
    show marshall_baby at left with moveinleft
    b "Meligaa!"
    show melissa_baby at center
    o "I think he likes the name."

    hide mom
    hide dad
    hide marshall_baby


    # scene 3: leaving for school
    scene home2 with fade

    show marshall at center
    b "Hurry up! I'm leaving without you."

    show melissa_angry at right with moveinright
    m "Then leave! Nobody asked you to wait."

    show mom at left with moveinright
    o "Marshall! Melissa! Your lunches!"

    b "Got it, Mom!"
    m "I already have mine!"
    b "Then why are you still standing there?"
    m "MARSHALL!"

    hide melissa_angry
    hide marshall
    hide mom


    # scene 4: encounter with her crush
    scene hallway with fade

    show sirea at left with moveinleft
    s "So, how was your weekend?"

    show melissa_normal at center
    m "Honestly? Marshall."

    s "What about him?"
    m "He spent the entire weekend annoying me."
    m "I swear, one day I'm going to..."

    s "Wait. Is that Jack?"

    hide melissa_normal
    show melissa_shy at center

    m "What? Where?"
    s "Right there. Don't turn around!"

    m "I'm not turning around!"
    m "Does my hair look okay?"

    show jack at right with moveinright
    j "Hey, Sirea!"
    j "Hey, Melissa."

    hide sirea
    show sirea_happy at left

    menu:
        "Say hi back":
            m "Hey! How's it going?"
            j "Pretty good. Did you finish the project?"
            m "Not yet..."
            j "Oh. Well, I finished mine."
            j "You can ask me if you need help, Melissa Ann."

            hide jack
            show jack_shy at right

            j "Anyway, see you around."
            hide jack_shy with moveoutright

        "Go to class":
            j "See you later, Melissa Ann."
            hide jack

    hide melissa_shy
    show melissa_excited at center

    m "He remembers my name!"

    s "Melissa..."
    m "What?"

    s "Your MIDDLE name."

    m "Oh my god, stop."
    s "I'm just saying. That's suspicious."
    m "You're making things up."
    s "Am I?"

    hide melissa_excited
    show melissa_shy at center

    m "Please shut up."

    hide sirea_happy
    hide melissa_shy


    # scene 5: homework
    scene class1 with fade

    show teacher at right with moveinright
    t "Good morning, everyone!"
    t "Just a reminder: tomorrow is the final day to submit your projects."

    show melissa_shocked at left
    m "Tomorrow?!"
    m "I thought we had until next Monday!"

    t "Melissa, I've reminded the class several times."
    m "I know, I know..."

    menu:
        "Make an excuse":
            hide melissa_shocked
            show melissa_sad at left

            m "I've been having some trouble finishing it."
            m "Could I please have a little more time?"

        "Apologize":
            hide melissa_shocked
            show melissa_sad at left

            m "I completely forgot."
            m "I'm sorry, teacher. I'll try to finish it."

    hide teacher
    hide melissa_sad

    show teacher_angry at right
    t "Alright. I'll give everyone until Friday."
    t "But this is the final extension. Please don't waste it."

    hide teacher_angry

    scene class2 with fade

    show sirea at center
    s "You looked like you were about to faint."

    show melissa_normal at right
    m "I basically did."

    s "Four more days, though."
    m "Four beautiful, precious days."
    s "And you're probably going to spend all four panicking."
    m "LOL, for sure."

    hide sirea
    hide melissa_normal


    # scene 6: future goals
    scene class1 with fade

    show teacher at center
    t "Alright, everyone. Before we finish, I want to hear something from you."
    t "What do you want to be when you grow up?"

    "A doctor!"
    "An engineer!"
    "A football player!"

    t "Okay, okay! One at a time."
    t "Let's start with someone who has an answer ready."

    menu:
        "Go first":
            show melissa_excited at left with moveinright

            m "Me! Me!"
            t "Alright, Melissa. What's your dream?"

            $ dream = renpy.input("What do you want to be when you grow up?")
            $ dream = dream.strip()

            if dream == "":
                $ dream = "something special"

            m "I want to be a [dream]!"

            t "Yes, that sounds nice."
            t "And what would you like to do with it?"

            $ help = renpy.input("How would you like to help other people?")
            $ help = help.strip()

            if help == "":
                $ help = "make the world a better place"

            m "I want to [help]!"
            t "I hope you get the chance to do exactly that."
            m "Thank you, teacher!"

            hide melissa_excited

        "Stay quiet":
            show sirea_happy at left with moveinright

            s "I want to be an engineer."
            s "And maybe a dancer too."

            t "Both? That's quite a combination!"
            s "Why not?"
            t "Fair enough. You can do anything if you keep working on it."
            s "I will!"

            hide sirea_happy

    play sound "audio/bell.mp3"
    $ renpy.pause(2.0)
    stop sound

    t "Alright, that's enough for today. Remember, Friday is the final deadline!"
    "Yes, teacher!"


    # scene 7: cafeteria
    scene cafeteria with fade

    show sirea at right with moveinright
    s "Ew. What even is this?"

    show melissa_normal at left with moveinleft
    m "Lunch."
    s "Very funny."
    m "Should've brought food from home."
    m "Look! I brought a sandwich."

    scene cafeteria1
    pause 0.1
    scene cafeteria2
    pause 0.1
    scene cafeteria1
    pause 0.1
    scene cafeteria

    show sirea at right
    show melissa_normal at left

    m "I wish school was just eating and sleeping."
    s "You'd get bored in two days."
    m "No, I wouldn't."
    s "You absolutely would."

    m "Anyway, what's today's fun fact?"

    hide sirea
    show sirea_sad at right

    s "Actually... it's not really a fun fact."

    m "What happened?"

    s "My sister was telling me about girls in Afghanistan."

    m "Afghanistan?"

    s "Yeah. Apparently, a lot of girls aren't allowed to continue school."

    m "Wait. What do you mean, aren't allowed?"

    s "They can go to primary school, but after that, things get really difficult."

    m "Why would anyone stop them?"

    s "The Taliban took control again in 2021. They started restricting girls' education."

    hide melissa_normal
    show melissa_shocked at left

    m "2021?"
    m "That's... our birth year."

    s "I know."

    m "So girls our age are growing up with this?"
    s "Some of them, yeah."

    m "But surely things have changed by now?"
    s "I don't think so."

    m "That's horrible..."

    s "I know. I didn't really know what to say when my sister told me."

    hide sirea_sad
    show sirea at right

    play sound "audio/bell.mp3"
    $ renpy.pause(2.0)
    stop sound

    s "Oh, we should go."

    hide sirea with moveoutright
    m "Wait, Sirea..."

    hide melissa_shocked


    # scene 8: chat with the nurse
    scene infirmary with fade

    show doctor at left
    show melissa_sad at right with moveinright

    doc "Hey, Melissa."
    m "Hi, Nurse Eli."

    doc "You seem a little quiet today."
    m "Do I?"
    doc "A little. Everything okay?"

    menu:
        "Ask her about your dreams":
            m "Can I ask you something?"
            doc "Of course."

            m "Do you think I could become a nurse one day?"
            doc "Why wouldn't you be able to?"

            m "I don't know..."
            doc "Well, if it's something you want, you can work towards it."

            m "Even if it seems difficult?"
            doc "Especially then."

            m "..."
            doc "What's on your mind, Melissa?"

            m "Nothing. Just thinking."

            doc "Alright. Take a little break, okay?"

            hide doctor
            hide melissa_sad

        "Stay silent":
            m "It's nothing."
            doc "You sure?"
            m "Yeah. Just tired, I guess."

            doc "Alright. Take a moment to rest."

            hide doctor
            hide melissa_sad


    # scene 9: back home
    scene home1 with fade

    show dad at left
    d "There's my princess."

    show marshall at center
    b "Dad, I'm not your princess."
    d "You're my princess too."

    show melissa_sad at right with moveinright

    d "Hey, Melissa."
    d "Long day?"

    hide marshall
    show marshall_laugh at center

    m "You look like you got stung by a bee."

    hide melissa_sad
    show melissa_angry at right

    m "Marshall!"
    b "What? You do!"

    d "Alright, you two."
    d "Melissa, you've been awfully quiet."

    b "She's always quiet when she's planning to annoy me."
    m "I can hear you!"

    d "Seriously, though. Is something bothering you?"

    hide marshall_laugh

    menu:
        "Tell him about the girls":
            hide melissa_angry
            show melissa_sad at right

            m "Daddy?"
            d "Hmm?"

            m "Can I ask you something?"
            d "Of course."

            m "Is it true that some girls aren't allowed to go to school?"
            d "What? Of course girls can go to school."

            m "Not everywhere."
            d "What do you mean?"

            m "I heard about girls in Afghanistan."
            m "They can go to school when they're little, but then they're not allowed to continue."

            hide dad
            show dad_shocked at left

            d "That's... really terrible."

            m "But why?"
            d "I don't know, sweetheart."

            m "They want to study too, don't they?"
            d "I'm sure they do."

            m "Then why does nobody let them?"
            d "..."

            m "Never mind."
            m "I'm going to my room."

            hide melissa_sad

        "Go to your room":
            m "I'm just tired, Dad."
            d "Alright. Get some rest."
            m "Goodnight."

            hide melissa_angry


    # scene 10: chat with mom
    scene bedroom with fade

    show melissa_normal at center
    m "..."

    show mom at right with moveinright

    o "Hi, baby..."
    o "Have you tried on your dress yet?"

    m "No, Mom..."

    hide melissa_normal
    show melissa_sad at center

    m "Mom?"
    o "Yes, sweetheart?"

    m "If I had been born in Afghanistan..."
    m "Would my life have been different today?"

    hide mom
    show mom_sad at right

    o "Sadly, yes. It could have been."
    o "..."
    m "..."
    m "Mom, can't we help them?"
    m "Can't we go there and tell them to let girls study?"
    o "I wish it were that simple, sweetheart."

    menu:
        "Talk about helping them!":
            m "How to make things better mom?"
            o "There are people trying to make things better."
            m "Mom!"
            m "Can't I help them?"
            o "Sweetie"
            m "Study hard for those girls who can't"
            m "Show the world, what you're capable of"

        "I wish I could meet them.":
            m "I wish I could talk to those girls."
            m "I wonder what they want to become."
            o "I'm sure they have so many dreams, Melissa."
            m "They deserve everything I get."

    hide mom_sad
    show mom at right

    o "You know, learning and speaking up about these things matters too."
    o "You don't have to solve everything by yourself."
    m "....."
    o "Now, go try on your dress and show me!"

    menu:
        "Okay! I'll be right back.":
            m "Okay! Mom!"

            hide melissa_sad
            show melissa_grad at left
            m "Mooom!"
            hide mom
            show mom_happy at right
            o "Oh, my little girl!"
            o "You look precious."

        "Go to sleep":
            m "No, Mom. I wanna sleep."
            hide melissa_sad
            o "Okay, baby. I'll let you rest."
            m "..."
            m "Yes, Mom."

            hide mom
            hide melissa_sad


    # scene 11: graduation day
    scene home1 with fade

    show mom_happy at center
    o "Sweetieeeee!"
    o "Wake up or you'll be late!"

    show dad at left
    d "Darling?"
    d "Where is my tie?"
    o "It's under that table!"

    hide dad with moveoutleft
    show melissa_grad at left with moveinleft

    m "MOM!"
    o "Oh, my little girl!"
    o "You look so precious!"

    show marshall_laugh at right

    b "Stop the cap, Mom."
    b "You look ugly."
    m "MARSHALL!"

    menu:
        "Insult him back":
            m "At least I'm graduating. What's your excuse?"
            b "Wow. Someone woke up confident."
            m "Someone has to."

        "Ignore him":
            m "I'm not wasting my graduation morning on you."
            b "Whatever, monkeyface."

    hide melissa_grad
    hide mom_happy
    hide marshall_laugh


    # scene 12: start of the day
    scene hallway with fade

    show teacher at left
    t "Welcome, Melissa!"

    show melissa_grad at center with moveinright
    m "Thank you, Teacher!"
    t "Hello, Mrs. Cooper."
    show mom_happy at right with moveinright
    o "Hello, Mr. John!"
    t "You should join the other parents."
    o "Of course!"
    hide teacher

    menu:
        "Stay with Mom for a little longer":
            m "Mom, can I stay with you for a minute?"
            o "Of course, baby."
            o "It's your special day."

            m "I'm a little nervous."
            o "You've worked so hard to get here."

            hide mom_happy

        "Go find Sirea":
            m "I'll go find Sirea!"
            o "Go on, sweetheart. Enjoy your day."
            m "I will!"

            show sirea_grad at left with moveinleft

            hide mom_happy

            s "MELISSA!"
            m "SIREA!"

            s "Look at us! We look so smart and grown-up!"
            m "I know! It feels unreal."

    hide sirea_grad
    hide melissa_grad


    # scene 13: final act
    scene grad with fade

    show teacher at left with moveinleft
    t "Melissa Ann Cooper!"

    show melissa_grad at center with moveinright
    m "..."

    t "Congratulations, Melissa!"
    t "You've officially graduated!"
    t "Would you like to thank anyone?"

    m "Oh, yes!"

    menu:
        "Thank your parents":
            m "First, my mom and dad."
            m "Thank you for always believing in me, even when I didn't believe in myself."
            m "And for putting up with me and Marshall every single day."
            m "I love you both."

        "Thank your friends":
            m "I'd like to thank my friends, especially Sirea."
            m "Thank you for making school a little less stressful and a lot more fun."
            m "I don't think I would've made it through without you."

        "Thank your teachers":
            m "I'd like to thank my teachers."
            m "Thank you for being patient with me and never giving up on me."
            m "You helped me believe I could actually do this."

    t "Anything else?"
    t "Maybe something you would like to do in the future?"

    m "I don't know what the future holds..."
    m "But I'll keep studying, not just for myself, but for every girl who deserves the chance to stand where I am today."

    stop music fadeout 2.0

    play sound "audio/clap.mp3"

    hide melissa_grad
    hide teacher

    scene grad2

    show mom_happy at left
    show marshall_laugh at center
    show dad_cry at right
    show sirea_grad at truecenter

    s "GO, MELISSA!!"

    stop sound

    hide mom_happy
    hide dad_cry
    hide marshall_laugh
    hide sirea_grad

    "..."

    "MELISSA GRADUATES PRIMARY SCHOOL"
    "BUT CAN ALL GIRLS AROUND THE WORLD DO THE SAME?"

    menu:
        "Live her fate":
            jump option_b


# option b
label option_b:
    scene hospital with fade 
    show doctor with moveinleft
    doc "Mobārak bāshe!"
    doc "A Shahzadi has taken birth!"
    hide doctor 
    show madar at right
    O "My beautiful girl"
    show pedar_sad with moveinleft 
    D "My daughter"
    O "She has your eyes and hair"
    D "She is so beautiful"
    hide pedar_sad 
    hide madar 
    show melissa_baby at center 
    M "AGHH!!!"
    hide melissa_baby 

#scene 2: The news
    scene home1 with fade 
    show madar_happy at left 
    O "My shazadi is 6 days old"
    O "My princess"
    show khwahar_sad with moveinright 
    hide madar_happy
    show madar at left 
    O "What happened jan?"
    K "Mâdar"
    hide khwahar_sad
    show khwahar_cry at right 
    K "Mâdar..."
    K "....."
    hide madar
    show madar_sad at left 
    O "Azizam"
    O "Anything you wanna say?"
    O "Did anyone hurt you or say something to you?"
    hide khwahar_cry
    show khwahar_cry2 at right 
    K "They said I can't..."
    O "Can't what Azizam?"
    K "......i can't continue grade 7"
    hide khwahar_cry2
    show khwahar_cry at right 
    K "They said girls can't study anymore"
    hide madar_sad
    show madar_shocked at left 
    O "What?"
    O "Azizam, you forgot to do some homework?"
    K "Mâdar"
    K "I can't go"
    hide khwahar_cry
    show khwahar_cry2 at right 
    K "Can't go "
    O "Jan, please don't cry"
    O "Where is Murad?"
    O "Why did you come home so fast?why are you crying?your brother is alone?"
    hide khwahar_cry2
    show khwahar_sad at right 
    K "He's at school"
    hide madar_shocked
    show madar_sad at left 
    O "Why are you here then ?"
    K "My teacher said.."
    K "Girls can't study after grade 6 from now"
    hide madar_sad 
    show madar_shocked at left 
    O "What? "
    O "Azizam"
    O "Who said that?"
    O "Girls can do anything"
    hide madar_shocked 
    show madar at left 
    O "Mâdar is also a professor"
    O "Don't cry jan"
    O "I'll call your teacher"
    K "No ma"
    play sound "audio/ring.mp3"
    $ renpy.pause(2.0)
    stop sound
    hide khwahar_sad
    O "Alexa on the speakers, please"
    "Salām madam!"
    O "Hello tasam"
    "Congratulations on your newborn madam"
    O "Thankyou tasam!"
    "Well, you have probably seen the news"
    O "Umm.."
    O "what?"
    "I know you are in a matrinity leave"
    "...."
    "I hope you could mail your resination letter soon"
    hide madar
    show madar_shocked at left 
    O "Hello??"
    O "Hello?? tasam?"
    O "Alexa call the number again"
    "Calling tasam"
    play sound "audio/ring.mp3"
    $ renpy.pause(2.0)
    stop sound    
    "..."
    "Nobody picked up the call"
    hide madar_shocked
    scene black with fade

#scene 3 :Me's school day
    "...."
    scene home2 with fade
    show murad_normal at left 
    B "Come fast loser!"
    B "I'm gonna leave you and go"
    show me_normal with moveinright 
    M "Goooo, I don't care "
    B "okay crybaby!"
    menu:
        "Roast him back":
            M "Better than to be ugly like you"
        "Don't ruin your morning" :
            M "whatever..."  
    show murad_laugh at left        
    B "Oh crybaby is angry"   
    hide me_normal
    show me_angry at right       
    M "Maaa"
    O "Kids, don't forget your lunch"
    B "I'll take both cuz she needs to lose some weight"
    K "Murad?"
    hide murad_laugh
    show murad_normal at right 
    B "Yes,khwahar"
    K"Could you take me to the market?"
    K"Can you come home early?"
    B "I have football practice today"
    O"Dokhtaram, thats ok"
    O "Pedar will come home today"
    K "Oh ok Mâdar" 

#scene 4 :hallway
show hallway with fade 
show dost at left 
S "How was your weekend?"
show me_normal at center 
M "nthg, couldn't go anywhere"
M "Pedar wasn't home and murad has his stupid football"
hide dost
show dost_happy at left
S "Ahmad is here!!"
hide me_normal
show me_shy at center
M "IS my hair fine?"
M "My dress?"
S "He's coming here!!"
show ahmad at right
a "hello girls"
S "hi"
menu:
    "Say a hi":
        M "Hi ahmad"
        hide ahmad 
        show ahmad_shy at right 
        a "you.."
        M "me?"
        a "I have something for you.."
        S "For her?"
        a "yes!"
        a "I thought you'd like some books?"
        hide me_shy
        show me_happy at center
        M "Books for me?"
        a "..."
        a "yes please take them"
        a "I'm late for english byeee"
        hide ahmad_shy
        M "wait!thanky..."

    "Stay slient":
        M ".."
        show me_normal
        hide ahmad
        show ahmad_shy at right 
        a "I.."
        a "Have something"
        M "Huh? What?"
        a "books..."
        a " I mean, I got you books.."
        a "I thought you'd like them"
        hide me_normal 
        show me_happy at center
        M "Books for me?"
        a "yess, i mean"
        a "byeei, i'm late to my class"
        hide ahmad 
        M "wait! thanky..."
S "Books for you..aghhhhh" 
hide me_happy
show me_shy at right 
M "I meann"
M "Maybe a goodbye gift?"
S "Or not?"
hide me_shy
hide dost_happy 

#scene 6:class
scene class1 with fade 
show ostad at right 
T "Morning children"
T "Has everyone brought their homework?"
T "I'm not going to grade it tomorrow"
show me_normal at left 
M "Teacher! "
M " I have done it...Could you grade at it?"
"Class:But we haven't"
hide me_normal
show ostad_angry at center 
T "So only she is the only who has done the homework?"
hide me_normal
show me_happy at left
hide ostad_angry
show ostad at center
T "Could you show the class the homework?"
menu:
    "Teach the class":
        hide ostad
        show me_normal at center
        M "Ok teacher"
        M "Here, \(x\) is an unknown number. We need to find what number we add to 12 to get 25...."
        hide me_normal
        scene class1 with fade 
        show ostad at center
        show me_normal at left 
        T "Great job"
        T "Who taught this? This is not how I usually solve the questions"
        T "My madar did.."
        hide ostad 
        hide me_normal 

    "No":
        M "Sorry, teacher..."
        M "My mom taught it so, I can't explain it properly "
        T "Thats fine, take you seat"    
        hide me_normal 
hide ostad
show ostad at center        
hide me_happy 
T "Class, I'll won't be coming tomorrow"
T "You can get your homework graded by Teacher Farid"
show dost_happy with moveinleft 
S "Where are you going sir?"
T "I.."
hide ostad
show ostad_awkard at center 
T "I'm going to my sister's graduation"
S "oh!"
S "Is graduation earlier in her school?"
T"..."
T "She is graduating.."
T "University"
"Class: AGhhh!!"
"Class:What is a university?"
hide dost_happy 
show ostad_awkard at center
T "University is a place where you study after highschool and become something"
hide ostad_awkard
scene class2 
show dost_shocked at left 
show me_shocked at right 
M "Isn't your sister a girl?"
T "Ofc she is"
M "Is she a teacher?"
T "No! she is graduating in aerospace engineering"
T "She will be a engineer"
"Class:aghhhh!!"
S "But how?"
T "She lives in USA"
show ahmad at center 
a "So girls can..."
a "Be engineers?"
hide ahmad
hide me_shocked
hide dost_shocked 
scene class1 
show ostad_awkard 
T "Woman in foreign countries can study.."
"Class:OooOoooo"
play sound "audio/ring.mp3"
$ renpy.pause(2.0)
stop sound 





        







    
    














    