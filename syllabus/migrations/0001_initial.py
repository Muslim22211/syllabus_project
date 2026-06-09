from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name='Syllabus',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('subject', models.CharField(max_length=255, verbose_name='Номи фан')),
                ('code', models.CharField(blank=True, max_length=80, verbose_name='Рамзи фан')),
                ('faculty', models.CharField(blank=True, max_length=255, verbose_name='Факултет')),
                ('department', models.CharField(blank=True, max_length=255, verbose_name='Кафедра')),
                ('teacher', models.CharField(blank=True, max_length=255, verbose_name='Омӯзгор')),
                ('phone', models.CharField(blank=True, max_length=80, verbose_name='Телефон')),
                ('credits', models.PositiveSmallIntegerField(blank=True, null=True, verbose_name='Кредит')),
                ('semester', models.CharField(blank=True, max_length=80, verbose_name='Семестр')),
                ('goal', models.TextField(blank=True, verbose_name='Мақсад ва вазифаҳо')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
            ],
            options={
                'verbose_name': 'Силлабус',
                'verbose_name_plural': 'Силлабусҳо',
                'ordering': ['-updated_at'],
            },
        ),
        migrations.CreateModel(
            name='Topic',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('number', models.PositiveSmallIntegerField(verbose_name='№')),
                ('title', models.CharField(max_length=255, verbose_name='Мавзӯъ')),
                ('hours', models.DecimalField(decimal_places=1, default=1, max_digits=4, verbose_name='Соат')),
                ('description', models.TextField(blank=True, verbose_name='Тавсиф')),
                ('questions', models.TextField(blank=True, verbose_name='Саволҳои санҷишӣ')),
                ('syllabus', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='topics', to='syllabus.syllabus')),
            ],
            options={
                'verbose_name': 'Мавзӯъ',
                'verbose_name_plural': 'Мавзӯъҳо',
                'ordering': ['number'],
            },
        ),
    ]
