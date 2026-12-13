# AI-assisted (ChatGPT), checked by me
import math

GST_PERCENT = 18
VOLUMETRIC_DIVISOR = 5000
DISCOUNT_SLABS = [(20000, 10), (5000, 5)]


def round_up_kg(weight_kg):
    """Round a weight up to a whole kg, with a minimum of 1 kg."""
    return max(math.ceil(weight_kg), 1)


def chargeable_weight(actual_kg, length_cm, width_cm, height_cm):
    """Return the higher actual or volumetric weight, rounded up."""
    volumetric = length_cm * width_cm * height_cm / VOLUMETRIC_DIVISOR
    return round_up_kg(max(actual_kg, volumetric))


def parse_amount(text):
    """Parse amounts such as 'Rs 1,250' or '980' into an integer."""
    cleaned = text.replace("Rs", "").replace(",", "").strip()
    return int(cleaned)


def discount_percent(monthly_amount):
    """Return the applicable monthly discount percentage."""
    for minimum, percent in DISCOUNT_SLABS:
        if monthly_amount >= minimum:
            return percent
    return 0


def add_line(description, amount, lines=None):
    """Add an invoice line, creating a fresh list when none is supplied."""
    if lines is None:
        lines = []

    lines.append({"description": description, "amount": amount})
    return lines


def invoice_total(lines):
    """Return subtotal, discount, GST and total for invoice lines."""
    subtotal = 0
    for index in range(1, len(lines)):
        subtotal += lines[index]["amount"]

    discount = subtotal * discount_percent(subtotal) // 100
    taxable = subtotal - discount
    gst = taxable * GST_PERCENT // 100

    return {
        "subtotal": subtotal,
        "discount": discount,
        "gst": gst,
        "total": taxable + gst
    }