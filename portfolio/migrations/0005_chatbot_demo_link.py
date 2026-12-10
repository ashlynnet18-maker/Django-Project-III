from django.db import migrations


DEMO_URL = "https://www.chatbase.co/beKZEcN6cy5yJbwIxycN3/help"


def add_demo_link(apps, schema_editor):
    projects = apps.get_model("portfolio", "Project").objects.using(schema_editor.connection.alias)
    projects.filter(slug="pet-care-chatbot", demo_url="").update(demo_url=DEMO_URL)


class Migration(migrations.Migration):
    dependencies = [("portfolio", "0004_chatbot_reflection_and_classifier_results")]
    operations = [migrations.RunPython(add_demo_link, migrations.RunPython.noop)]
