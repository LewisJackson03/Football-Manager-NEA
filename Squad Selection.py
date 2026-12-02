def SquadSelection(Squad):
    StartingXI = ""
    Bench = ""
    Formations = [
        "1. 4-3-3",
        "2. 4-4-2",
        "3. 4-2-3-1",
        "4. 4-3-2-1",
        "5. 4-2-2-2",
        "6. 4-2-4",
        "7. 3-5-2",
        "8. 3-4-3",
        "9. 3-4-2-1",
        "10. 4-5-1",
        "11. 4-1-4-1",
        "12. 5-2-3",
        "13. 5-3-2",
    ]
    Formation = 0
    while Formation < 1 or Formation > 13:
        Formation = int(input("Select formation number: "))
        if Formation >= 1 and Formation <=len(Formations)+1:
            FormationChoice = Formations[Formation-1]
            print ("You Selected ", FormationChoice)
        else:
            print("Invalid Formation")

    while len(StartinXI) < 11:
        print (Squad)
        print ("Select Starting Players")
        