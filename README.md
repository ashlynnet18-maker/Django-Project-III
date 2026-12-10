# Ashlynn Thomson | AI Portfolio

A Django portfolio for Baylor University's AI: Principles and Applications final project. It includes Home, About, Projects, eight project details, Skills, Résumé, and Contact. The professor can view all portfolio pages without signing in. Django Admin requires authentication.

## Run locally on a Mac

Open the extracted AI_Portfolio folder in VS Code and run these commands from the integrated terminal.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/. Migrations create the project table and load eight entries on a fresh database.

## Finish the portfolio content

- In `portfolio/migrations/0002_course_projects.py`, you can edit the original project details. The chatbot reflection and verified classifier results are in `0004_chatbot_reflection_and_classifier_results.py`.
- To preview edits to the seed file in a database you already migrated, stop the server, move the local `db.sqlite3` to a backup name, then rerun `python manage.py migrate`. This gives the preview a fresh database. Keep any local admin edits by copying them into the source before starting a fresh database.
- Add screenshots to `portfolio/static/projects/`. Set each record's `image_path` to a relative path such as `projects/handyman.png` and describe the screenshot in `image_alt`. The existing project diagrams are usable visuals. Screenshots can show your actual work.
- Add a project repository or demo URL using `github_url` or `demo_url` when one exists. Learning Log content is stored in `portfolio/migrations/0003_learning_log.py`. Review screenshots and PDFs for private information before publishing them.
- Your public email is set in `portfolio/profile.py`. You can also add a LinkedIn URL. To offer a PDF résumé, place the PDF in `portfolio/static/` and set `RESUME_PATH` to its filename.
- To explore the admin locally, run `python manage.py createsuperuser`, then visit `/admin/`. The free Render service rebuilds its database from committed project content. Keep lasting content updates in source control.

## Deploy and submit

The written brief lists Google AI Studio Media and Campus SkillSwap. Those projects were skipped in class. This portfolio includes Waco Pickleball and Learning Log as Django projects. Confirm the expected project list with your professor before submitting.

1. Create a new GitHub repository and commit the files **inside** this folder at the repository root. In particular, `manage.py`, `requirements.txt`, and `render.yaml` should be visible at the top level.
2. In Render, create a Blueprint, connect that repository, and apply it. The included blueprint configures the build commands and generates the Django secret key. See https://render.com/docs/deploy-django.
3. Open the resulting Render URL in a private window. Check that all eight project pages are accessible and that your screenshots, résumé and contact links work.
4. Submit the GitHub repository URL and the live Render URL.

## Mock interview

Open with the homepage and explain why you chose these projects. For each project, describe the business problem, your contribution, one challenge, how you addressed it, and what you learned. For the n8n workflow, use the Gmail recipient mapping as your debugging example. For the game classifier, use the confusion matrix to explain why you checked both accuracy and the types of mistakes.
