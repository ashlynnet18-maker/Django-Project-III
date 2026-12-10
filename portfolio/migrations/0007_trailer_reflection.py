from django.db import migrations


def add_trailer_reflection(apps, schema_editor):
    projects = apps.get_model("portfolio", "Project").objects.using(schema_editor.connection.alias)
    projects.filter(slug="rush-the-river").update(
        tools="Generative AI image tools, prompt writing, and video editing",
        contribution="Worked with my team on the trailer and revised prompts for the film’s poster and modern college scene.",
        challenge="Early outputs missed details essential to our story. The poster used a different title and a modern rowing setting, and the college scene showed Greek letters our team doesn’t use.",
        lesson="We learned to name the exact changes we wanted. Specifying ancient Rome, Roman warriors, the film title, and the team name gave the AI clearer direction.",
    )


class Migration(migrations.Migration):
    dependencies = [("portfolio", "0006_portfolio_media")]
    operations = [migrations.RunPython(add_trailer_reflection, migrations.RunPython.noop)]
