📊 Student Performance Data Analysis

An exploratory data analysis (EDA) project built with Python, Pandas, and NumPy to clean, organize, and make sense of student academic records—looking closely at grade distributions and how much showing up to class actually affects exam scores.

🎯 About the Project

Real-world school data is rarely clean. It usually comes packed with missing entries, typos, and duplicate rows that can throw off your numbers. I put this project together to walk through a practical, end-to-end data analysis workflow—taking a messy spreadsheet of student records and turning it into reliable insights.

What I Set Out to Do

• Clean up the mess: Track down and fix missing values, duplicate entries, and out-of-range numbers.
• Break down the numbers: Calculate core stats (mean, median, standard deviation, and min/max) to see how students are performing across different subjects.
• Test the attendance link: Measure the correlation between attendance rates and test scores to see if regular attendance really pays off.

🛠️ Tools Used

• Python 3.x
• Pandas – Used for loading the dataset, filtering, removing duplicates, and filling in missing values.
• NumPy – Used under the hood for quick math, statistical calculations, and correlation matrices.

🔄 How It Works


1. Getting a Feel for the Data

First, I loaded the raw CSV into a Pandas DataFrame and checked its overall shape, data types, and summary stats to spot any obvious red flags.

2. Cleaning & Prepping

• Dropping Duplicates: Checked for and removed repeat student entries using drop_duplicates() so single records wouldn't skew the class averages.
• Handling Missing Values: Scanned for blank cells across the columns and handled them thoughtfully—using mean or median imputation for missing scores and attendance numbers where appropriate.
• Sanity Checks: Verified that all exam scores and attendance percentages fell within realistic, valid ranges.

3. Digging Into the Stats

• Subject Breakdowns: Computed the average, median, and spread (standard deviation) for each subject as well as overall student averages.
• Attendance vs. Grades: Ran correlation checks with Pandas and NumPy to see how closely attendance tracks with higher scores in each class.

🚀 Getting Started


What You'll Need

Make sure you have Python installed on your machine, then grab Pandas and NumPy via pip:
bash
pip install pandas numpy
Use code with caution.

Running the Code

1. Clone this repository to your local machine:bash
git clone https://github.com/your-username/student-performance-analysis.git
cd student-performance-analysis
Use code with caution.
2. Run the analysis script directly (or open up the Jupyter Notebook if you want to explore step-by-step):bash
python src/analysis.py
Use code with caution.

📈 Key Takeaways (Fill in with your actual numbers)

• Data Cleanup: Caught and removed [X] duplicate rows and fixed [Y] missing entries before running the numbers.
• Top & Toughest Subjects: Students scored highest on average in [Subject Name] ([Score]), while [Subject Name] had the widest gap between the highest and lowest scores.
• Does Attendance Matter? Found a [strong / moderate / positive] correlation (r = [Value]) between attendance and overall grades—backing up the idea that consistent attendance goes hand-in-hand with better results.
