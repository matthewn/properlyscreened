from datetime import UTC, datetime, time

from django.db import migrations
from django.utils import timezone


def to_local_midnight(apps, schema_editor):
    """
    Move former DateField values (read back as UTC midnight) to local midnight.
    """
    ReviewPage = apps.get_model('properlyscreened', 'ReviewPage')
    tz = timezone.get_default_timezone()
    for pk, dt in ReviewPage.objects.values_list('pk', 'date_screened'):
        day = dt.astimezone(UTC).date()
        local = timezone.make_aware(datetime.combine(day, time.min), tz)
        ReviewPage.objects.filter(pk=pk).update(date_screened=local)


class Migration(migrations.Migration):

    dependencies = [
        ('properlyscreened', '0061_alter_reviewpage_date_screened'),
    ]

    operations = [
        migrations.RunPython(to_local_midnight, migrations.RunPython.noop),
    ]
