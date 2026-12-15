from django.db import models
from django.core.validators import RegexValidator

class Branding(models.Model):
    name = models.CharField(max_length=100, default="Business Workspace")
    color = models.CharField(max_length=7, default="#155e75", validators=[RegexValidator(r"^#[0-9a-fA-F]{6}$")])
    def __str__(self):
        return self.name
