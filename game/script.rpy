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
define S = Character("Dost")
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
image me_angry = "images/me_angry.png"
image me_happy = "images/me_happy.png"
image me_shy = "images/me_shy.png"
image me_cry = "images/me_cry.png"

# murad:
image murad_normal = "images/murad.png"
image murad_laugh = "images/murad_laugh.png"

# ahmad:
image ahmad = "images/ahmad.png"
image ahmad_shy = "images/ahmad_shy.png"

# mâdar:
image madar = "images/madar.png"
image madar_burkha = "images/madar_burkha.png"
image madar_happy = "images/madar_happy.png"
image madar_sad = "images/madar_sad.png"
image madar_shocked = "images/madar_shocked.png"
image madar_normal = "images/madar_normal.png"

# dost:
image dost = "images/dost.png"
image dost_happy = "images/dost_happy.png"
image dost_shocked = "images/dost_shocked.png"

# pedar:
image pedar = "images/pedar.png"
image pedar_sad = "images/pedar_sad.png"

# khwahar:
image khwahar_bride = "images/khwahar_bride.png"
image khwahar_sad = "images/khwahar_sad.png"
image khwahar_cry = "images/khwahar_cry.png"
image khwahar_cry2 = "images/khwahar_cry2.png"
image khwahar_sad = "images/khwahar2_sad.png"
image khwahar_cry = "images/khwahar2_cry.png"


# ostad:
image ostad = "images/ostad.png"
image ostad_angry = "images/ostad_angry.png"
image ostad_awkard = "images/ostad_awkard.png"

