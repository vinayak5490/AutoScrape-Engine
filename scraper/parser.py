"""Parser module for extracting and processing scraped data."""

def parse_item(item):
    """
    Parse individual item from scraped content.
    
    Args:
        item: The item element to parse
        
    Returns:
        dict: Parsed item data
    """
    return {
        "title": item.get("title", ""),
        "price": item.get("price", "")
    }


def parse_items(items):
    """
    Parse multiple items from scraped content.
    
    Args:
        items: List of item elements
        
    Returns:
        list: List of parsed items
    """
    return [parse_item(item) for item in items]
