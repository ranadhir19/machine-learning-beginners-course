"""MLB 1.01 coding session: a written rule vs a fitted line, same data.
All twenty messages are a fictional composite written for this lesson.
Label: 1 = spam, 0 = genuine. Split BEFORE fitting: first 14 rows are
learning data, last 6 are test data the search never receives.
"""
# (prize_word, exclamation_marks, links, label)
MESSAGES = [
    (1, 3, 2, 1), (1, 2, 1, 1), (0, 4, 2, 1), (1, 1, 1, 1),
    (0, 1, 0, 0), (0, 0, 1, 0), (1, 1, 0, 0), (0, 2, 0, 0),
    (0, 3, 1, 1), (1, 4, 3, 1), (0, 2, 2, 1), (0, 1, 1, 0),
    (0, 0, 0, 0), (0, 2, 0, 0),
    (0, 0, 2, 1), (0, 5, 3, 1), (1, 2, 2, 1), (0, 1, 2, 1),
    (0, 0, 0, 0), (1, 0, 0, 0),
]
train, test = MESSAGES[:14], MESSAGES[14:]

def rule(prize, exclam, links):
    return 1 if (prize == 1 or links >= 2) else 0

def suspicion(prize, exclam, links):
    return 2 * prize + exclam + links

def count_correct(predict, rows):
    return sum(1 for p, e, l, y in rows if predict(p, e, l) == y)

print("rows:", len(MESSAGES), "spam:", sum(y for *_, y in MESSAGES))
print("rule on learning data:", count_correct(rule, train), "of", len(train))
best_line, best_score = None, -1
for line in range(0, 11):
    fitted = lambda p, e, l, line=line: 1 if suspicion(p, e, l) >= line else 0
    score = count_correct(fitted, train)
    print("line", line, "learning correct:", score)
    if score > best_score:
        best_line, best_score = line, score
print("chosen line:", best_line)
fitted_best = lambda p, e, l: 1 if suspicion(p, e, l) >= best_line else 0
print("rule on test data:", count_correct(rule, test), "of", len(test))
print("fitted on test data:", count_correct(fitted_best, test), "of", len(test))
