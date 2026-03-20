from django.db import models


class JobPosting(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    company = models.CharField(max_length=200)
    salary = models.DecimalField(decimal_places=3, max_digits=7)
    posted_date = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.title}| {self.company}| {self.is_active}"
