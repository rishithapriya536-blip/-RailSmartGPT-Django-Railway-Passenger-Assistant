from django.core.management.base import BaseCommand
from assistant.data import TRAINS
from assistant.models import Train

class Command(BaseCommand):
    help = 'Load or refresh clearly labelled RailSmartGPT demonstration train schedules.'
    def handle(self, *args, **options):
        for item in TRAINS:
            Train.objects.update_or_create(number=item['number'], defaults={
                'name': item['name'], 'source': item['source'], 'destination': item['destination'],
                'departure': item['departure'], 'arrival': item['arrival'], 'running_days': item['days'],
                'classes': item['classes'], 'duration': item.get('duration',''), 'fare_from': item.get('fare_from',0),
                'is_active': True, 'is_demo': True,
            })
        self.stdout.write(self.style.SUCCESS(f"Loaded {len(TRAINS)} demonstration trains."))
