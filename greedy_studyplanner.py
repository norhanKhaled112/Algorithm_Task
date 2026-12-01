#this code compares the marks per hour of different subjects and 
#chooses the best subjects to complate 46 degree
import matplotlib.pyplot as plt


subjects = [
    ("Algorithms", 6, 30),
    ("Databases", 4, 16),
    ("OS", 5, 15),
    ("Networks", 3, 6),
]

total_hours = 10

ranked = sorted(subjects, key=lambda s: s[2] / s[1], reverse=True)

rem = total_hours
plan = []

for name, hrs, marks in ranked:
    rate = marks / hrs
    take = min(hrs, rem)
    gained = take * rate
    plan.append((name, take, hrs, gained, rate))
    rem -= take

plt.ion()
fig, ax = plt.subplots(figsize=(8, 4.5))

names = [p[0] for p in plan]
max_hrs = [p[2] for p in plan]

for step in range(1, len(plan) + 1):
    ax.clear()

    curr_hrs = [plan[i][1] if i < step else 0 for i in range(len(plan))]
    curr_marks = sum(plan[i][3] for i in range(step))

    y = range(len(names))
    ax.barh(y, max_hrs, height=0.45, color="#e2e8f0", label="Total Hours")
    ax.barh(y, curr_hrs, height=0.45, color="#3b82f6", label="Allocated Hours")

    for i in range(step):
        _, taken, _, earned, rate = plan[i]
        ax.text(taken + 0.15, i, f"{taken:.1f}h (+{earned:.1f}m, {rate:.1f}/h)", va="center", fontsize=9)

    ax.set_yticks(y)
    ax.set_yticklabels(names)
    ax.invert_yaxis()
    ax.set_xlim(0, max(max_hrs) + 3.5)
    ax.set_xlabel("Hours")
    ax.set_title(f"Step {step}/{len(plan)} | Marks so far: {curr_marks:.1f}")
    ax.legend(loc="lower right")

    plt.tight_layout()
    plt.pause(0.9)

plt.ioff()
plt.show()