from django.db import migrations


def add_showcase(apps, schema_editor):
    projects = apps.get_model("portfolio", "Project").objects.using(schema_editor.connection.alias)
    projects.get_or_create(
        slug="rush-the-river",
        defaults={
            "title": "Rush the River",
            "category": "Movie trailer",
            "summary": "A 40-second movie trailer that introduces Rush the River.",
            "problem": "A trailer has only a short window to establish a film’s tone and give viewers a reason to watch.",
            "features": "Short-form trailer edit\nVideo and audio combined in a single MP4",
            "contribution": "Created the trailer as a short-form media project.",
            "order": 0,
        },
    )
    projects.filter(slug="handyman-workflow").update(
        image_path="projects/n8n-workflow.webp",
        image_alt="n8n workflow with intake, fee lookups, pricing, scheduling, communication, and confirmation.",
    )
    projects.filter(slug="learning-log", github_url="").update(
        github_url="https://github.com/ashlynnet18-maker/LearningLogProject",
    )


class Migration(migrations.Migration):
    dependencies = [("portfolio", "0005_chatbot_demo_link")]
    operations = [migrations.RunPython(add_showcase, migrations.RunPython.noop)]
