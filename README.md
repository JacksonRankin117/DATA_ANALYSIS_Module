# Overview

The goal of this project is to develop software tools for analyzing astronomical datasets, with a focus on exploring stellar properties, distributions, and kinematics. By building this software, I am enhancing my skills in data processing, visualization, and scientific computation, which are key capabilities for a software engineer working with large datasets.

The dataset used is from the Gaia DR2 / TGAS catalog which contains astrometric information for almost two million stars.

The purpose of writing this software is to automate the process of cleaning, analyzing, and visualizing stellar data, to generate statistics and to identify high-velocity or nearby stars. This provides a framework for exploring large-scale astronomical data efficiently.

[Software Demo Video](https://youtu.be/7o2HRi8qs0Ue)

# Data Analysis Results

How many stars are within 100 parsecs of the Sun?
Answer: 38,339 stars.

How many stars are bright (G < 10)?
Answer: 420,915 stars.

How many stars have high tangential velocities (>200 km/s)?
Answer: 33,907 stars.

What is the distribution of stars across distance bins?
Answer:

0–50 pc: 6,402 stars

50–100 pc: 31,937 stars

100–200 pc: 159,058 stars

200–500 pc: 710,565 stars

500–1000 pc: 658,185 stars

1000–5000 pc: 429,366 stars

5000–10000 pc: 17,864 stars

What are the mean absolute magnitudes and tangential velocities for each bin?

Answer: Values range from absolute G magnitude ~6 for the nearest stars to ~–3 for the farthest stars, and tangential velocities from ~33 km/s to ~236 km/s in the farthest bin.

Top 10 stars with highest tangential velocities: 

Listed in the software output; velocities reach up to 19,127,350 km/s for extreme outliers 

# Development Environment

Tools Used: VS Code, Git, Python virtual environment, terminal for Git operations, matplotlib for plotting.

Programming Language: Python 3.13

Libraries:

 - pandas for data handling and analysis

 - numpy for numerical operations

 - matplotlib for visualization

 - glob for csv concatenations

 - scipy for useful scientific operations

# Useful Websites

{Make a list of websites that you found helpful in this project}
* [pandas.pydata.org](https://pandas.pydata.org/)
* [matplotlib.org](https://matplotlib.org/)

# Future Work

{Make a list of things that you need to fix, improve, and add in the future.}
* Use C++ and Python/Julia for faster times
* Use more efficient plotting libraries
* Implement more sophisticated filtering for outliers in velocity and magnitude