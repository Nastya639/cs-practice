import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

charts = Path(__file__).parent / "charts"
charts.mkdir(exist_ok=True)
##1
days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
visitors = [42, 55, 61, 58, 76, 33, 18]
fig, ax = plt.subplots()
ax.plot(days, visitors, marker="o", linewidth=2, color="steelblue")
ax.set_title("Посещения библиотеки за неделю")
ax.set_xlabel("День недели")
ax.set_ylabel("Посетители, чел.")
ax.grid(True, linestyle="--", alpha=0.7)
plt.savefig(charts / "01_library.png", dpi=150, bbox_inches="tight")
plt.close(fig)