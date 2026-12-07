import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path


folder = Path("charts")
folder.mkdir(exist_ok=True)


x = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
y = [42, 55, 61, 58, 76, 33, 18]


plt.figure()
plt.plot(x, y, marker='o')

plt.title("Посещения библиотеки за неделю")
plt.xlabel("День недели")
plt.ylabel("Посетители, чел.")
plt.grid(True)

plt.savefig(folder / "01_library.png")
plt.close()

x = ["Python", "Английский", "Дизайн", "Робототехника"]
y = [34, 21, 17, 28]


fig, ax = plt.subplots()
bars = ax.bar(x, y)

ax.bar_label(bars)

ax.set_title("Запись на факультативы")
ax.set_xlabel("Факультатив")
ax.set_ylabel("Студенты, чел.")
ax.set_ylim(0, 40)

fig.savefig(folder / "02_courses.png")
plt.close()

x = np.array([
    8, 10, 12, 12, 14, 15, 15, 16, 17, 18,
    18, 19, 20, 20, 21, 22, 23, 24, 25, 26,
    28, 30, 32, 35, 37, 40, 42, 45, 48, 52,
])

plt.figure()

plt.hist(x, bins=6, edgecolor='black')
plt.title("Время на дорогу до университета")
plt.xlabel("Время, мин")
plt.ylabel("Число студентов")
plt.grid(axis='y')
plt.savefig(folder / "03_travel_time.png")
plt.close()


x = [1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6]
y = [42, 47, 51, 56, 58, 64, 67, 71, 74, 81]

plt.figure()

plt.scatter(x, y, s=70, alpha=0.7)

plt.title("Подготовка и результат теста")
plt.xlabel("Подготовка, часы")
plt.ylabel("Баллы")

plt.savefig(folder / "04_study_score.png")
plt.close()


fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4))

x1 = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
y1 = [42, 55, 61, 58, 76, 33, 18]

ax1.plot(x1, y1, marker='o')
ax1.set_title("Посещения библиотеки")
ax1.set_xlabel("День недели")
ax1.set_ylabel("Посетители")
ax1.grid(True)


x2 = ["Python", "Английский", "Дизайн", "Робототехника"]
y2 = [34, 21, 17, 28]

bars2 = ax2.bar(x2, y2)
ax2.bar_label(bars2)
ax2.set_title("Запись на факультативы")
ax2.set_xlabel("Факультатив")
ax2.set_ylabel("Студенты")
ax2.set_ylim(0, 40)


fig.suptitle("Данные студенческого кампуса")

fig.savefig(folder / "05_two_panels.png")
plt.close()

