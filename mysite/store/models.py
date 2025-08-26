from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    ROLE_CHOICES = [
        ('студент', 'Студент'),
        ('преподаватель', 'Преподаватель'),
        ('администратор', 'Администратор'),
    ]
    full_name = models.CharField(max_length=100)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='студент')

    def __str__(self):
        return self.full_name


class Course(models.Model):
    LEVEL_CHOICES = [
        ('начальный', 'Начальный'),
        ('средний', 'Средний'),
        ('продвинутый', 'Продвинутый')
    ]

    course_name = models.CharField(max_length=100)
    description = models.TextField()
    category = models.CharField(max_length=50)
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES)
    price = models.PositiveIntegerField(null=True, blank=True)
    video = models.URLField()
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='created_courses')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.course_name


class Lesson(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='lessons')
    title = models.CharField(max_length=100)
    video_url = models.URLField()
    content = models.TextField()

    def __str__(self):
        return self.title


class Assignment(models.Model):
    LEVEL_CHOICES = [
        ('лёгкий', 'Лёгкий'),
        ('средний', 'Средний'),
        ('сложный', 'Сложный'),
    ]
    TYPE_CHOICES = [
        ('текст', 'Текст'),
        ('тест', 'Тест'),
        ('файл', 'Файл'),
    ]

    title = models.CharField(max_length=100)
    description = models.TextField()
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES)
    due_date = models.DateField()
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name='assignments')
    type = models.CharField(max_length=10, choices=TYPE_CHOICES)
    submitted_by = models.ManyToManyField(User, related_name='submitted_assignments', blank=True)

    def __str__(self):
        return self.title


class Exam(models.Model):
    title = models.CharField(max_length=100)
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='exams')
    questions = models.TextField()
    passing_score = models.PositiveIntegerField()

    def __str__(self):
        return self.title


class Certificate(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='certificates')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='certificates')
    issued_at = models.DateTimeField(auto_now_add=True)
    certificate_url = models.URLField()

    def __str__(self):
        return f'{self.student} - {self.course}'


class Review(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reviews')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='reviews')
    rating = models.IntegerField(choices=[(i, str(i)) for i in range(1, 6)])
    comment = models.TextField()

    def __str__(self):
        return f'{self.user} → {self.course}'
