from django.core.management.base import BaseCommand

from syllabus.models import Syllabus, Topic


class Command(BaseCommand):
    help = 'Creates the initial syllabus and topics from the provided Word document.'

    def handle(self, *args, **options):
        syllabus, created = Syllabus.objects.get_or_create(
            subject='Асосҳои системаҳои автоматонидашудаи коркарди иттилоот',
            defaults={
                'department': 'САИ',
                'teacher': 'Умарализода Р.Ш.',
                'phone': '904-57-5306',
                'goal': 'Донишҷӯён бо принсипҳои сохтан ва тарзи фаъолияти системаҳои автоматонидашудаи коркарди иттилоот шинос мешаванд.',
            },
        )

        topics = [
            'Муқаддимаи асосҳои САКИ',
            'Мафҳумҳои асосӣ. Ҳадаф ва вазифаҳои фан',
            'Система. Мафҳумҳо ва таърифҳои асосӣ',
            'Системаи идоракунӣ',
            'Истеҳсолоти муосир ва вазифаҳои идоракунии он',
            'Вазифаҳои идоракунии корхонаи истеҳсолӣ',
            'Системаҳои автоматонидашудаи коркарди маълумот ва идоракунӣ',
            'Зерсистемаҳои таъминкунандаи системаи идоракунӣ',
            'Таъминоти иттилоотӣ',
            'Таъминоти барномавӣ',
            'Таъминоти техникӣ',
            'Методологияи сохтани системаҳои автоматонидашуда',
            'Классификатсияи системаҳои автоматонидашуда',
            'Принсипҳои асосии сохтани системаҳои автоматонидашуда',
            'Моделҳо ва равандҳои қабули қарор дар САКИ',
            'Навъҳои идоракунии автоматонидашуда',
            'Системаҳои автоматонидашудаи идоракунии корхона',
            'Марҳилаҳои таҳияи системаҳои автоматонидашуда',
        ]

        for number, title in enumerate(topics, start=1):
            Topic.objects.get_or_create(
                syllabus=syllabus,
                number=number,
                defaults={'title': title, 'hours': 1},
            )

        status = 'created' if created else 'updated'
        self.stdout.write(self.style.SUCCESS(f'Initial syllabus {status}.'))
