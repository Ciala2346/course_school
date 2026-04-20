from django.db import models
from django.core.exceptions import ValidationError

class Category(models.Model):
    name = models.CharField('Название категории', max_length=100)
    slug = models.SlugField('Слаг', max_length=100, unique=True, blank=True)

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'
        ordering = ['name']

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            from django.utils.text import slugify
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class Teacher(models.Model):
    name = models.CharField('Имя преподавателя', max_length=100)
    bio = models.TextField('Биография', blank=True)
    email = models.EmailField('Email', blank=True)

    class Meta:
        verbose_name = 'Преподаватель'
        verbose_name_plural = 'Преподаватели'
        ordering = ['name']

    def __str__(self):
        return self.name


class Course(models.Model):
    title = models.CharField('Название курса', max_length=200)
    slug = models.SlugField('Слаг', max_length=200, unique=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='courses', verbose_name='Категория')
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE, related_name='courses', verbose_name='Преподаватель')
    description = models.TextField('Описание')
    start_date = models.DateField('Дата начала')
    end_date = models.DateField('Дата окончания')
    max_students = models.PositiveIntegerField('Максимальное количество мест', default=10)

    class Meta:
        verbose_name = 'Курс'
        verbose_name_plural = 'Курсы'
        ordering = ['start_date']

    def __str__(self):
        return self.title

    def clean(self):
        if self.start_date and self.end_date and self.end_date < self.start_date:
            raise ValidationError({'end_date': 'Дата окончания не может быть раньше даты начала.'})

    def save(self, *args, **kwargs):
        if not self.slug:
            from django.utils.text import slugify
            self.slug = slugify(self.title)
        self.clean()
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        from django.urls import reverse
        return reverse('courses:course_detail', args=[self.slug])
    @property
    def available_seats(self):
        return self.max_students - self.enrollments.count()

    @property
    def is_full(self):
        return self.available_seats <= 0


class Enrollment(models.Model):
    STATUS_CHOICES = [
        ('new', 'Новая'),
        ('confirmed', 'Подтверждена'),
        ('rejected', 'Отклонена'),
    ]

    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='enrollments', verbose_name='Курс')
    user_name = models.CharField('Имя пользователя', max_length=100)
    user_email = models.EmailField('Email пользователя')
    status = models.CharField('Статус', max_length=20, choices=STATUS_CHOICES, default='new')
    created_at = models.DateTimeField('Дата создания', auto_now_add=True)

    class Meta:
        verbose_name = 'Заявка'
        verbose_name_plural = 'Заявки'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user_name} - {self.course.title} ({self.get_status_display()})"