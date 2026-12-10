from django.db import migrations


def add_learning_log(apps, schema_editor):
    project = apps.get_model("portfolio", "Project")
    project.objects.using(schema_editor.connection.alias).get_or_create(
        slug="learning-log",
        defaults={
            "title": "Learning Log",
            "category": "Django web app",
            "summary": "A Django web app for organizing learning topics and keeping notes over time.",
            "problem": "When learning notes are scattered across files and apps, it takes longer to find previous work or see how understanding of a topic has changed.",
            "tools": "Python, Django, Bootstrap 4, Django authentication",
            "features": "Topic-based learning notes\nUser registration and login\nLogout form in the navigation bar",
            "contribution": "Worked on the Django app and its account navigation, including placing the login and registration links together and updating the logout form.",
            "challenge": "Logging out caused an error when the navigation sent a GET request. I worked through switching it to a POST form with Django's CSRF token.",
            "lesson": "The template and authentication view need to agree on how an action is submitted. Changing a link to a form also changes how that action fits into the navigation.",
            "visual_steps": "Sign in|Open a learning topic|Record a note|Review earlier notes",
            "order": 6,
        },
    )


class Migration(migrations.Migration):
    dependencies = [("portfolio", "0002_course_projects")]
    operations = [migrations.RunPython(add_learning_log, migrations.RunPython.noop)]
