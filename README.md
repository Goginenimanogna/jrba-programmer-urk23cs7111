# Vaigai Parcel Service (VPS)

## Project Overview
A Python command-line application for parcel booking, billing, and delivery route management.

## Features
- Parcel booking and validation
- Standard, Express, and Fragile services
- Parcel status tracking
- Billing and invoice calculations
- Searching and sorting algorithms
- Duplicate detection
- Shortest route using Dijkstra's algorithm
- CSV input and JSON export
- Automated testing using pytest

## Requirements
- Python 3.13
- pytest

## Installation
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt

## Commands

Booking summary:
python vps.py summary

Export bookings:
python vps.py export

Find a route:
python vps.py route Tiruchirappalli Madurai

Run tests:
python -m pytest -v

## Project Structure
- algorithms.py - Algorithms
- models.py - Parcel and hub classes
- billing.py - Billing calculations
- vps.py - Command-line application
- bench.py - Benchmarks
- data/ - CSV datasets
- tests/ - Automated tests
- BUGS.md - Bug documentation
- COMPLEXITY.md - Complexity analysis

## Author
Register Number: URK23CS7111
