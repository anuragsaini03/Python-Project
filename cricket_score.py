# Cricket Score Application

class Batsman:
    def __init__(self, name):
        self.name = name
        self.runs = 0
        self.balls = 0
        self.fours = 0
        self.sixes = 0

    def add_runs(self, runs):
        self.runs += runs
        self.balls += 1

        if runs == 4:
            self.fours += 1
        elif runs == 6:
            self.sixes += 1

    def strike_rate(self):
        if self.balls == 0:
            return 0
        return round((self.runs / self.balls) * 100, 2)


team = input("Team Name: ")

players = []

n = int(input("Number of Players: "))

for i in range(n):
    players.append(Batsman(input(f"Player {i+1}: ")))

striker = 0
non_striker = 1
next_player = 2

score = 0
wickets = 0
balls = 0
extras = 0

while wickets < n - 1:

    overs = balls // 6
    ball = balls % 6

    print("\n" + "=" * 40)
    print(f"{team} : {score}/{wickets}")
    print(f"Overs : {overs}.{ball}")
    print(f"Run Rate : {round(score / ((balls/6) if balls else 1), 2)}")
    print("=" * 40)

    print(f"Striker     : {players[striker].name} ({players[striker].runs})")
    print(f"Non-Striker : {players[non_striker].name} ({players[non_striker].runs})")

    event = input("\nRuns(0-6), w=Wicket, wd=Wide, nb=No Ball, end=Finish : " ).lower()

    if event == "end":
        break

    elif event == "wd":
        score += 1
        extras += 1
        print("Wide Ball")
        continue

    elif event == "nb":
        score += 1
        extras += 1
        print("No Ball")
        continue

    elif event == "w":
        wickets += 1
        balls += 1

        print(players[striker].name, "OUT!")

        if next_player >= n:
            print("All Players Finished")
            break

        striker = next_player
        next_player += 1

    elif event.isdigit():

        run = int(event)

        if run > 6:
            print("Invalid Runs")
            continue

        score += run
        players[striker].add_runs(run)

        balls += 1

        if run % 2 == 1:
            striker, non_striker = non_striker, striker

    else:
        print("Invalid Input")
        continue

    if balls % 6 == 0:
        striker, non_striker = non_striker, striker

print("\n")
print("=" * 50)
print("MATCH SUMMARY")
print("=" * 50)

overs = balls // 6
ball = balls % 6

print(f"Team : {team}")
print(f"Score : {score}/{wickets}")
print(f"Overs : {overs}.{ball}")
print(f"Extras : {extras}")

if balls:
    print(f"Run Rate : {round(score / (balls/6), 2)}")

print("\nBatting Scorecard")
print("-" * 60)

print(f"{'Player':15}{'R':>5}{'B':>5}{'4s':>5}{'6s':>5}{'SR':>8}")

for p in players:
    print(
        f"{p.name:15}{p.runs:>5}{p.balls:>5}{p.fours:>5}{p.sixes:>5}{p.strike_rate():>8}"
    )

print("=" * 50)