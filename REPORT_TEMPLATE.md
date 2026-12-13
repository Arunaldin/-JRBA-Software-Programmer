# Software Programmer Assessment Report

## 1. Project Summary
I developed a Python command-line tool for Vaigai Parcel Service. It validates booking CSV files, calculates parcel charges, exports JSON reports and finds shortest routes. Repository: [paste your public GitHub repository link]

## 2. Algorithms and Complexity
[Insert screenshot of the actual `python bench.py` output.]
The list membership test grows as the list becomes larger because it may inspect many elements. Binary search grows more slowly because it halves the sorted search range. Set membership remains almost flat on average because sets use hashing.

## 3. Class Design
[Insert your draw.io class diagram.]
FragileParcel inherits from StandardParcel because it uses the standard pricing calculation and adds a fixed fragile-handling fee. This keeps the standard price calculation in one place.

## 4. Bug Fix Summary
[Insert screenshot of your actual green GitHub Actions run.]
The hardest bug for me was [write honestly after testing]. I found it by [describe the failing test or observation] and fixed it by [describe the change].

## 5. Next Improvements
- Add stronger input validation and more edge-case tests.
- Add a richer report with date-wise and customer-wise summaries.

## 6. AI Use Declaration
I used ChatGPT as an assistant to understand requirements, review code and suggest test cases. I ran the code and checked outputs against the assessment examples, and changed any implementation that did not pass my tests.
