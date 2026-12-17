from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("portfolio", "0001_initial")]
    operations = [
        migrations.CreateModel(
            name="SiteProfile",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(default="Mazhar Alam", max_length=120)),
                ("role", models.CharField(default="Full Stack Developer", max_length=160)),
                ("headline", models.CharField(blank=True, default="Building thoughtful digital experiences.", max_length=220)),
                ("bio", models.TextField(blank=True)),
                ("email", models.EmailField(blank=True, max_length=254)),
                ("location", models.CharField(blank=True, default="Lucknow, India · Remote friendly", max_length=160)),
                ("hero_image", models.ImageField(blank=True, null=True, upload_to="profile/")),
                ("about_image", models.ImageField(blank=True, null=True, upload_to="profile/")),
                ("updated_at", models.DateTimeField(auto_now=True)),
            ],
            options={"verbose_name": "Site profile", "verbose_name_plural": "Site profile"},
        ),
    ]
