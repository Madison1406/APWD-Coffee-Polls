
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone
from django.contrib.auth.models import User

from .models import Question, Choice, Comment


class CoffeePollTests(TestCase):

    def setUp(self):
        # Create a test user
        self.user = User.objects.create_user(
            username="testuser",
            password="TestPassword123!"
        )

        # Create a test question
        self.question = Question.objects.create(
            question_text="What is your favourite coffee?",
            pub_date=timezone.now()
        )

        # Create a choice for the question
        self.choice = Choice.objects.create(
            question=self.question,
            choice_text="Latte",
            votes=0
        )

    def test_homepage_loads(self):
        response = self.client.get(reverse("index"))

        self.assertEqual(response.status_code, 200)

    def test_question_page_loads(self):
        response = self.client.get(
            reverse("detail", args=[self.question.id])
        )

        self.assertEqual(response.status_code, 200)

    def test_results_page_loads(self):
        response = self.client.get(
            reverse("results", args=[self.question.id])
        )

        self.assertEqual(response.status_code, 200)

    def test_user_can_login(self):
        logged_in = self.client.login(
            username="testuser",
            password="TestPassword123!"
        )

        self.assertTrue(logged_in)

    def test_user_can_vote(self):
        self.client.login(
            username="testuser",
            password="TestPassword123!"
        )

        self.client.post(
            reverse("vote", args=[self.question.id]),
            {"choice": self.choice.id}
        )

        self.choice.refresh_from_db()

        self.assertEqual(self.choice.votes, 1)

    def test_vote_requires_login(self):
        response = self.client.post(
            reverse("vote", args=[self.question.id]),
            {"choice": self.choice.id}
        )

        self.assertEqual(response.status_code, 302)

        self.choice.refresh_from_db()
        self.assertEqual(self.choice.votes, 0)

    def test_user_can_comment(self):
        self.client.login(
            username="testuser",
            password="TestPassword123!"
        )

        self.client.post(
            reverse("add_comment", args=[self.question.id]),
            {"comment_text": "I love coffee!"}
        )

        self.assertTrue(
            Comment.objects.filter(
                question=self.question,
                author=self.user,
                comment_text="I love coffee!"
            ).exists()
        )

    def test_comment_requires_login(self):
        response = self.client.post(
            reverse("add_comment", args=[self.question.id]),
            {"comment_text": "Test comment"}
        )

        self.assertEqual(response.status_code, 302)
        self.assertEqual(Comment.objects.count(), 0)

