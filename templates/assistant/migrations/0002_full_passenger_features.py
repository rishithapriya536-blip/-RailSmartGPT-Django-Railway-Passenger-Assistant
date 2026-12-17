import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models

class Migration(migrations.Migration):
    dependencies = [('assistant', '0001_initial')]
    operations = [
        migrations.CreateModel(name='Train', fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('number', models.CharField(max_length=10, unique=True)), ('name', models.CharField(max_length=150)), ('source', models.CharField(db_index=True, max_length=120)), ('destination', models.CharField(db_index=True, max_length=120)), ('departure', models.CharField(max_length=20)), ('arrival', models.CharField(max_length=30)), ('running_days', models.CharField(default='Daily', max_length=80)), ('classes', models.CharField(default='SL, 3A, 2A', max_length=100)), ('duration', models.CharField(blank=True, max_length=40)), ('fare_from', models.PositiveIntegerField(default=0)), ('is_active', models.BooleanField(default=True)), ('is_demo', models.BooleanField(default=True))]),
        migrations.AddField(model_name='bookingrequest', name='contact_number', field=models.CharField(blank=True, max_length=20)),
        migrations.AddField(model_name='bookingrequest', name='notes', field=models.TextField(blank=True)),
        migrations.AlterField(model_name='bookingrequest', name='status', field=models.CharField(choices=[('received', 'Received'), ('reviewing', 'Reviewing'), ('contacted', 'Contacted'), ('closed', 'Closed')], default='received', max_length=20)),
        migrations.AddField(model_name='passengerenquiry', name='status', field=models.CharField(choices=[('open', 'Open'), ('in_progress', 'In progress'), ('resolved', 'Resolved')], default='open', max_length=20)),
        migrations.AddField(model_name='passengerenquiry', name='admin_response', field=models.TextField(blank=True)),
    ]
