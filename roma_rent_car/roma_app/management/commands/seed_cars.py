from django.core.management.base import BaseCommand

from roma_app.models import Car

DEMO_CARS = [
    {
        'name': 'Toyota Corolla',
        'category': 'economy',
        'price_per_day': 45,
        'description': 'Reliable, fuel-efficient, and smooth for daily commuting or city travel.',
        'image_url': 'https://lh3.googleusercontent.com/aida-public/AB6AXuBr4p2WsKAYS1Ut-Xn3NNukKu1fcrhcsz2NcjWpt5tuL8fqJFqtp1FLDk-y14gwy6Zrc2AiPbkmQDpD2pHkJjuELBZ47gjdZ-9lIBzTwOgwV_ZVE2Dyf2dqHmmVfJGlHh6KBrsoIIEiKljvnN5C7sIvW_ionftT7uBTwzypLVFuRTiWBXVUvr8ScGC4odhjSzVqg-teMqcfALBrBej96xulx-cDGK9VjjT62tBGf6xosk-AIjBgwVxSRtngNwwXxrTcbzV9wt3qT8I',
    },
    {
        'name': 'Hyundai Elantra',
        'category': 'economy',
        'price_per_day': 40,
        'description': 'Compact and comfortable ride with modern features for long-distance cruising.',
        'image_url': 'https://lh3.googleusercontent.com/aida-public/AB6AXuDOI1AXG6FNsLyLAo6MBONxDg9qd1-pyS3mKh1TFf7GookvJsVTrRENPzjxLGZrdmXWNejTo9T3Ssq73LSDu6t7u1_QcH7qYiMa1NYWv3lhVEbnrb6E6ULOioQ-r2XhP5amzwJTpuqVeAK2_ZRhnIaS2d-49tLv6ccc_6FLGIWayX2xIpEFMA33J_4Uni48wf9cUHOLRFOZwfGw2lCO_yqpfs37F4tickwVly1e5rJ1t0Cx6nMjW7IcHMXQ_jvhgcKHo6R8LJnhBU0',
    },
    {
        'name': 'BMW X5',
        'category': 'suv',
        'price_per_day': 120,
        'description': 'Luxury performance meets family utility with powerful engine options.',
        'image_url': 'https://lh3.googleusercontent.com/aida-public/AB6AXuCavq4hxkrADJQOFQRv_HMPMO_27H065CKQDkYmqCzvjrA0zUKv3tRo29fPe11QUNE5kZ6CvNG37olpBzioNTW4WLvMg826zbpzsYfDgIxuI73CRi7kF1UpdAsePYBM31tSDuD_iy_UBxb97TLX2ERELqf385nfL01JOiSD26bujmb1kllmZigeM7ImWcuFrSfic5vOBtilfz7SlFApiQwRtRDrdkqRfYSK_IF10wZRNe6tGjHVgY0W6yGAZhlwEajTIZBxy-BEh8U',
    },
    {
        'name': 'Mercedes C-Class',
        'category': 'luxury',
        'price_per_day': 150,
        'description': 'Unrivaled luxury and cutting-edge technology for the ultimate driving experience.',
        'image_url': 'https://lh3.googleusercontent.com/aida-public/AB6AXuDYey1cgi7TPcLEWAezHk43q31xWoJ2vFG7EFZIt4UK4aW-1o8C7_8y8SJp3zOBsTdM9Nra6-d-3wD9xsJlQDb0BSbNos6H3KybhRdjl0-Ca1y-W459Di03fyABRN78e-fWpvdPhdV2Xzw_BrORLq2Gv_RWlI258UW6XylWvyQtuNvqniIcwN2r81LiWsYtGc-ZsLXy3xMj2LnzRMpyXadF_GJ0uMR4ZaDfrJEaxO1L7shsWphkEOE67gJXD9jPvkP399dhBqFdzkY',
    },
    {
        'name': 'Tesla Model 3',
        'category': 'electric',
        'price_per_day': 130,
        'description': 'Fully electric performance with minimalist design and amazing acceleration.',
        'image_url': 'https://lh3.googleusercontent.com/aida-public/AB6AXuBekjWzesSF_w0SdcS00UrJsStBh3JOQ30adtAh0KQD63hLVHc6kFsWjXkX54JTGujws42h0YrqmtIFERXqldyPjZEeUnNupswlDf6McW5B8agl9g-4jDk9Xj0TTq-Rv0ikO3nKLz3KgnyYv6MMFmzPpDNMXjAEjFS5JymQHfttcILb7Ta_mFFtv_C9LyDnaBeaxuhsZ8mWIXKwsKy_v3onfnoldE9vhz4hG96v0Iwh_cvUWh9VQtNyLDwGvsbm23FL36AnDRyhx8w',
    },
]


class Command(BaseCommand):
    help = 'Add demo cars to the database'

    def handle(self, *args, **options):
        created = 0
        for data in DEMO_CARS:
            car, is_new = Car.objects.get_or_create(name=data['name'], defaults=data)
            if is_new:
                created += 1
        self.stdout.write(self.style.SUCCESS(f'Done. {created} new cars added.'))
