# LinkedIn Insights Microservice
## Overview

The LinkedIn Insights Microservice is a backend application designed to fetch, store, and serve insights for LinkedIn company pages using a given Page ID (the last part of a LinkedIn company URL).

The system follows a DB-first approach:

- If data for a page already exists in the database, it is returned directly

- If not, the service scrapes publicly available information from LinkedIn, stores it, and then returns the result

- The application is built with FastAPI, Selenium, and MongoDB, focusing on clean architecture, separation of concerns, and extensibility.

---

## Tech Stack

- Backend Framework: FastAPI

- Scraping: Selenium (ChromeDriver)

- Database: MongoDB

- ODM: Beanie

- Language: Python 3.11

- API Documentation: Swagger (FastAPI built-in)

- Testing / Demo: Postman Collection

---

## Project Structure
```bash
linkedin-insights-microservice/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│
│   ├── core/
│   │   ├── __init__.py
│   │   └── database.py          # MongoDB + Beanie initialization
│
│   ├── models/
│   │   ├── __init__.py
│   │   ├── page.py              # Page document schema
│   │   └── post.py              # Post document schema
│
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── page_routes.py       # /pages/{page_id}
│   │   └── post_routes.py       # /pages/{page_id}/posts
│
│   ├── scraper/
│   │   ├── __init__.py
│   │   ├── base_scraper.py      # Selenium driver setup
│   │   └── linkedin_scraper.py  # Page & post scraping logic
│
│   ├── services/
│   │   ├── __init__.py
│   │   ├── page_service.py      # DB-first page fetch logic
│   │   └── post_service.py      # DB-first posts fetch logic
│
│   ├── utils/
│   │   ├── __init__.py
│   │   └── helpers.py           # (optional) shared helpers / filters
│
│   ├── schemas/
│   │   ├── __init__.py
│   │   └── response.py          # (optional) response schemas
│
│   └── tests/
│       ├── __init__.py
│       └── test_health.py       # (optional) basic sanity test
│
├── postman/
│   └── linkedin-insights-postman-collection.json
│
├── .env                          # Environment variables
├── .gitignore                    # venv, cache, secrets excluded
├── requirements.txt              # Python dependencies
├── chromedriver.exe              # Selenium driver (local use)
├── README.md                     # Project documentation
└── venv/                         # Virtual environment (gitignored)
```
---
## Features Implemented

### 1. LinkedIn Page Scraping

- Scrapes public LinkedIn company pages using Page ID

- Extracts basic page information (e.g., company name)

- Designed to gracefully handle missing or unavailable fields

### 2. Database Persistence

- Stores scraped data in MongoDB

- Uses separate collections for pages and posts

- Maintains relationships using page_id

### 3. DB-First Fetch Strategy

- First request triggers scraping and storage

- Subsequent requests fetch data directly from MongoDB

- Verified using timestamps and repeated API calls

### 4. Posts Support

- Fetches recent posts (configurable limit)

- Stores posts in MongoDB

- Filters out non-post content such as cookie banners and footer text

- Returns an empty list when posts are not publicly available

### 5. RESTful APIs

- Clean and simple GET endpoints

- Pagination supported where applicable

- Swagger UI available for easy testing

---

## API Endpoints
### Health Check
```bash
GET /
```
Response:
```bash
{
  "message": "Service is running"
}
```
---
### Get Page Details
```bash
GET /pages/{page_id}
```
Example:

```bash
GET /pages/deepsolv
```
Response:

```bash
{
  "page_id": "deepsolv",
  "name": "Deepsolv",
  "followers": null,
  "last_scraped_at": "2025-12-14T10:42:07.114Z"
}
```
---
### Get Recent Posts for a Page
```bash
GET /pages/{page_id}/posts?limit=10
```

Example:
```bash
GET /pages/deepsolv/posts?limit=5
```

Response:
```bash
[
  {
    "page_id": "deepsolv",
    "content": "Excited to announce new opportunities..."
  }
]
```

If no public posts are available:
```bash
[]
```

---

## Running the Project Locally
### 1. Clone the Repository
```bash
git clone <your-github-repo-url>
cd <repo-name>
```

### 2. Create Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate
```

### 3.Install Dependencies
```bash
pip install -r requirements.txt
```
### 4. Start MongoDB

Make sure MongoDB is running locally:
```bash
mongod
```
### 5. Run the Server
```bash
uvicorn app.main:app --reload
```
### 6. Open API Docs
```bash
http://127.0.0.1:8000/docs
```

---

## Postman Collection

A Postman collection is included in the repository under:
```bash
postman/linkedin-insights-postman-collection.json
```

This collection contains:

- Health check endpoint

- Page details endpoint

- Posts endpoint

The collection can be imported directly into Postman for demo or evaluation.

---

## Design Notes & Limitations

- LinkedIn heavily restricts unauthenticated access to certain data

- Some fields (followers count, posts, employees, comments) may be unavailable on public pages

- The system is designed to handle partial data gracefully using optional fields

- Additional page metadata, comments, and employee data are structured for future extension

---

## Future Improvements

- Scraping additional page metadata (industry, website, description, headcount)

- Comments on posts

- Employee data extraction

- Advanced filtering (follower range, industry, name search)

- Caching with TTL

- AI-generated page summaries

- Dockerization and deployment

---

## Conclusion

This project demonstrates a complete backend pipeline including scraping, persistence, and REST API design.
The architecture prioritizes clarity, extensibility, and real-world constraints of public data access.