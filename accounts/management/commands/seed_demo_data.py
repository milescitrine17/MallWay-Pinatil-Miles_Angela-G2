from django.contrib.auth.models import User
from django.core.management.base import BaseCommand
from django.db import transaction

from accounts.models import Destination, Profile


class Command(BaseCommand):
    help = 'Seed idempotent demo test accounts and sample mall destinations for deployment.'

    @transaction.atomic
    def handle(self, *args, **options):
        admin_user, created = User.objects.get_or_create(
            username='admin_clara',
            defaults={
                'email': 'clara@mallway.com',
                'first_name': 'Clara',
                'last_name': 'Santos',
            },
        )
        if created:
            admin_user.set_password('ClaraPassword123!')
            admin_user.save()
        Profile.objects.update_or_create(
            user=admin_user,
            defaults={'role': 'admin', 'contact_number': '0917-555-0101'},
        )

        customer_user, created = User.objects.get_or_create(
            username='shopper_dan',
            defaults={
                'email': 'dan@example.com',
                'first_name': 'Dan',
                'last_name': 'Reyes',
            },
        )
        if created:
            customer_user.set_password('DanPassword123!')
            customer_user.save()
        Profile.objects.update_or_create(
            user=customer_user,
            defaults={'role': 'customer', 'contact_number': '0917-555-0202'},
        )

        sample_destinations = [
            {
                'name': 'Starlight Fashion Co.',
                'category': 'Shopping',
                'description': 'Contemporary apparel, footwear, and seasonal accessories.',
                'floor': 'Level 2',
                'location': 'Unit 204, Central Atrium',
                'operating_hours': '10:00 AM - 9:00 PM',
                'featured': True,
            },
            {
                'name': 'Bistro De Manila',
                'category': 'Dining',
                'description': 'Modern Filipino comfort dishes, artisan coffee, and desserts.',
                'floor': 'Level 3',
                'location': 'Unit 308, Food Hall',
                'operating_hours': '10:00 AM - 10:00 PM',
                'featured': True,
            },
            {
                'name': 'CyberWave Tech Hub',
                'category': 'Services',
                'description': 'Laptops, mobile accessories, and certified device repair counter.',
                'floor': 'Level 1',
                'location': 'Unit 112, North Wing',
                'operating_hours': '10:00 AM - 9:00 PM',
                'featured': False,
            },
            {
                'name': 'CineMax Luxe Theaters',
                'category': 'Entertainment',
                'description': 'Dolby Atmos cinema halls with recliner seating and snack lounge.',
                'floor': 'Level 4',
                'location': 'Unit 401, Sky Level',
                'operating_hours': '11:00 AM - 11:30 PM',
                'featured': True,
            },
            {
                'name': 'Concierge & Lost and Found',
                'category': 'Amenities',
                'description': 'Guest assistance, wheelchair lending, stroller rentals, and mall directions.',
                'floor': 'Ground Floor',
                'location': 'Main Lobby Desk',
                'operating_hours': '9:00 AM - 10:00 PM',
                'featured': False,
            },
        ]

        created_count = 0
        for item in sample_destinations:
            _, was_created = Destination.objects.get_or_create(
                name=item['name'],
                floor=item['floor'],
                location=item['location'],
                defaults={
                    'category': item['category'],
                    'description': item['description'],
                    'operating_hours': item['operating_hours'],
                    'featured': item['featured'],
                    'archived': False,
                    'created_by': admin_user,
                },
            )
            if was_created:
                created_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f'Seed complete: test accounts ready, {created_count} new destination(s) added.'
            )
        )
