from django.db import migrations


def add_agent_demos(apps, schema_editor):
    projects = apps.get_model("portfolio", "Project").objects.using(schema_editor.connection.alias)
    projects.filter(slug="langchain-agent").update(
        image_path="projects/langchain-chat.webp",
        image_alt="Terminal demonstration of the LangChain assistant explaining machine learning and responding to a second message.",
    )
    projects.get_or_create(
        slug="job-search-agent",
        defaults={
            "title": "Job Search Agent (n8n)",
            "category": "Workflow automation",
            "summary": "An n8n workflow that collects job listings and writes the results to Google Sheets.",
            "problem": "Reviewing openings across listings takes time when details such as company, location, and pay are scattered.",
            "tools": "n8n, Google Sheets",
            "features": "Automated workflow execution\nSpreadsheet output with company, location, and available salary information",
            "contribution": "Built the workflow for the n8n Job Search Agent assignment and recorded a run that populated the results sheet.",
            "challenge": "The workflow had to map listing details into spreadsheet columns that could be reviewed across multiple jobs.",
            "lesson": "Checking the populated spreadsheet showed whether the workflow carried the relevant listing details through to the final output.",
            "order": 7,
        },
    )


class Migration(migrations.Migration):
    dependencies = [("portfolio", "0007_trailer_reflection")]
    operations = [migrations.RunPython(add_agent_demos, migrations.RunPython.noop)]
