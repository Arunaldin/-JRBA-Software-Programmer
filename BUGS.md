# Billing bugs fixed

| # | Function | What goes wrong | Cause in the code | Fix | How I found it |
|---|---|---|---|---|---|
| 1 | `round_up_kg` | Fractional kg is rounded down. | `int()` truncates decimals. | Use `math.ceil()` and minimum 1. | Test 2.3 kg expecting 3. |
| 2 | `chargeable_weight` | Lower weight is selected. | Uses `min()` instead of `max()`. | Select the higher actual/volumetric weight. | Test actual 2 kg and volumetric 4.8 kg. |
| 3 | `parse_amount` | Comma-separated amount fails. | Commas are not removed. | Remove commas before `int()`. | Test `Rs 1,250`. |
| 4 | `discount_percent` | Exact slab boundary gets no discount. | Uses `>` instead of `>=`. | Include the boundary using `>=`. | Test 5,000 and 20,000. |
| 5 | `add_line` | Calls share the same default list. | Mutable list used as default argument. | Use `None` and create a fresh list. | Call twice without passing a list. |
| 6 | `invoice_total` | First invoice line is ignored. | Loop starts at index 1. | Iterate over every line. | Test a two-line invoice subtotal. |
