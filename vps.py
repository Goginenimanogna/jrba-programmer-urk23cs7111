
from algorithms import build_graph, shortest_route
import json
import csv
import argparse
import sys
import os

from models import Hub, make_parcel


# AI-assisted (ChatGPT), checked by me.
def load_bookings(path):
    """Load valid parcel bookings and collect rejected rows."""
    hub = Hub("Tiruchirappalli")
    rejected = []

    with open(path, "r", newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        next(reader, None)

        for row in reader:
            if not row:
                continue

            line_number = reader.line_num
            row = [value.strip() for value in row]

            if len(row) != 5:
                rejected.append({
                    "line": line_number,
                    "reason": "Expected exactly 5 values"
                })
                continue

            parcel_id, sender, destination, weight, service = row

            try:
                weight_kg = float(weight)
                parcel = make_parcel(
                    parcel_id,
                    sender,
                    destination,
                    weight_kg,
                    service
                )
                hub.add(parcel)

            except ValueError as error:
                rejected.append({
                    "line": line_number,
                    "reason": str(error)
                })

    return hub, rejected


# AI-assisted (ChatGPT), checked by me.
def load_roads(path):
    """Load road connections and build a road graph."""
    rows = []

    with open(path, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            rows.append({
                "from_town": row["from"].strip(),
                "to_town": row["to"].strip(),
                "km": int(row["km"])
            })

    return build_graph(rows)


# AI-assisted (ChatGPT), checked by me.
def show_summary(hub, rejected):
    parcels = list(hub)

    service_counts = {
        "express": 0,
        "fragile": 0,
        "standard": 0
    }

    for parcel in parcels:
        service_counts[parcel.service] += 1

    print(f"Valid bookings: {len(parcels)}")
    print(f"Rejected rows: {len(rejected)}")
    print(f"Total charge: Rs {hub.total_revenue()}")
    print(
        f"By service: express={service_counts['express']}, "
        f"fragile={service_counts['fragile']}, "
        f"standard={service_counts['standard']}"
    )


# AI-assisted (ChatGPT), checked by me.
def export_bookings(hub, rejected, output_path):
    parcels = list(hub)

    data = {
        "valid_count": len(parcels),
        "rejected": rejected,
        "total_charge": hub.total_revenue(),
        "parcels": [parcel.to_dict() for parcel in parcels]
    }

    output_folder = os.path.dirname(output_path)

    if output_folder:
        os.makedirs(output_folder, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

    print(f"Wrote {output_path} ({len(parcels)} parcels)")


# AI-assisted (ChatGPT), checked by me.
def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Vaigai Parcel Service"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    summary_parser = subparsers.add_parser("summary")
    summary_parser.add_argument(
        "bookings",
        nargs="?",
        default="data/bookings.csv"
    )
    summary_parser.add_argument(
        "--bookings",
        dest="bookings_option"
    )

    export_parser = subparsers.add_parser("export")
    export_parser.add_argument(
        "bookings",
        nargs="?",
        default="data/bookings.csv"
    )
    export_parser.add_argument(
        "--bookings",
        dest="bookings_option"
    )
    export_parser.add_argument(
        "--output",
        default="out/bookings.json"
    )

    route_parser = subparsers.add_parser("route")
    route_parser.add_argument("from_town")
    route_parser.add_argument("to_town")
    route_parser.add_argument(
        "--roads",
        default="data/roads.csv"
    )

    args = parser.parse_args(argv)

    if args.command == "route":
        try:
            graph = load_roads(args.roads)

            distance, route = shortest_route(
                graph,
                args.from_town,
                args.to_town
            )

        except FileNotFoundError:
            print(
                f"Error: file not found: {args.roads}",
                file=sys.stderr
            )
            return 1

        except ValueError as error:
            print(f"Error: {error}", file=sys.stderr)
            return 1

        if distance is None:
            print(
                f"No route from {args.from_town} to {args.to_town}"
            )
        else:
            print(
                f"{' -> '.join(route)} ({distance} km)"
            )

        return 0

    bookings_path = args.bookings_option or args.bookings

    try:
        hub, rejected = load_bookings(bookings_path)

    except FileNotFoundError:
        print(
            f"Error: file not found: {bookings_path}",
            file=sys.stderr
        )
        return 1

    if args.command == "summary":
        show_summary(hub, rejected)
        return 0

    if args.command == "export":
        export_bookings(hub, rejected, args.output)
        return 0

    return 0


if __name__ == "__main__":
    sys.exit(main())
