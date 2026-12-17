from django.db import migrations, models
import django.utils.timezone

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(name='Project', fields=[
            ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
            ('title', models.CharField(max_length=160)),
            ('slug', models.SlugField(blank=True, unique=True)),
            ('category', models.CharField(blank=True, max_length=120)),
            ('description', models.TextField()),
            ('cover_image', models.ImageField(blank=True, null=True, upload_to='projects/')),
            ('live_url', models.URLField(blank=True)),
            ('github_url', models.URLField(blank=True)),
            ('technologies', models.JSONField(blank=True, default=list)),
            ('featured', models.BooleanField(default=False)),
            ('published', models.BooleanField(default=True)),
            ('display_order', models.PositiveIntegerField(default=0)),
            ('created_at', models.DateTimeField(auto_now_add=True)),
            ('updated_at', models.DateTimeField(auto_now=True)),
        ], options={'ordering':['display_order','-created_at']}),
        migrations.CreateModel(name='ContactMessage', fields=[
            ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
            ('name', models.CharField(max_length=120)),
            ('email', models.EmailField(max_length=254)),
            ('subject', models.CharField(blank=True, max_length=180)),
            ('message', models.TextField()),
            ('created_at', models.DateTimeField(auto_now_add=True)),
            ('is_read', models.BooleanField(default=False)),
        ], options={'ordering':['-created_at']}),
    ]
