# Implementation Notes

1. Fixed city normalization to handle different capitalization and city aliases.
2. Fixed experience parsing to select the lowest number from experience ranges.
3. Updated duplicate detection to ignore case differences.
4. Added URL normalization to remove tracking parameters.
5. Implemented job search with city, role, and fresher filters.
6. Sorted search results by posting date, newest first.
7. Implemented the FastAPI `GET /jobs` endpoint.
8. Configured CORS for frontend-backend communication.
9. Built a responsive frontend with job search and city filtering.
10. Tested the implementation using pytest and API testing.