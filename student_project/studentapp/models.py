from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    roll_number = models.CharField(max_length=20, unique=True)
    department = models.CharField(max_length=50)

    course = models.CharField(max_length=100, default="Not Assigned")

    practical_mark = models.IntegerField(default=0)  # out of 40
    online_exam_mark = models.IntegerField(default=0)  # out of 60

    total_mark = models.IntegerField(blank=True, null=True)

    # FIXED: Added default so old rows don't break
    staff_name = models.CharField(max_length=100, default="Unknown")

    def save(self, *args, **kwargs):
        self.total_mark = (self.practical_mark or 0) + (self.online_exam_mark or 0)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name
