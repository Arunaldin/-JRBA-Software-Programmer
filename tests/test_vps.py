import json
import pytest

import algorithms
import billing
import models
import vps


def test_binary_search_finds_item():
    assert algorithms.binary_search([3, 8, 15, 21], 15) == 2


def test_binary_search_missing_and_empty():
    assert algorithms.binary_search([1, 2, 3], 9) == -1
    assert algorithms.binary_search([], 5) == -1


def test_merge_sort_stable_and_does_not_mutate():
    original = [("a", 2), ("b", 1), ("c", 1)]
    assert algorithms.merge_sort(original, key=lambda x: x[1]) == [("b", 1), ("c", 1), ("a", 2)]
    assert original == [("a", 2), ("b", 1), ("c", 1)]


def test_find_duplicates():
    assert algorithms.find_duplicates(["b", "a", "b", "c", "a"]) == ["a", "b"]


def test_top_k_heaviest():
    assert algorithms.top_k_heaviest([("B", 5), ("A", 5), ("C", 9)], 2) == ["C", "A"]


def test_build_graph_and_shortest_route():
    graph = algorithms.build_graph([("A", "B", 2), ("B", "C", 3), ("A", "C", 9)])
    assert algorithms.shortest_route(graph, "A", "C") == (5, ["A", "B", "C"])


def test_shortest_route_no_path_and_unknown():
    graph = algorithms.build_graph([("A", "B", 2), ("X", "Y", 1)])
    assert algorithms.shortest_route(graph, "A", "X") == (None, [])
    with pytest.raises(ValueError, match="Unknown town"):
        algorithms.shortest_route(graph, "Z", "A")


def test_standard_parcel_charge():
    p = models.make_parcel("VPS1001", "Sri Ganesh Stores", "Madurai", 2.5, "standard")
    assert p.charge() == 100


def test_express_and_fragile_charge():
    assert models.make_parcel("VPS1002", "A", "B", 0.8, "Express").charge() == 90
    fragile = models.make_parcel("VPS1003", "A", "B", 12, "fragile")
    assert fragile.charge() == 305
    assert isinstance(fragile, models.StandardParcel)


def test_parcel_validation():
    with pytest.raises(ValueError):
        models.StandardParcel("VPS12", "A", "B", 2)
    with pytest.raises(ValueError):
        models.StandardParcel("VPS1001", " ", "B", 2)
    with pytest.raises(ValueError):
        models.StandardParcel("VPS1001", "A", "B", True)


def test_parcel_status_history():
    p = models.StandardParcel("VPS1001", "A", "B", 2)
    p.advance()
    p.advance()
    p.mark_returned()
    assert p.history == ["BOOKED", "IN_TRANSIT", "OUT_FOR_DELIVERY", "RETURNED"]
    with pytest.raises(models.InvalidStatusError):
        p.advance()


def test_hub_functions():
    hub = models.Hub("VPS")
    p1 = models.StandardParcel("VPS1001", "A", "Madurai", 2)
    p2 = models.ExpressParcel("VPS1002", "B", "Madurai", 1)
    hub.add(p1)
    hub.add(p2)
    assert len(hub) == 2
    assert hub.find("VPS1001") is p1
    assert len(hub.parcels_for("Madurai")) == 2
    assert hub.total_revenue() == 170
    with pytest.raises(ValueError, match="Duplicate parcel id"):
        hub.add(p1)


def test_round_up_kg():
    assert billing.round_up_kg(2.3) == 3
    assert billing.round_up_kg(0.2) == 1
    assert billing.round_up_kg(4) == 4


def test_billing_helpers():
    assert billing.chargeable_weight(2, 40, 30, 20) == 5
    assert billing.parse_amount("Rs 1,250") == 1250
    assert [billing.discount_percent(x) for x in (4999, 5000, 19999, 20000)] == [0, 5, 5, 10]


def test_add_line_uses_fresh_default():
    first = billing.add_line("one", 100)
    second = billing.add_line("two", 90)
    assert len(first) == 1
    assert len(second) == 1


def test_invoice_total_includes_first_line():
    assert billing.invoice_total([{"amount": 3000}, {"amount": 2500}]) == {
        "subtotal": 5500, "discount": 275, "gst": 940, "total": 6165
    }


def test_load_bookings_official_data():
    hub, rejected = vps.load_bookings("data/bookings.csv")
    assert len(hub) == 11
    assert [row["line"] for row in rejected] == [5, 9, 10, 12, 13, 18, 20]


def test_summary_command(capsys):
    assert vps.main(["summary", "data/bookings.csv"]) == 0
    output = capsys.readouterr().out
    assert "Valid bookings: 11" in output
    assert "Rejected rows: 7" in output


def test_export_command_creates_folder(tmp_path, capsys):
    output = tmp_path / "nested" / "report.json"
    assert vps.main(["export", "data/bookings.csv", str(output)]) == 0
    data = json.loads(output.read_text(encoding="utf-8"))
    assert data["valid_count"] == 11
