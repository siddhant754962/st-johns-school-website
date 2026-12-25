
from pathlib import Path
from django.core.files.base import ContentFile
from core.models import Notice

BASE_DIR = Path.cwd()

files_to_upload = [
    {
        "model": Notice,
        "record_id": 1,
        "field": "image",
    },
    {
        "model": Notice,
        "record_id": 2,
        "field": "image",
    },
    {
        "model": Notice,
        "record_id": 2,
        "field": "pdf_file",
    },
]

for item in files_to_upload:
    obj = item["model"].objects.get(id=item["record_id"])
    field_name = item["field"]
    field = getattr(obj, field_name)

    if not field.name:
        print(f"SKIPPED: {obj.title} - empty field")
        continue

    local_path = BASE_DIR / "media" / field.name

    if not local_path.exists():
        print(f"MISSING: {local_path}")
        continue

    storage = field.storage
    old_name = field.name

    if storage.exists(old_name):
        print(f"ALREADY EXISTS: {old_name}")
        continue

    with open(local_path, "rb") as file:
        new_name = storage.save(
            old_name,
            ContentFile(file.read())
        )

    setattr(obj, field_name, new_name)
    obj.save(update_fields=[field_name])

    print(f"UPLOADED: {old_name} -> {new_name}")

print("MEDIA MIGRATION FINISHED")
