from django.db import migrations


def order_projects(apps, schema_editor):
    projects = apps.get_model("portfolio", "Project").objects.using(schema_editor.connection.alias)
    slugs = [
        "pet-care-chatbot",
        "rush-the-river",
        "job-search-agent",
        "handyman-workflow",
        "langchain-agent",
        "game-rating-classifier",
        "learning-log",
        "waco-pickleball",
    ]
    for position, slug in enumerate(slugs, start=1):
        projects.filter(slug=slug).update(order=position)


class Migration(migrations.Migration):
    dependencies = [("portfolio", "0008_job_search_demo")]
    operations = [migrations.RunPython(order_projects, migrations.RunPython.noop)]
