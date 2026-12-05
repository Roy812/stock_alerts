from datetime import datetime

import matplotlib.pyplot as plt
import mplcursors
import ipywidgets as widgets
from IPython.display import clear_output, display
# import plotly


# dates_test = [
#     "2023-01-01", "2023-01-02", "2023-01-03", "2023-01-04", "2023-01-05",
#     "2023-01-06", "2023-01-07", "2023-01-08", "2023-01-09", "2023-01-10",
# ]
# prices_test = [700, 725, 800, 875, 950, 850, 825, 860, 880, 925]

# point_colors = ["gray"]

# plt.figure(figsize=(14, 8))

# for previous, current in zip(prices, prices[1:]):
#     point_colors.append(
#         "green" if current > previous else "red" if current < previous else "gray"
#     )

# for index in range(1, len(prices)):
#     plt.plot(
#         dates[index - 1:index + 1],
#         prices[index - 1:index + 1],
#         color=point_colors[index],
#     )

# points = plt.scatter(dates, prices, color=point_colors, marker="o", zorder=3)
# mplcursors.cursor(points, hover=True)

# 5. Add labels and display the plot
# plt.title('Stock Price History')
# plt.xlabel('Date')
# plt.ylabel('Price ($)')
# plt.grid(True)

# plt.plot(dates, prices, color="red", linestyle="--", label="Stock 1")
# plt.plot(dates_test, prices_test, color="blue", linestyle="--", label="Stock 2")
#  plt.legend()

# points = plt.scatter(dates, prices, color="red", marker="o", zorder=3, s=25)
# points_test = plt.scatter(dates_test, prices_test, color="blue", marker="o", zorder=3, s=25)
# mplcursors.cursor([points, points_test], hover=True)

# plt.show()



from pathlib import Path
import sys

project_root = Path.cwd()
if project_root.name == "data_analytics":
    project_root = project_root.parent

sys.path.insert(0, str(project_root))

from repository.stock_price_history_repository import get_stock_price_history
from utils.date_utils import format_timestamp_as_date

stock_price_history = get_stock_price_history("AAPL")
dates = []
prices = []
volume = []
for index, entry in enumerate(stock_price_history):
    created_at = entry["created_at"]
    timestamp = datetime.fromisoformat(created_at)
    dates.append(format_timestamp_as_date(timestamp))


dates = [
    "2023-01-01", "2023-01-02", "2023-01-03", "2023-01-04", "2023-01-05",
    "2023-01-06", "2023-01-07", "2023-01-08", "2023-01-09", "2023-01-10",
]
prices = [800, 850, 900, 950, 925, 975, 1000, 1025, 1050, 1100]
volume = [1200, 1500, 1100, 1800, 1600, 2100, 1900, 2300, 1700, 2500]

# plt.subplots(2, 1) creates 2 rows and 1 column of plots.
# It returns a figure and two plot areas. Python assigns them to fig, price_ax, and volume_ax.
# fig is the overall figure; price_ax is the top plot and volume_ax is the bottom plot.
# sharex=True makes both plots use the same horizontal date axis.
# figsize=(12, 7) sets the overall figure size to 12 inches wide by 7 inches tall.
# height_ratios=[3, 1] makes the top price plot about three times as tall as the bottom volume plot.
fig, (price_ax, volume_ax) = plt.subplots(
    2, 
    1, 
    sharex=True, 
    figsize=(12, 7),
    gridspec_kw={"height_ratios": [3, 1]},
)

price_ax.plot(dates, prices, color="blue", linestyle="--", label="Stock 1")
price_ax.set_ylabel("Price ($)")
price_ax.legend()
price_ax.grid(True)

volume_ax.bar(dates, volume, color="blue", label="Volume")
volume_ax.set_ylabel("Volume")
volume_ax.set_xlabel("Date")

points = price_ax.scatter(
    dates, prices,
    color="blue",
    marker="o",
    s=25,
    zorder=3,
)
mplcursors.cursor(points, hover=True)

fig.suptitle("Stock Price and Daily Volume")
fig.tight_layout()

# plt.show()
