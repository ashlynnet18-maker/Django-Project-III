from django.db import migrations


def add_verified_project_details(apps, schema_editor):
    projects = apps.get_model("portfolio", "Project").objects.using(schema_editor.connection.alias)
    projects.filter(slug="pet-care-chatbot").update(
        challenge="The hardest part was finding the right URL paths for the chatbot’s knowledge base. I had to include enough information to answer common pet care questions while leaving out pages and details that would distract from its purpose.",
        lesson="I learned to start with the questions customers are likely to ask and then choose source pages that directly support those answers.",
    )
    projects.filter(slug="game-rating-classifier").update(
        summary="A random forest classifier that predicted four game rating labels and correctly classified 422 of 500 test games (84.4%).",
        tools="Python, pandas, scikit-learn, Matplotlib",
        features="Random forest with 200 trees\nFour rating labels: E, ET, M, and T\nSeparate training set of 1,895 games and test set of 500 games\nPrediction and comparison CSVs plus a confusion matrix",
        contribution="Trained the classifier on game attributes, kept titles for the output CSV, mapped numeric predictions to rating labels, and evaluated the results on the separate test set.",
        challenge="The most common error was predicting T for M-rated games. The model did this for 34 of the 90 M-rated games in the test set.",
        lesson="The model reached 84.4% overall accuracy and correctly identified 56 of 90 M-rated games. Reviewing the confusion matrix helped me identify where the model needed improvement.",
        image_path="projects/game-confusion-matrix.webp",
        image_alt="Confusion matrix for four game ratings. The model correctly classified 422 of 500 games. Its most common error was classifying 34 M-rated games as T.",
        visual_steps="Labeled game data|Train random forest|Evaluate on test data|Predict E, ET, M, or T",
    )


class Migration(migrations.Migration):
    dependencies = [("portfolio", "0003_learning_log")]
    operations = [migrations.RunPython(add_verified_project_details, migrations.RunPython.noop)]
