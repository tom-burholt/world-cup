import csv
from django.core.management.base import BaseCommand, CommandError
from football.models import player  # <-- adjust if your app is named differently


class Command(BaseCommand):
    help = (
        "Simplify player.name to 'first given name + full surname' "
        "(e.g. 'Riyad Karim' + 'Mahrez' -> 'Riyad Mahrez') using the original squad CSV."
    )

    def add_arguments(self, parser):
        parser.add_argument("csv_path", type=str, help="Path to the original squad list CSV file")

    def handle(self, *args, **options):
        csv_path = options["csv_path"]

        try:
            f = open(csv_path, encoding="utf-8")
        except FileNotFoundError:
            raise CommandError(f"File not found: {csv_path}")

        updated = 0
        not_found = []

        with f:
            reader = csv.DictReader(f)
            for row in reader:
                full_name = row["Full Name"].strip()
                first_name = row["FIRST NAME"].strip()
                last_name = row["LAST NAME(S)"].strip()

                first_token = first_name.split()[0] if first_name else ""
                simplified_name = f"{first_token} {last_name}".strip()

                # Match against the name currently stored (the original full name)
                count = player.objects.filter(name=full_name).update(name=simplified_name)
                if count:
                    updated += count
                else:
                    not_found.append(full_name)

        self.stdout.write(self.style.SUCCESS(f"Updated {updated} players."))
        if not_found:
            self.stdout.write(self.style.WARNING(
                f"No match found for {len(not_found)} rows (already renamed, or name changed since import). "
                f"First few: {not_found[:5]}"
            ))