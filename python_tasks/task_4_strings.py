# Task: String Formatting
# Goal: Transform a raw SKU into a readable title.

def format_sku(sku_string):
    """
    Instructions: Convert 'engine-oil-10w30' to 'Engine Oil 10w30'.
    """
    sku_items = sku_string.split("-")

    sku_items = [x.capitalize() for x in sku_items]

    return " ".join(sku_items)

 # "Brake Pads Ceramic"
print(format_sku("alternator-honda-crv"))