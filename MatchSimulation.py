import random

def CalculateTeamStrength(Team):
    TotalRating = 0
    for Player in Team:
        TotalRating = TotalRating + Player.Rating 
    TeamStrength = TotalRating/11
    return TeamStrength

def CaclulateGoals(TeamStrength,OpponenentStrength):
    BaseChance = 0.15
    DifferenceStrength = TeamStrength - OpponenentStrength
    GoalChance = BaseChance + (DifferenceStrength * 0.005)
    if GoalChance < 0.05:
        GoalChance = 0.05
    elif GoalChance > 0.35:
        GoalChance = 0.35
    return GoalChance

def GoalAttempts(TeamStrength, OpponenentStrength):
    Attempts = 0
    DifferenceStrength = TeamStrength - OpponenentStrength
    Attempts = DifferenceStrength//5 + Attempts
    if Attempts < 2:
        Attempts = 2
    elif Attempts > 10:
        Attemtps = 10
    return Attempts

def GenerateGoals(Attempts, GoalChance):
    Goals = 0
    for i in range (0,Attempts):
        Random = random.random()
        if Random < GoalChance:
            Goals = Goals + 1
    return Goals

def MatchSim(HomeTeam, AwayTeam):
    HomeStrength = CalculateTeamStrength(HomeTeam) + 3
    AwayStrength = CalculateTeamStrength (AwayTeam)

    HomeGoalChance = CaclulateGoals(HomeStrength, AwayStrength)
    AwayGoalChance = CaclulateGoals(AwayStrength, HomeStrength)

    HomeAttempts = GoalAttempts(HomeStrength, AwayStrength)
    AwayAttempts = GoalAttempts(AwayStrength, HomeStrength)

    HomeGoals = GenerateGoals(HomeAttempts)
    AwayGoals = GenerateGoals(AwayAttempts)
    if HomeGoals > AwayGoals:
        Result = "Home Win"
    elif AwayGoals > HomeGoals:
        Result = "Away Win"
    else:
        Result = "Draw"
    return HomeGoals, AwayGoals, Result