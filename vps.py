# AI-assisted (ChatGPT), checked by me
import argparse
import csv
import json
import sys
from pathlib import Path

from algorithms import build_graph, shortest_route
from models import Hub, make_parcel


def load_bookings(path):
    """Load valid CSV bookings into a Hub and return rejected-row details."""
    hub = Hub("Vaigai Parcel Service")
    rejected = []

    with open(path, newline="", encoding="utf-8") as handle:
        reader = csv.reader(handle)
        next(reader, None)  # Skip the header

        while True:
            line_number = reader.line_num + 1

            try:
                row = next(reader)
            except StopIteration:
                break

            if not row or all(not value.strip() for value in row):
                continue

            values = [value.strip() for value in row]

            if len(values) != 5:
                rejected.append({
                    "line": line_number,
                    "reason": "Expected exactly 5 values"
                })
                continue

            parcel_id, sender, destination, weight_text, service = values

            try:
                weight = float(weight_text)
            except ValueError:
                rejected.append({
                    "line": line_number,
                    "reason": "Weight must be a number"
                })
                continue

            try:
                parcel = make_parcel(
                    parcel_id, sender, destination, weight, service
                )
                hub.add(parcel)
            except ValueError as exc:
                rejected.append({
                    "line": line_number,
                    "reason": str(exc)
                })

    return hub, rejected


def _read_roads(path):
    rows = []

    with open(path, newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)

        for row in reader:
            rows.append((
                row["from"].strip(),
                row["to"].strip(),
                float(row["km"])
            ))

    return rows


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Vaigai Parcel Service command-line tool"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    summary_parser = subparsers.add_parser("summary")
    summary_parser.add_argument("bookings")

    export_parser = subparsers.add_parser("export")
    export_parser.add_argument("bookings")
    export_parser.add_argument("output")

    route_parser = subparsers.add_parser("route")
    route_parser.add_argument("from_town")
    route_parser.add_argument("to_town")
    route_parser.add_argument("--roads", default="data/roads.csv")

    args = parser.parse_args(argv)

    try:
        if args.command in ("summary", "export"):
            hub, rejected = load_bookings(args.bookings)
            parcels = list(hub)
            total = sum(parcel.charge() for parcel in parcels)

            if args.command == "summary":
                counts = {}

                for parcel in parcels:
                    counts[parcel.service] = (
                        counts.get(parcel.service, 0) + 1
                    )

                services = ", ".join(
                    f"{name}={counts[name]}"
                    for name in sorted(counts)
                )

                print(f"Valid bookings: {len(hub)}")
                print(f"Rejected rows: {len(rejected)}")
                print(f"Total charge: Rs {total}")
                print(f"By service: {services}")

            else:
                output_path = Path(args.output)
                output_path.parent.mkdir(
                    parents=True,
                    exist_ok=True
                )

                payload = {
                    "valid_count": len(hub),
                    "rejected": rejected,
                    "total_charge": total,
                    "parcels": [
                        parcel.to_dict() for parcel in parcels
                    ],
                }

                with output_path.open(
                    "w",
                    encoding="utf-8"
                ) as handle:
                    json.dump(payload, handle, indent=2)

                print(
                    f"Wrote {args.output} ({len(hub)} parcels)"
                )

            return 0

        roads = _read_roads(args.roads)
        graph = build_graph(roads)

        distance, path = shortest_route(
            graph,
            args.from_town,
            args.to_town
        )

        if path:
            print(f"{' -> '.join(path)} ({distance} km)")
        else:
            print(
                f"No route from {args.from_town} to {args.to_town}"
            )

        return 0

    except FileNotFoundError:
        path = (
            args.bookings
            if args.command in ("summary", "export")
            else args.roads
        )

        print(
            f"Error: file not found: {path}",
            file=sys.stderr
        )
        return 1

    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())