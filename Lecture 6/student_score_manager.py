scores = []

scores.append(45)
scores.append(88)
scores.append(92)
scores.append(60)
scores.append(75)

scores.remove(45)

print(f"Average: {sum(scores) / len(scores)}")
print(f"Highest: {max(scores)}")
print(f"Lowest: {min(scores)}")

scores.sort()
print(scores)

passed_scores = [score for score in scores if score >= 60]
print(passed_scores)
