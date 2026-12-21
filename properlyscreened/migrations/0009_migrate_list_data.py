from django.db import migrations


class Migration(migrations.Migration):
    """
    Formerly copied LegacyList rows into List pages; emptied once applied everywhere.
    """

    dependencies = [
        ('properlyscreened', '0008_list_to_page'),
    ]

    operations = []
