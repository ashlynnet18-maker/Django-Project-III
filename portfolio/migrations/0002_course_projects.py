from django.db import migrations

# Course titles and documented project work. Fill in missing firsthand details before submission.
PROJECTS = [
    dict(slug="pet-care-chatbot", title="Pet Care Chatbot", category="Conversational AI",
         summary="A Chatbase chatbot for a pet care business that helps customers find answers to common questions.",
         problem="Customers often need basic information before deciding whether to contact a pet care business.",
         tools="Chatbase", features="Customer-facing chat interface\nQuestion-and-answer support for a pet care business",
         contribution="Built the chatbot in Chatbase for a pet care business scenario.",
         visual_steps="Customer question|Chatbase chatbot|Customer-facing answer"),
    dict(slug="handyman-workflow", title="Handyman Service Automation", category="Workflow automation",
         summary="An n8n workflow that takes a handyman request from Google Forms through pricing, scheduling, and email.",
         problem="Handyman businesses can lose time moving customer requests between intake, estimates, scheduling, and follow-up.",
         tools="n8n, Google Forms, Google Sheets, Gmail",
         features="Intake agent processes service requests\nPricing agent applies service, ZIP code, and urgency rules\nScheduling and communication agents prepare the response\nGmail sends the result to the customer",
         contribution="Built and tested the multi-agent workflow, including intake through the final email.",
         challenge="The workflow initially used a default email address. I switched the Gmail recipient to the email from the form and verified delivery in a test run.",
         lesson="A workflow can run successfully and still produce the wrong business outcome. Testing the actual inbox exposed a field-mapping problem that a green execution status alone would miss.",
         visual_steps="Request form|Intake|Pricing|Scheduling|Customer email"),
    dict(slug="langchain-agent", title="LangChain Agent", category="AI agents",
         summary="A Python command-line assistant that uses LangChain and GPT-4.1 mini to answer questions and carry context across follow-ups.",
         problem="A user asking a follow-up should be able to refer to an earlier answer without repeating the entire conversation.",
         tools="Python, LangChain, OpenAI GPT-4.1 mini, python-dotenv",
         features="Single-prompt demo explains machine learning for a college student\nInteractive mode accepts multiple turns and exits on bye or exit\nAn in-memory history passes prior user and assistant messages into each new request",
         contribution="Developed a single-prompt example and an interactive version that tracks conversation history. Used a separate script to list models accessible through the API.",
         challenge="To support follow-up questions, the interactive version needed to pass earlier user and assistant messages along with each new prompt.",
         lesson="Conversation history is part of the input to the model. Passing earlier turns gives the assistant context during the current session.",
         visual_steps="User enters a question|Python adds chat history|LangChain calls GPT-4.1 mini|Answer is printed and stored"),
    dict(slug="game-rating-classifier", title="Game Rating Classifier", category="Machine learning",
         summary="A scikit-learn project that predicts whether a game belongs to the E or ET rating label in the course dataset.",
         problem="Given labeled examples, the project explores whether a classifier can assign a rating label to a new game.",
         tools="Python, pandas, scikit-learn",
         features="Separate training and test datasets\nComparison of k-nearest neighbors and decision trees\nAccuracy and confusion-matrix evaluation\nGame-by-game rating predictions",
         contribution="Prepared the project in Python and worked through training, evaluation, and game-level prediction output.",
         challenge="Choosing between two classifiers required comparing them using the same test data and checking which labels they confused.",
         lesson="Accuracy gives an overall score. A confusion matrix shows which labels account for the errors.",
         visual_steps="Labeled game data|Train classifiers|Evaluate on test data|Predict E or ET"),
    dict(slug="waco-pickleball", title="Waco Pickleball", category="Django web app",
         summary="A Django app for a pickleball event with separate access for organizers, players, and spectators.",
         problem="A pickleball event needs a way to give each audience the right level of access.",
         tools="Python, Django, Git, Render",
         features="Django login for organizers\nSeparate player and spectator codes\nHosted web app on Render",
         contribution="Built the Django site and deployed it to Render.",
         challenge="The organizer page used Django login, which raised a practical demo question about how an evaluator could see that role.",
         lesson="An event app needs a clear access path for each audience. The demo also needs its own plan for showing protected organizer features.",
         visual_steps="Event site|Organizer login or audience code|Role-specific page",
         demo_url="https://waco-pickleball-2he2.onrender.com/"),
]

def seed(apps, schema_editor):
    project_model = apps.get_model("portfolio", "Project")
    for order, project in enumerate(PROJECTS, start=1):
        project_model.objects.get_or_create(slug=project["slug"], defaults={**project, "order": order})

class Migration(migrations.Migration):
    dependencies = [("portfolio", "0001_initial")]
    operations = [migrations.RunPython(seed, migrations.RunPython.noop)]
