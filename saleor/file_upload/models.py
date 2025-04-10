from django.db import models


class FileStorage(models.Model):
    name = models.CharField(max_length=255, null=False)
    file_extension = models.CharField(max_length=10, null=False)
    file_type = models.CharField(max_length=10, null=True)
    cloudinary_url = models.CharField(max_length=1000, null=False)
    file_size = models.BigIntegerField(null=False)
    metadata = models.JSONField(null=True)
    created_at = models.DateTimeField(auto_now_add=True, null=False)
    updated_at = models.DateTimeField(auto_now=True, null=False)
    status = models.IntegerField(default=1, null=False)

    class Meta:
        db_table = "file_storage_filestorage"
        indexes = [
            models.Index(fields=["name"], name="idx_file_storage_name"),
            models.Index(fields=["file_type"], name="idx_file_storage_file_type"),
        ]
