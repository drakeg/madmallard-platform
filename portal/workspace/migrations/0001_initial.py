from django.db import migrations, models
import django.core.validators

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [migrations.CreateModel(name="Branding", fields=[
        ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
        ("name", models.CharField(default="Business Workspace", max_length=100)),
        ("color", models.CharField(default="#155e75", max_length=7, validators=[django.core.validators.RegexValidator(r"^#[0-9a-fA-F]{6}$")])),
    ])]
