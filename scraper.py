# scraper.py
# Contains the Playwright logic for interacting with Glassdoor.
# It opens the job search page, scrolls to load listings, extracts job details
# (title, company, location, salary, and job URL), and handles pagination until
# no “Next” button is available.

from playwright.sync_api import sync_playwright

def fetch_jobs(keyword, location):
    jobs = []
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=500)
        page = browser.new_page()
        page.set_extra_http_headers({"User-Agent": "Mozilla/5.0"})

        url = f"https://www.glassdoor.co.in/Job/jobs.htm?sc.keyword={keyword}&locT=C&locId=115&locKeyword={location}"
        page.goto(url, timeout=60000)
        page.wait_for_load_state("networkidle")

        page_num = 1
        while True:
            print(f"Scraping page {page_num}...")

            # Scroll to bottom to trigger lazy loading
            page.evaluate("window.scrollBy(0, document.body.scrollHeight)")
            page.wait_for_timeout(3000)

            # Find all job titles
            titles = page.query_selector_all("a[data-test='job-title']")
            for title_el in titles:
                title = title_el.inner_text()
                job_url = title_el.get_attribute("href")

                # Go up to parent container
                card = title_el.evaluate_handle("el => el.closest('div')").as_element()

                # Updated selectors based on your HTML snippet
                company_el = card.query_selector("span[class*='compactEmployerName']")
                location_el = card.query_selector("div[data-test='emp-location']")
                salary_el = card.query_selector("div[data-test='detailSalary']")

                jobs.append({
                    "title": title,
                    "company": company_el.inner_text() if company_el else None,
                    "location": location_el.inner_text() if location_el else None,
                    "salary": salary_el.inner_text() if salary_el else None,
                    "job_url": job_url
                })

            # Pagination
            next_btn = page.query_selector("button[data-test='pagination-next']")
            if next_btn and next_btn.is_enabled():
                next_btn.click()
                page.wait_for_load_state("networkidle")
                page_num += 1
            else:
                break

        browser.close()
    return jobs
