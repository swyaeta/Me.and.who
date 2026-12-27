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


#option B:
define M = Character("Me")
define B = Character("Murad")
define O = Character("Mâdar")
define D = Character("Pedar")
define K = Character("Khwahar")
define T = Character("Ostad")

# for indiviual sprites of option A
#for melissa
image melissa_baby="images/melissa_baby.png"
image melissa_normal="images/melissa_normal.png"
image melissa_excited="images/melissa_excited.png"
image melissa_shocked="images/melissa_shocked.png"
image melissa_sad="images/melissa_sad.png"
image melissa_grad="images/melissa_grad.png"

# for mom:
image mom="images/mom.png"


# for dad:
image dad="images/dad.png"
image dad_cry="images/dad_cry.png"

# marshall:
image marshall="images/marshall.png"
image marshall_laugh="images/marshall_laugh.png"

#Teacher:
image teacher="images/teacher.png"

# friend:
image sirea="images/sirea.png"
image sirea_grad="images/sirea_grad.png"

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


# backgrounds:
image hospital ="images/hospital.png"
image home1 ="images/home1.png"
image home2 ="images/home2.png"










#scene 1:
label start:
    play music "audio/birth.mp3" fadein 1.0

    scene hospital with fade
    "Push harder! harder!"
    show doctor at center:
    doc "One push moree!!"
    hide doctor

    scene heaven with fade
    show angel at center:
    A "It's time gurls!!!"
    A "Pick one option :D"
    hide angel

    scene hospital with fade
    # game starts
    menu:
        "Option A":
            show doctor at center:
            doc "It's a girl!!"
            hide doctor

            show mom at center:
            o "Oh! my beautiful girl :D"
            o "She got eyes and hair"
            show dad_cry at left:
            d "She is just as pretty as you"
            hide dad
            show melissa_baby at center:
            m "aghhh..!!!"
            hide melissa_baby

            #scene 2:
            scene home1 with fade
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
            scene home2 with fade






