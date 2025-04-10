from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name='FileStorage',
            fields=[
                ('id', models.AutoField(primary_key=True, serialize=False)),
                ('name', models.CharField(max_length=255)),
                ('file_extension', models.CharField(max_length=10)),
                ('file_type', models.CharField(max_length=10, null=True)),
                ('cloudinary_url', models.CharField(max_length=1000)),
                ('file_size', models.BigIntegerField()),
                ('metadata', models.JSONField(null=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('status', models.IntegerField(default=1)),
            ],
            options={
                'db_table': 'file_storage_filestorage',
            },
        ),
        migrations.AddIndex(
            model_name='filestorage',
            index=models.Index(fields=['name'], name='idx_file_storage_name'),
        ),
        migrations.AddIndex(
            model_name='filestorage',
            index=models.Index(fields=['file_type'], name='idx_file_storage_file_type'),
        ),
    ]
