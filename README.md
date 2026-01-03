# Weekend Getaway Ranker – Data Engineering Assessment

## Overview
The Weekend Getaway Ranker is a rule-based recommendation engine that ranks nearby
weekend travel destinations in India based on distance, user rating, and popularity.

The goal of this project is to demonstrate data engineering fundamentals such as
data processing, feature normalization, business-rule filtering, and ranking logic
using Python and Pandas.

---

## Problem Statement
Given a **source city**, recommend the **top weekend travel destinations** by
considering:
- Distance (closer destinations preferred)
- Rating (higher-rated places preferred)
- Popularity (more visited places preferred)

---

## Approach
1. Load structured travel data using Pandas
2. Calculate geospatial distance using the Haversine formula
3. Filter destinations within 500 km (weekend-friendly constraint)
4. Normalize distance, rating, and popularity
5. Compute a weighted score for ranking
6. Sort destinations by final score

---

## Scoring Formula
Final Score =
0.4 × Rating +
0.3 × Popularity +
0.3 × Distance Score


Distance score is inverted so that nearer locations receive higher scores.

---

## Tech Stack
- Python
- Pandas

---

## Project Structure
