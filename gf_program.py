# This is a program written for Brooke and all men with girls

def question1():
    upset_status = input("Is your girlfriend upset?")
    return upset_status


def answer1(upset_status):
    if upset_status == "Yes" or upset_status == "yes" or upset_status == "ya" or upset_status == "yea" or upset_status == "yeah":
        pass
    else:
        exit("Congrats your okay!!!")


def question2():
    upset_status2 = input("Has she eaten in the past 4 hours?")
    return upset_status2


def answer2(upset_status2):
    if upset_status2 == "Yes" or upset_status2 == "yes" or upset_status2 == "ya" or upset_status2 == "yea" or upset_status2 == "yeah":
        pass
    else:
        exit("She is probably hungry feed her")


def question3():
    upset_status3 = input("Is she well-rested (Easy day, got sleep, etc.)")
    return upset_status3


def answer3(upset_status3):
    if upset_status3 == "Yes" or upset_status3 == "yes" or upset_status3 == "ya" or upset_status3 == "yea" or upset_status3 == "yeah":
        pass
    else:
        exit("She's probably tired, be patient and cuddle her")


def question4():
    upset_status4 = input("Did she have a rough day?")
    return upset_status4


def answer4(upset_status4):
    if upset_status4 == "Yes" or upset_status4 == "yes" or upset_status4 == "ya" or upset_status4 == "yea" or upset_status4 == "yeah":
        exit("It's not your fault just be as patient as possible and remember she's not mad at you")
    else:
        pass


def question5():
    print(input("Is she code redding?"))


def answer5():
    if question5 == "Yes" or question5 == "yes" or question5 == "ya" or question5 == "yea" or question5 == "yeah":
        print("Houston we have a problem")
    else:
        print("What")


def main():
    upset_status = question1()
    answer1(upset_status)
    upset_status2 = question2()
    answer2(upset_status2)
    upset_status3 = question3()
    answer3(upset_status3)
    upset_status4 = question4()
    answer4(upset_status4)

main()
