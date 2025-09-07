from django.contrib.auth.models import User
from django.db import models
from django.utils.timezone import now

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.username



class StressQuestion(models.Model):
    question_text = models.TextField()
    option_1 = models.CharField(max_length=255)
    option_1_score = models.IntegerField()
    option_2 = models.CharField(max_length=255)
    option_2_score = models.IntegerField()
    option_3 = models.CharField(max_length=255)
    option_3_score = models.IntegerField()
    option_4 = models.CharField(max_length=255)
    option_4_score = models.IntegerField()

    def __str__(self):
        return self.question_text
    
    
class StressResponse(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    question = models.ForeignKey(StressQuestion, on_delete=models.CASCADE)
    selected_option = models.CharField(max_length=255)
    score = models.IntegerField()

    def __str__(self):
        return f"{self.user.username} - {self.question.question_text} - {self.selected_option}"
    







# class StudyPlan(models.Model):
#     name = models.CharField(max_length=255)

# class Subject(models.Model):
#     study_plan = models.ForeignKey(StudyPlan, on_delete=models.CASCADE, related_name="subjects")
#     name = models.CharField(max_length=255)

# class Chapter(models.Model):
#     subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name="chapters")
#     name = models.CharField(max_length=255)

# class Assignment(models.Model):
#     chapter = models.ForeignKey(Chapter, on_delete=models.CASCADE, related_name="assignments")
#     description = models.TextField()
#     deadline = models.DateField(null=True, blank=True)  # Added deadline field
#     is_done = models.BooleanField(default=False)






# class StudyPlan(models.Model):
#     user = models.ForeignKey(User, on_delete=models.CASCADE,null=True)  # Link to user
#     name = models.CharField(max_length=255)  # Study Plan Name
#     created_at = models.DateTimeField(default=now)  # Timestamp

#     def __str__(self):
#         return self.name

from django.utils import timezone

class StudyPlan(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE,null=True)  # Store for logged-in user
    plan_name = models.CharField(max_length=255)
    data = models.JSONField()  # Store subjects, chapters, assignments with dates
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.user.username} - {self.plan_name}"




class StudyItem(models.Model):
    CATEGORY_CHOICES = [
        ("Subject", "Subject"),
        ("Assignment", "Assignment"),
        ("Chapter", "Chapter"),
    ]

    study_plan = models.ForeignKey(StudyPlan, on_delete=models.CASCADE, related_name="study_items")
    title = models.CharField(max_length=255)  # Name of the item
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)  # Subject/Assignment/Chapter
    allocated_day = models.IntegerField()  # Day of the month (1-31)
    is_completed = models.BooleanField(default=False)
    reminder_sent = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.category}: {self.title} (Day {self.allocated_day})"


class Feedback(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    rating = models.IntegerField(choices=[(i, i) for i in range(1, 6)], null=True, blank=True)

    def __str__(self):
        return f"Feedback from {self.user.username if self.user else 'Anonymous'}"