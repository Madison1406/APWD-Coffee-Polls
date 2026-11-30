from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import F
from django.views.decorators.http import require_POST
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required

from .models import Question, Choice
from .forms import RegisterForm, CommentForm

def index(request):
    latest_questions = Question.objects.order_by("-pub_date")

    questions = list(latest_questions)

    for question in questions:
        if question.question_text == "What is your favourite coffee?":
            questions.remove(question)
            questions.insert(0, question)
            break

    context = {
        "latest_questions": questions
    }

    return render(request, "polls/index.html", context)



def detail(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    comments = question.comment_set.order_by("-created_at")

    return render(request, "polls/detail.html", {
        "question": question,
        "comments": comments,
        "comment_form": CommentForm()
    })


@login_required(login_url="login")
@require_POST
def vote(request, question_id):
    question = get_object_or_404(Question, pk=question_id)

    choice_id = request.POST.get("choice")

    if not choice_id:
        comments = question.comment_set.order_by("-created_at")

        return render(request, "polls/detail.html", {
            "question": question,
            "comments": comments,
            "comment_form": CommentForm(),
            "error_message": "Please select an option."
        })

    choice = get_object_or_404(
        Choice,
        pk=choice_id,
        question=question
    )

    Choice.objects.filter(pk=choice.pk).update(
        votes=F("votes") + 1
    )

    return redirect("results", question_id=question.id)


def results(request, question_id):
    question = get_object_or_404(Question, pk=question_id)

    return render(request, "polls/results.html", {
        "question": question
    })


def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("index")
    else:
        form = RegisterForm()

    return render(request, "polls/register.html", {
        "form": form
    })


@login_required(login_url="login")
@require_POST
def add_comment(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    form = CommentForm(request.POST)

    if form.is_valid():
        comment = form.save(commit=False)
        comment.question = question
        comment.author = request.user
        comment.save()

        return redirect("detail", question_id=question.id)

    comments = question.comment_set.order_by("-created_at")

    return render(request, "polls/detail.html", {
        "question": question,
        "comments": comments,
        "comment_form": form
    })
