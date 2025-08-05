import re

def extract_price_range(query):
    query = query.lower()
    range_filter = {}

    # Match "below 500", "under 1000", "less than Rs 1000"
    m = re.search(r"(?:under|below|less than)\s*(?:₹|rs\.?|inr)?\s*(\d+)\s*(?:rs|rupees|inr)?\b", query)
    if m:
        range_filter["lte"] = int(m.group(1))
        return range_filter

    # Match "above 500", "more than Rs 1000"
    m = re.search(r"(?:above|over|more than)\s*(?:₹|rs\.?|inr)?\s*(\d+)\s*(?:rs|rupees|inr)?\b", query)
    if m:
        range_filter["gte"] = int(m.group(1))
        return range_filter

    # Match "between 500 and 1000"
    m = re.search(r"(?:between|b/w)\s*(?:₹|rs\.?|inr)?\s*(\d+)\s*(?:and|&|n|-)\s*(?:₹|rs\.?|inr)?\s*(\d+)\s*(?:rs|rupees|inr)?\b", query)
    if m:
        range_filter["gte"] = int(m.group(1))
        range_filter["lte"] = int(m.group(2))
        return range_filter

    return None
