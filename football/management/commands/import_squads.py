import csv
from django.core.management.base import BaseCommand, CommandError
from football.models import club_team, player


class Command(BaseCommand):
    help = "Import players from a squad list CSV into club_team and player models."

    def add_arguments(self, parser):
        parser.add_argument("csv_path", type=str, help="Path to the squad list CSV file")

    def handle(self, *args, **options):
        csv_path = options["csv_path"]

        try:
            f = open(csv_path, encoding="utf-8")
        except FileNotFoundError:
            raise CommandError(f"File not found: {csv_path}")

        reader = csv.DictReader(f)

        created_clubs = 0
        created_players = 0
        updated_players = 0
        skipped = []

        with f:
            for row in reader:
                full_name = row["Full Name"].strip()
                position = row["POS"].strip()
                nationality_code = row["Team Code"].strip()
                club_name = row["CLUB"].strip()

                # Get or create the club
                club_obj, was_created = club_team.objects.get_or_create(club_name=club_name)
                if was_created:
                    created_clubs += 1

                # Create or update the player.
                # Full Name + club is used as the natural key since the CSV has no unique ID.
                player_obj, was_created = player.objects.update_or_create(
                    name=full_name,
                    club=club_obj,
                    defaults={
                        "position": position,
                        "nationality": nationality_code,
                    },
                )
                if was_created:
                    created_players += 1
                else:
                    updated_players += 1

        self.stdout.write(self.style.SUCCESS(
            f"Done. Clubs created: {created_clubs}. "
            f"Players created: {created_players}. Players updated: {updated_players}."
        ))
        if skipped:
            self.stdout.write(self.style.WARNING(f"Skipped rows: {skipped}"))