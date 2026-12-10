from django.db import models

NULLABLE = {'blank' : True, 'null' : True}

class Course(models.Model):
    title = models.CharField(max_length=150)
    preview = models.ImageField(upload_to='course_preview', **NULLABLE)
    description = models.TextField()


class Lesson(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField()
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='lessons')
    preview = models.ImageField(upload_to='lesson_preview', **NULLABLE)
    video_url = models.URLField()