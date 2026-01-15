from scraper import scrape_linkedin_people
from ai_recruiter import analyze_candidates
import pandas as pd

def main():
    employees = scrape_linkedin_people()
    shortlisted = analyze_candidates(employees)

    df = pd.DataFrame(shortlisted)
    df.to_csv("output.csv", index=False)

    print("✅ Best Candidates:")
    for c in shortlisted:
        print("=" * 30)
        print(f"Name        : {c['name']}")
        print(f"Title       : {c['title']}")
        print(f"Match Score : {c['match_score']} / 100")
        print(f"Reason      : {c['reasoning']}")
        print("=" * 30)


if __name__ == "__main__":
    main()
