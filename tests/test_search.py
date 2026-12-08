from jobfeed.feed import search
from app import handle

JOBS = [
    {"id": "1", "company": "A", "title": "Data Analyst", "city": "PUNE", "experience": "0-2 yrs", "posted_on": "2026-11-01", "url": "u/1"},
    {"id": "2", "company": "B", "title": "Business Analyst", "city": "Pune", "experience": "Fresher", "posted_on": "2026-11-20", "url": "u/2"},
    {"id": "3", "company": "C", "title": "Data Analyst", "city": "Pune", "experience": "5+ years", "posted_on": "2026-11-25", "url": "u/3"},
    {"id": "4", "company": "D", "title": "Engineer", "city": "bangalore", "experience": "Internship", "posted_on": "2026-11-15", "url": "u/4"},
    {"id": "5", "company": "a", "title": "DATA ANALYST", "city": "pune", "experience": "0-2 yrs", "posted_on": "2026-11-01", "url": "u/1?utm_source=x"},
]

def test_search_city_and_role_newest_first():
    assert [j["id"] for j in search(JOBS, city="pune", role_contains="ANALYST")] == ["2", "1"]

def test_search_fresher_only_false_and_aliases():
    assert [j["id"] for j in search(JOBS, city="Pune", fresher_only=False)] == ["3", "2", "1"]
    assert [j["city"] for j in search(JOBS, city="Bangalore")] == ["Bengaluru"]

def test_search_no_filters_returns_clean_fresher_feed():
    assert [j["id"] for j in search(JOBS)] == ["2", "4", "1"]

def test_endpoint():
    status, body = handle("/jobs?city=Pune&q=analyst")
    assert status == 200 and body and all(j["city"] == "Pune" and "analyst" in j["title"].lower() for j in body)
    assert [j["posted_on"] for j in body] == sorted((j["posted_on"] for j in body), reverse=True)
    assert handle("/nope")[0] == 404