# backgrounds:
image hospital = "images/hospital.png"
image home1 = "images/home1.png"
image home2 = "images/home2.png"
image heaven = "images/heaven.png"
image cafeteria = "images/cafeteria.png"
image cafeteria1 = "images/cafeteria1.png"
image cafeteria2 = "images/cafeteria2.png"
image cafeteria3 = "images/cafeteria3.png"
image cafeteria4 = "images/cafeteria4.png"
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

    $ renpy.pause(2.0)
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

        "End story":
            return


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


    # scene 2: The news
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


    # scene 3 : Me's school day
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
        "Don't ruin your morning":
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
    K "Could you take me to the market?"
    K "Can you come home early?"
    B "I have football practice today"
    O "Dokhtaram, thats ok"
    O "Pedar will come home today"
    K "Oh ok Mâdar"


    # scene 4 : hallway
    scene hallway with fade
    show dost at left
    show me_normal at center
    S "How was your weekend?"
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


    # scene 6: class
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
            M "Here, x is an unknown number. We need to find what number we add to 12 to get 25...."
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
    T "No! she will be engineer"
    "Class:aghhhh!!"
    S "But how?"
    T "She lives in USA"
    T "She went to USA 14 years ago with our pedar"
    show ahmad at center
    a "So girls can..."
    a "Be engineers?"
    hide me_shocked
    scene class1
    show ostad_awkard
    T "Woman in foreign countries can study.."
    "Class:OooOoooo"
    play sound "audio/bell.mp3"
    $ renpy.pause(2.0)
    stop sound
    T "Goodbye class"
    hide ostad_awkard


    # scene 7: realization
    scene cafeteria with fade
    show me_sad with moveinright
    show dost with moveinleft
    S "What even is this food!"
    S "Your kabuli pulao looks so nice "
    M "They can..."
    S "Huh! What?"
    M "Woman can be engineers too? They.."
    M "They can study!"
    S "Oh yea, in some UA...place right?"
    hide dost
    show dost_happy at left
    S "Your pulao is getting coldddd!!"
    M "Forget puloa!"
    M "Woman can study?!"
    hide dost_happy
    show dost at left
    M "Woman can be engineers.."
    M "Maybe they can be doctors and nurse and even teachers "
    S "No! teacher said they can be engineers in a place SA"
    menu:
        "Correct her":
            M "He said USA not jus SA"
            S "Oh yea USA"

        "Let it be":
            M "yes but what if it was more than engineers"

    M "Maybe after this graduation"
    M "We would go there and we can study too"
    S "yes, maybe we can"
    S "But? we need a man too "
    S "We will turn 13 soon"
    hide me_sad
    show me_angry at left
    M "Maybe your pedar? "
    M "Mudar isn't taking me for sure"
    M "He didn't take Khwahar to market this morning"
    hide dost
    show dost_happy at right
    S "OkaY i'll ask him"
    S "By the way"
    S "The pulao is getting cold"
    hide me_angry
    show me_happy at left
    M "HAHA ok, eat"
    hide dost_happy
    hide me_happy
    scene cafeteria3
    $ renpy.pause(0.2)
    scene cafeteria4
    $ renpy.pause(0.2)
    scene cafeteria3
    $ renpy.pause(0.2)


    # scene 8: coming home
    scene home1 with fade

    show me_normal at right with moveinright
    M "Mâdar! I'm home!"

    show madar_burkha at left
    O "Salām, azizam."
    O "How was school?"
    M "Mom, you went to market?"
    M "Yes, murad came early and already left too"

    menu:
        "Tell her about the teacher's sister":
            M "Mâdar, something happened today!"
            O "What happened?"
            M "Our teacher's sister is graduating from university!"
            M "She's studying aerospace engineering!"

        "Ask her about university":
            M "Mâdar?"
            O "Yes, azizam?"
            M "Have you ever seen a university?"
            O "Of course. I used to teach at one."
            M "You were a professor?"
            O "Yes, I was."

        "Tell her about USA":
            M "Mâdar, do you know a place called USA?"
            O "USA?"
            M "Yes! Apparently girls can study there!"
            O "Where did you hear that?"

    M "Teacher said his sister lives there."
    M "She is going to become an engineer!"

    O "Azizam..."
    O "Why are you suddenly talking about America?"

    menu:
        "I want to study there!":
            M "I want to go there too!"
            M "I want to study in a university!"
            M "Maybe I could become an engineer!"

        "Can we go there?":
            M "Could we go to USA?"
            M "Could I study there instead?"

        "I want to see it myself":
            M "I want to see what it's like."
            M "I want to know how their schools are."
            M "I want to study like those girls."

    O "..."
    O "You want to go to the USA?"

    M "Yes, Mâdar!"
    O "Azizam..."
    O "Do you think it's that easy?"
    M "Why not?"
    M "Dost and I could go together!"
    O "Dost?"
    M "Yes! I already asked her about it!"
    O "You already asked her?"
    M "She said her father might be able to take us!"
    M "Maybe he could take me with him!"
    O "And what did her father say?"
    hide me_normal
    show me_happy at right
    M "..."
    M "But Mâdar, imagine!"
    M "Dost and I could study there!"
    M "We could go to university together!"
    O "Azizam, listen to me."

    menu:
        "What about your university?":
            M "You went to university too."
            M "You were a professor!"
            M "Why can't I?"

        "But I really want to go":
            M "I know it's difficult."
            M "But I really want to."

        "Ask if she would come too":
            M "Would you come with us?"
            O "Oh, azizam..."

    O "I was a professor, yes."
    O "But things changed."
    O "They wanted me to resign."
    O "I couldn't even return to the classroom."
    hide me_happy
    show me_angry at right

    menu:
        "Ask why":
            M "But why did they do that?"
            O "Because the rules changed."
            O "And women like me were no longer allowed to work as before."

        "Stay quiet":
            M "..."
            O "I know, azizam."

        "Get upset":
            M "That's not fair!"
            O "No, it isn't."
            O "But being angry won't make those rules disappear."

    M "Then what am I supposed to do?"
    O "I don't know, azizam."
    O "I wish I had an answer."
    M "But I don't want to stop studying."
    O "I know."
    M "Dost and I will find a way."
    M "We can still go, right?"
    O "...."
    M "I'm going!!!"
    M "Or i'll fail and repeat a year"
    O "First, finish your homework."
    M "Mâdar!"
    hide madar_burkha
    hide me_angry
    scene black with fade
    "That night, I couldn't stop thinking about the USA."
    "Maybe there were other places where we can study"
    "A place where I could become an engineer."
    "Maybe Dost and I could really go there."
    "I fell asleep thinking about all the things we could do."


