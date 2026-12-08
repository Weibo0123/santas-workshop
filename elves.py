def count_elves(team):
    if not team:
        return 0
    return len(team)

def busiest(team):
    return max(team, key=team.get) if team else None
