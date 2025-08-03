from django.db import models

class Intern(models.Model):
    name = models.CharField(max_length=100)
    referral_code = models.CharField(max_length=100)
    total_donations = models.IntegerField()

    def __str__(self):
        return self.name
