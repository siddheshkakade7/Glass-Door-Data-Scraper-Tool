# main.py  
# Acts as the entry point of the project. It calls the scraping function with chosen keyword and location, then passes the results to the utility function to save them into a CSV file. 

from scraper import fetch_jobs
from utils import save_to_csv

def main():
    print("Scraping Glassdoor jobs with Playwright...")
    jobs = fetch_jobs("python developer", "India")  # auto-pagination
    save_to_csv(jobs, "data/jobs.csv")
    print(f"Saved {len(jobs)} jobs to data/jobs.csv")

if __name__ == "__main__":
    main()
