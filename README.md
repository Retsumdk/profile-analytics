# 📊 Profile Analytics

[![CI](https://github.com/Retsumdk/profile-analytics/workflows/CI/badge.svg)](https://github.com/Retsumdk/profile-analytics/actions)
[![Python](https://img.shields.io/badge/python-3.12-blue.svg)](https://python.org)
[![MIT License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

> Stylish tracking cards for Retsumdk's GitHub profile

## What this is

A profile view counter tells you a number. This repo keeps the number *and* what it is made of: where the visitors came from, which country, what device and browser, and which hours of the day they arrive in. The output is plain SVG committed to `cards/`, so the profile renders it inline with no JavaScript, no third-party image host and no cookies.

## How it works

1. `fetch_analytics.py` reads the views endpoint named by `ANALYTICS_URL` and folds the raw rows into counts: sources (Google, X, LinkedIn, Reddit, GitHub, YouTube, direct), countries, devices, browsers and hour-of-day buckets.
2. `generate_cards.py` turns those counts into seven SVGs in `cards/`, each about 600 bytes of hand-written markup.
3. `.github/workflows/update-analytics.yml` runs both every hour and commits the result, so the cards in this README are never more than an hour old.

Nothing is stored outside the repo: `analytics_data.json` is the aggregate, and the raw rows stay in the endpoint.

## Run it locally

```bash
export ANALYTICS_URL=https://your-host/api/profile-views   # any endpoint that answers {"count": n, "detailed": [...]}
python3 fetch_analytics.py      # Fetched 1818 total views, 1000 hourly
python3 generate_cards.py       # Cards generated!
python3 -m unittest discover -s tests -v
```

The generator is deterministic: running it on the committed `analytics_data.json` reproduces the committed cards byte for byte, which is what CI checks. Card text comes from request headers, so every label is HTML-escaped before it reaches the SVG.

![Profile Views](https://github.com/Retsumdk/profile-analytics/raw/main/cards/total_views.svg)
![Top Source](https://github.com/Retsumdk/profile-analytics/raw/main/cards/sources.svg)
![Top Country](https://github.com/Retsumdk/profile-analytics/raw/main/cards/country.svg)

## Hourly Activity
![Hourly](https://github.com/Retsumdk/profile-analytics/raw/main/cards/hourly.svg)

## Devices & Browsers
![Devices](https://github.com/Retsumdk/profile-analytics/raw/main/cards/devices.svg)
![Browsers](https://github.com/Retsumdk/profile-analytics/raw/main/cards/browsers.svg)

## 🔗 Related Repos

- [Retsumdk](https://github.com/Retsumdk/Retsumdk) — Main GitHub profile with live analytics dashboard

---
*Auto-updated every hour*

Built by [Retsumdk](https://github.com/Retsumdk)

