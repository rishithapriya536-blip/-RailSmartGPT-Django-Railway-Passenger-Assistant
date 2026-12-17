# Legacy schema from the first RailSmartGPT prototype. Use --fake-initial
# when upgrading a database where these three tables already exist.
import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = [migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations = [
        migrations.CreateModel(name='ChatMessage', fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('question', models.TextField()), ('answer', models.TextField()), ('created_at', models.DateTimeField(auto_now_add=True)), ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL))], options={'ordering': ['-created_at']}),
        migrations.CreateModel(name='BookingRequest', fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('passenger_name', models.CharField(max_length=120)), ('source', models.CharField(max_length=120)), ('destination', models.CharField(max_length=120)), ('journey_date', models.DateField()), ('passengers', models.PositiveSmallIntegerField(default=1)), ('train_preference', models.CharField(blank=True, max_length=120)), ('status', models.CharField(choices=[('received', 'Received'), ('contacted', 'Contacted'), ('closed', 'Closed')], default='received', max_length=20)), ('created_at', models.DateTimeField(auto_now_add=True)), ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL))], options={'ordering': ['-created_at']}),
        migrations.CreateModel(name='PassengerEnquiry', fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('subject', models.CharField(max_length=160)), ('message', models.TextField()), ('created_at', models.DateTimeField(auto_now_add=True)), ('resolved', models.BooleanField(default=False)), ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL))], options={'ordering': ['-created_at']}),
    ]
