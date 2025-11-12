# SimplifiIQ AI Research Intern Assessment

## Author
**Name:** Tanisha Bhawsar  
**Course:** B.Tech (Computer Science)
**Year:** 2023-2027
**Date:** 12 November 2025  
**Python Version:** 3.13.2 

## Project Overview
This project is a submission for the **SimplifiIQ AI Research Intern Assessment**.  
It includes:
1. **Part A – Log Analysis using Python (`analyze_logs.py`)**
2. **Part B – Web Scraping and Summarization (`scrape_summarize.py`)**
3. **Documentation files:** `README.md`, `reflection.txt`, `ai_assist_log.txt`


## Part A – Log Analysis
### Description
This script analyzes a CSV file (`task_logs.csv`) containing user activity logs.  
It:
- Reads and cleans the data  
- Filters out invalid rows (missing or negative durations)  
- Calculates total work time per user and per task type  
- Identifies top 3 task types by total time spent  
- Saves results to new CSV and text files  

### Output Files
- `time_per_user.csv`  
- `time_per_task.csv`  
- `summary_report.txt`

### Run Instructions
python analyze_logs.py
Part B – Web Scraping & Summarization
Description
This script scrapes text data from a list of URLs provided in urls.txt, summarizes the content, and stores the results in summary.csv.

Files
Input: urls.txt

Output: summary.csv

Run Instructions
Without API:

python scrape_summarize.py
If using Chatgpt API (optional):

Add your API key in a .env file as:

GEMINI_API_KEY=your_api_key_here
Run:
python scrape_summarize.py

Dependencies
Make sure these libraries are installed:

pip install pandas requests beautifulsoup4 openpyxl python-dotenv
Folder Structure

SimplifiIQ-assessment/
│
├── analyze_logs.py
├── scrape_summarize.py
├── task_logs.csv
├── urls.txt
├── time_per_user.csv
├── time_per_task.csv
├── summary_report.txt
├── summary.csv
├── README.md
├── reflection.txt
└── ai_assist_log.txt

Notes
Python version: 3.10+ (tested on 3.13.2)

Optional: Chatgpt API key required for AI summarization.

Acknowledgement
This project was developed with guidance from ChatGPT (OpenAI) for educational purposes and learning assistance.


