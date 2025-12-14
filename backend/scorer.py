def calculate_score(data):
    score = 0

    if data["files"] > 10:
        score += 15
    if data["readme"]:
        score += 20
    if data["tests"]:
        score += 20
    if data["commits"] > 10:
        score += 15
    if len(data["languages"]) >= 1:
        score += 10

    if score > 100:
        score = 100

    return score
