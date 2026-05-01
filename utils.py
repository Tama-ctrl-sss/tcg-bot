from difflib import get_close_matches


# ---------------------------
# NAME NORMALIZER
# ---------------------------
def normalize_name(name):
    name = name.lower()

    mapping = {
        "luffy": "Monkey D. Luffy",
        "monkey d luffy": "Monkey D. Luffy",
        "law": "Trafalgar Law",
        "trafalgar law": "Trafalgar Law",
        "zoro": "Roronoa Zoro",
        "roronoa zoro": "Roronoa Zoro",
    }

    for k, v in mapping.items():
        if k in name:
            return v

    return name.title()


# ---------------------------
# GRADE DETECTOR (PSA / RAW)
# ---------------------------
def detect_grade(text):
    text = str(text).lower()

    if "psa 10" in text:
        return "PSA 10"
    elif "psa 9" in text:
        return "PSA 9"
    elif "psa" in text:
        return "PSA"
    else:
        return "RAW"


# ---------------------------
# SMART SEARCH (FUZZY MATCH)
# ---------------------------
def smart_search(query, dataset):
    query = str(query).lower()

    results = []

    for row in dataset:
        name = str(row.get("Name", "")).lower()
        series = str(row.get("Series", "")).lower()
        grade = str(row.get("Grade", "")).lower()
        price = str(row.get("Price", "")).lower()

        # match rules (SMART LOGIC)
        if (
            query in name or
            query in series or
            query in grade or
            any(word in name for word in query.split())
        ):
            results.append(row)

    return results

# ---------------------------
# PRICE STATISTICS
# ---------------------------
def price_stats(rows):
    prices = []

    for r in rows:
        try:
            prices.append(float(r["Price"]))
        except:
            continue

    if not prices:
        return None

    return {
        "avg": sum(prices) / len(prices),
        "high": max(prices),
        "low": min(prices)
    }


# ---------------------------
# SIMPLE PRICE ALERT SYSTEM
# ---------------------------
last_prices = {}


def price_alert(name, new_price):
    try:
        new_price = float(new_price)
    except:
        return None

    if name in last_prices:
        old_price = last_prices[name]

        if old_price == 0:
            change = 0
        else:
            change = ((new_price - old_price) / old_price) * 100

        if change >= 20:
            msg = f"📈 {name} UP +{change:.1f}%"
        elif change <= -20:
            msg = f"📉 {name} DOWN {change:.1f}%"
        else:
            msg = None
    else:
        msg = None

    last_prices[name] = new_price
    return msg