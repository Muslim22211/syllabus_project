from django.db import models
from django.urls import reverse


class Syllabus(models.Model):
    subject = models.CharField('Номи фан', max_length=255)
    code = models.CharField('Рамзи фан', max_length=80, blank=True)
    faculty = models.CharField('Факултет', max_length=255, blank=True)
    department = models.CharField('Кафедра', max_length=255, blank=True)
    teacher = models.CharField('Омӯзгор', max_length=255, blank=True)
    phone = models.CharField('Телефон', max_length=80, blank=True)
    credits = models.PositiveSmallIntegerField('Кредит', null=True, blank=True)
    semester = models.CharField('Семестр', max_length=80, blank=True)
    goal = models.TextField('Мақсад ва вазифаҳо', blank=True)
    learning_outcomes = models.TextField('Натиҷаҳои омӯзиш', blank=True)
    assessment = models.TextField('Тартиби баҳогузорӣ', blank=True)
    literature = models.TextField('Адабиёт', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-updated_at']
        verbose_name = 'Силлабус'
        verbose_name_plural = 'Силлабусҳо'

    def __str__(self):
        return self.subject

    def get_absolute_url(self):
        return reverse('syllabus:detail', kwargs={'pk': self.pk})


class Topic(models.Model):
    syllabus = models.ForeignKey(Syllabus, on_delete=models.CASCADE, related_name='topics')
    number = models.PositiveSmallIntegerField('№')
    title = models.CharField('Мавзӯъ', max_length=255)
    hours = models.DecimalField('Соат', max_digits=4, decimal_places=1, default=1)
    description = models.TextField('Тавсиф', blank=True)
    questions = models.TextField('Саволҳои санҷишӣ', blank=True)

    class Meta:
        ordering = ['number']
        verbose_name = 'Мавзӯъ'
        verbose_name_plural = 'Мавзӯъҳо'

    def __str__(self):
        return f'{self.number}. {self.title}'