label scene_9:
    # scene 9: the next morning
    scene bedroom with fade
    "The next morning..."
    "I woke up still thinking about yesterday."
    "I wondered if Dost had told her father about our idea."
    scene home1 with fade
    show me_normal at right
    show madar_normal at left
    M "Mâdar, do you need help?"
    O "You're awake early, azizam."
    M "I wanted to help with breakfast."
    O "Then bring the plates, please."
    M "Okay!"
    play sound "audio/door.mp3"
    $ renpy.pause(1.0)
    O "Someone's at the door."
    show pedar at center with moveinright
    D "Salām."
    O "Salām. You're home."
    M "Pedar!"
    D "Salām, my shazadi."
    D "Where is Khwahar?"
    O "She's upstairs."
    D "Could you call her?"
    menu:
        "Go call Khwahar":
            M "Khwahar! Pedar is home!"

        "Ask what happened":
            M "Pedar, is everything okay?"
            D "We'll talk when your sister comes."

    hide me_normal
    show khwahar2_sad at right
    K "You called me, Pedar?"
    D "Come sit down."
    D "I met your uncle yesterday."
    K "Oh..."
    D "His family has been asking about you."
    D "They want you to marry Farid."
    K "Farid?"
    hide me_normal
    show me_shocked at right
    M "Our cousin Farid?"
    D "Yes."
    K "But... I barely know him."
    D "You have met him at family gatherings."
    K "I don't really talk to him."
    D "But his family is respectable. They are our relatives."
    K "Pedar..."
    D "I want what's best for you, Khwahar."
    D "I really do."
    K "..."
    D "We'll discuss it again."
    hide khwahar_sad
    show khwahar_cry at right
    menu:
        "Sit beside Khwahar":
            M "Khwahar..."
            M "Come sit with me."

        "Ask Pedar to wait":
            M "Pedar, please don't decide yet."
            D "I haven't decided everything."

        "Stay quiet":
            M "..."


    # scene 10: Truth
    scene bedroom with fade
    show me_sad at right
    show khwahar2_cry at left
    M "Do you know Farid well?"
    K "Not really."
    K "I've only seen him when our families visit."
    M "Are you going to marry him?"
    K "I don't know what's going to happen."
    M "..."
    K "Everyone has already started talking about it."
    menu:
        "Ask if she can refuse":
            M "Can't you tell them no?"
            K "It's not that simple, Me."

        "Ask if Mâdar knows":
            M "Does Mâdar know how you feel?"
            K "She knows I'm unhappy."

        "Stay quiet":
            M "..."
            K "I wish I knew what to do."

    M "What do you want?"
    hide khwahar2_cry
    show khwahar2_sad at left
    K "I just wish they would ask me first."
    "Neither of us said anything for a while."
    M "I'm here, Khwahar."
    K "I know, azizam."
    M "Khwahar?"
    K "Hmm?"
    M "What if we went to the USA?"
    M "Do you know there is a place where we can study and become engineers"
    M "You know woman too!"
    menu:
        "Explain your plan excitedly":
            M "Dost and I could ask her father."
            M "Maybe he could take you with him."

        "Ask if she wants to come":
            M "Would you come with me?"
            K "Of course I'd want to see somewhere different."

        "Imagine your future together":
            M "We could study together."
            M "You could become anything you wanted."
            K "That sounds wonderful, Me."

    K "..."
    M "Dost and I could ask her father."
    M "Maybe he could take you with him."
    K "Do you really think Pedar would let you go?"
    M "I don't know."
    K "And even if he did, who would arrange everything?"
    K "You can't just leave the country by yourself."
    M "But there must be a way."
    K "I used to think that too."
    M "What do you mean?"
    K "I thought I could keep studying."
    K "I thought I could choose what I wanted to do."
    K "But look at me now."
    menu:
        "Ask what happened":
            M "What happened to your studies?"
            K "I kept repeating the year."

        "Ask why she stopped trying":
            M "Why didn't you try again?"
            K "I did, Me. More than once."

        "Tell her she can still study":
            M "You can still learn, Khwahar."
            K "I know. But learning at home isn't the same as going to school."

    M "..."
    M "I'll fail this year then."
    K "For how many years?"
    K "How times will you fail it"
    K "I failed it thrice...."
    K "I'm still nowhere"
    M "..."
    K "I don't want you to give up."
    hide me_sad
    show me_cry at right
    K "But wanting something doesn't mean people will let you have it."
    menu:
        "Ask what you can do":
            M "Then what can we do?"
            K "I wish I knew."

        "Get angry":
            M "It's so unfair!"
            K "I know, azizam."

        "Ask if she has given up":
            M "Have you given up?"
            K "No. I just don't know where to go from here."

    M "So what are we supposed to do?"
    K "I don't know."
    K "I really don't."
    M "Is marriage the only thing left for us?"
    K "Sometimes it feels like everyone has already decided that's our future."
    M "I don't want that."
    K "Neither did I."
    "I looked at Khwahar."
    "She had no answer for me."
    "And for the first time, I didn't have one either."
    scene black with fade
    hide khwahar2_sad
    hide me_cry


    # scene 10: six months later
    scene black with fade
    "Six months later..."
    "A lot had changed since that night."
    "She is 13....."
    "Today was Khwahar's wedding."
    scene home1 with fade
    show me_burkha at right
    show madar_burkha at left
    O "Azizam, come here."
    M "Yes, Mâdar?"
    O "Help me with these flowers, please."
    menu:
        "Arrange the flowers":
            M "Like this?"
            O "Beautiful, azizam."

        "Ask about Khwahar":
            M "Where is Khwahar?"
            O "She's getting ready."

        "Complain about all the work":
            M "There are so many things to do!"
            O "That's what happens at weddings."

    O "Could you check on your sister?"
    scene bedroom with fade
    show khwahar_bride at right
    show me_burkha at left
    M "Khwahar?"
    K "Hmm?"
    M "You look..."
    M "I don't know what to say."
    K "Is that good or bad?"
    menu:
        "Tell her she looks beautiful":
            M "You look beautiful!"
            K "Thank you, azizam."

        "Make a joke":
            M "Farid won't recognize you!"
            K "You think so?"
            M "Maybe!"

        "Ask if she's nervous":
            M "Are you nervous?"
            K "A little."

    M "Do you want to get married?"
    K "Me..."
    K "I don't know what I want anymore."
    menu:
        "Ask if she wants to leave":
            M "Do you want to go somewhere else?"
            K "And go where?"

        "Remind her of your childhood":
            M "Remember when we used to talk about our future?"
            K "I remember."

        "Hold her hand":
            M "..."
            K "Thank you, azizam."

    K "Is Pedar downstairs?"
    M "Yes."
    K "Then I suppose it's time."
    menu:
        "Tell her not to go":
            M "Can't you stay a little longer?"
            K "I wish I could."

        "Ask her to visit":
            M "You'll come visit us, right?"
            K "Of course I'll try."

        "Say goodbye":
            M "I'll miss you."
            K "I'll miss you too."

    hide khwahar_bride
    hide me_burkha
    scene home1 with fade
    show khwahar_bride at center
    show me_burkha at right
    show madar_burkha at left
    D "Everyone is waiting."
    K "I'm coming, Pedar."
    D "You look beautiful, daughter."
    K "Thank you."
    O "May you always be happy, azizam."
    K "Mâdar..."
    menu:
        "Let them have a moment":
            "I stepped back and watched them."

        "Go hug Khwahar":
            M "One more hug!"
            K "Come here, azizam."

        "Ask Pedar something":
            M "Pedar?"
            D "Yes, my daughter?"
            M "Will Khwahar be happy?"
            D "I hope she will."

    "Mâdar held her daughter for a moment."
    M "Khwahar!"
    K "Yes?"
    menu:
        "Tell her you love her":
            M "I love you."
            K "I love you too."

        "Ask her to remember you":
            M "Don't forget me, okay?"
            K "Never."

        "Wish her happiness":
            M "I hope everything goes well."
            K "...."

    "People began calling for her again."
    "And just like that, Khwahar walked towards the room full of guests."
    hide khwahar_bride
    hide me_burkha
    hide madar_burkha
    scene black with fade
    show me_burkha at center
    "The house was full of people celebrating."
    "Everyone was smiling and congratulating our family."
    "I wondered if this was what my future would look like too."
    "Khwahar had once dreamed of seeing the world."
    "And I still wanted to study."
    "But what would happen when my turn came?"
    hide me_burkha
    scene black with fade
    "Shouldn't everyone with the same dreams get the same opportunities?"
    "Does skills and intelligence see gender?"
    "Two girls. The same dreams. Two different worlds."
    "But was either of them given a choice?"

    menu:
        "Live her fate":
            jump a

        "End the story":
            return