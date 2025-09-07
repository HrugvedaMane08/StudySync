

# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404

from .forms import SignupForm

from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .models import StudyPlan
from django.http import JsonResponse
from .models import StressQuestion, StressResponse
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST

def homepage_view(request):
    return render(request, 'homepage.html')


from django.contrib.auth.models import User
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required



# Signup View
def signup_view(request):
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        email = request.POST.get("email", "").strip()
        password = request.POST.get("password", "")

        if not username or not email or not password:
            messages.error(request, "All fields are required!")
            return redirect("signup")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken!")
            return redirect("signup")

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email is already registered!")
            return redirect("signup")

        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()
        messages.success(request, "Account created successfully! Please log in.")
        return redirect("login")

    return render(request, "accounts/signup.html")

# Login View
def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('dashboard')  # Redirect to homepage after login
        else:
            messages.error(request, "Invalid username or password.")
            return redirect('login')

    return render(request, 'accounts/login.html')

# Logout View
def logout_view(request):
    logout(request)
    return redirect('login')



@login_required
def dashboard(request):
    return render(request, 'dashboard.html')


def manage_time(request):
    return render(request, 'studyplanner/manage_time.html')



@login_required
def stress_manager(request):
    return render(request, 'studyplanner/stress_manager.html')

@login_required
def get_question(request, question_id):
    try:
        question = StressQuestion.objects.get(id=question_id)
        data = {
            "id": question.id,
            "question": question.question_text,
            "options": {
                question.option_1: question.option_1_score,
                question.option_2: question.option_2_score,
                question.option_3: question.option_3_score,
                question.option_4: question.option_4_score,
            }
        }
        return JsonResponse(data)
    except StressQuestion.DoesNotExist:
        return JsonResponse({"error": "Invalid question ID"}, status=400)

@login_required
def submit_stress_test(request):
    if request.method == "POST":
        data = json.loads(request.body)
        total_score = sum(data["scores"])
        
        if total_score <= 5:
            stress_level = "Low Stress - Keep it up!"
        elif total_score <= 10:
            stress_level = "Moderate Stress - Take short breaks!"
        else:
            stress_level = "High Stress - Try relaxation techniques!"

        return JsonResponse({"stress_level": stress_level})
    return JsonResponse({"error": "Invalid request"}, status=400)


from django.shortcuts import render
from django.http import JsonResponse
from .models import StressQuestion

def load_questions(request):
    questions = list(StressQuestion.objects.values(
        'question_text',  
        'option_1', 'option_1_score',  
        'option_2', 'option_2_score',  
        'option_3', 'option_3_score',  
        'option_4', 'option_4_score'
    ))
    
    return JsonResponse({'questions': questions})




from django.views.decorators.csrf import csrf_exempt
from .models import StudyPlan








from .models import StudyPlan, StudyItem

@login_required
def create_study_plan(request):
    if request.method == "POST":
        plan_name = request.POST.get("plan_name")
        study_plan = StudyPlan.objects.create(user=request.user, name=plan_name)

        # Get inputs (remove assignment_days)
        subjects = request.POST.getlist("subjects[]")
        assignments = request.POST.getlist("assignments[]")  # No dates needed
        chapters = request.POST.getlist("chapters[]")
        subject_days = request.POST.getlist("subject_days[]")
        chapter_days = request.POST.getlist("chapter_days[]")

        # Save Subjects (unchanged)
        for subject, day in zip(subjects, subject_days):
            StudyItem.objects.create(
                study_plan=study_plan,
                title=subject,
                category="Subject",
                allocated_day=int(day)
            )

        # Save Assignments (simplified - no dates)
        for assignment in assignments:  # No day parameter needed
            StudyItem.objects.create(
                study_plan=study_plan,
                title=assignment,
                category="Assignment")
            

        # Save Chapters (unchanged)
        for chapter, day in zip(chapters, chapter_days):
            StudyItem.objects.create(
                study_plan=study_plan,
                title=chapter,
                category="Chapter",
                allocated_day=int(day))
            

        return redirect("dashboard")
    
    return render(request, "studyplanner/create_study_plan.html")

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

@csrf_exempt
@login_required
def save_study_plan(request):
    if request.method == "POST":
        data = json.loads(request.body)
        plan_name = data.get("plan_name")
        subjects = data.get("subjects", [])
        chapters = data.get("chapters", [])
        assignments = data.get("assignments", [])

        study_plan = StudyPlan.objects.create(
            user=request.user,
            plan_name=plan_name,
            data={
                "subjects": subjects,
                "chapters": chapters,
                "assignments": assignments
            }
        )
        
        return JsonResponse({"message": "Study plan saved successfully!"})

    return JsonResponse({"error": "Invalid request"}, status=400)







@login_required
def study_plan_list(request):
    """Display the list of study plans created by the logged-in user."""
    study_plans = StudyPlan.objects.filter(user=request.user)
    return render(request, "studyplanner/list.html", {"study_plans": study_plans})

# views.py
def study_plan_detail(request, plan_id):
    study_plan = get_object_or_404(StudyPlan, id=plan_id, user=request.user)
    
    # Extract items from JSON data
    try:
        data = study_plan.data
        subjects = data.get('subjects', [])
        chapters = data.get('chapters', [])
        assignments = data.get('assignments', [])
        
        # Combine all items and add their type
        all_items = []
        for item in subjects:
            item['type'] = 'Subject'
            all_items.append(item)
        for item in chapters:
            item['type'] = 'Chapter'
            all_items.append(item)
        for item in assignments:
            item['type'] = 'Assignment'
            all_items.append(item)
            
        # Calculate progress
        total_items = len(all_items)
        completed_items = sum(1 for item in all_items if item.get('completed', False))
        
    except (AttributeError, TypeError):
        all_items = []
        total_items = 0
        completed_items = 0
    
    context = {
        'study_plan': study_plan,
        'study_items': all_items,
        'total_items': total_items,
        'completed_items': completed_items,
    }
    return render(request, 'studyplanner/detail.html', context)






from django.shortcuts import render, redirect
from .models import StudyPlan, StudyItem

def save_progress(request, plan_id):
    study_plan = get_object_or_404(StudyPlan, id=plan_id, user=request.user)
    
    if request.method == 'POST':
        try:
            # Get the current data
            data = study_plan.data
            if not data:
                data = {'subjects': [], 'chapters': [], 'assignments': []}
            
            # Get all submitted data
            completed_items = request.POST.getlist('completed_items')
            item_types = request.POST.getlist('item_type')
            item_names = request.POST.getlist('item_name')
            
            # Create a set of completed items for quick lookup
            completed_set = set(completed_items)
            
            # Update all categories
            for category in ['subjects', 'chapters', 'assignments']:
                for item in data.get(category, []):
                    item_key = f"{item.get('type', category[:-1].capitalize())}_{item.get('name', '')}"
                    item['completed'] = item_key in completed_set
            
            # Save the updated data
            study_plan.data = data
            study_plan.save()
            
            messages.success(request, 'Progress saved successfully!')
        except Exception as e:
            messages.error(request, f'Error saving progress: {str(e)}')
        
        return redirect('study_plan_detail', plan_id=plan_id)
    
    return redirect('study_plan_detail', plan_id=plan_id)


from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import StudyPlan, StudyItem
from datetime import date




from django.shortcuts import render, get_object_or_404
import json

def edit_study_plan(request, plan_id):
    study_plan = get_object_or_404(StudyPlan, id=plan_id)
    
    # Get current year and month for date construction
    today = timezone.now()
    year = today.year
    month = today.month
    
    # Prepare data structure
    existing_data = {
        'subjects': [],
        'chapters': [],
        'assignments': []
    }
    
    # Load from JSONField if exists
    if study_plan.data:
        existing_data.update(study_plan.data)
    
    # Add StudyItems
    for item in study_plan.study_items.all():
        # Construct full date (YYYY-MM-DD)
        date = f"{year}-{month}-{item.allocated_day}"
        
        item_data = {
            'name': item.title,
            'date': date,
            'completed': item.is_completed
        }
        
        if item.category == "Subject":
            existing_data['subjects'].append(item_data)
        elif item.category == "Chapter":
            existing_data['chapters'].append(item_data)
        elif item.category == "Assignment":
            existing_data['assignments'].append(item_data)
    
    context = {
        'is_edit_mode': True,
        'study_plan': study_plan,
        'existing_data': json.dumps(existing_data),
    }
    return render(request, 'edit_study_plan.html', context)
    
@login_required
def delete_study_plan(request, plan_id):
    study_plan = get_object_or_404(StudyPlan, id=plan_id, user=request.user)
    if request.method == "POST":
        study_plan.delete()
        return redirect('study_plan_list')
    return render(request, 'studyplanner/confirm_delete.html', {'study_plan': study_plan})


@csrf_exempt
@login_required
def update_study_plan(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            plan = StudyPlan.objects.get(id=data['plan_id'], user=request.user)
            
            # Update plan data
            plan.name = data['plan_name']
            plan.data = {
                "subjects": data.get("subjects", []),
                "chapters": data.get("chapters", []),
                "assignments": data.get("assignments", [])
            }
            plan.save()
            
            return JsonResponse({"success": True, "message": "Study plan updated successfully!"})
        except Exception as e:
            return JsonResponse({"success": False, "message": str(e)}, status=400)
    return JsonResponse({"error": "Invalid request"}, status=400)


from django.utils import timezone
def create_or_edit_study_plan(request, plan_id=None):
    # For edit mode
    if plan_id:
        study_plan = get_object_or_404(StudyPlan, id=plan_id)
        is_edit_mode = True
        
        # Prepare existing data
        existing_data = {
            'subjects': [],
            'chapters': [],
            'assignments': []
        }
        
        # Load from JSONField if exists
        if study_plan.data:
            existing_data.update(study_plan.data)
        
        # Add StudyItems
        today = timezone.now()
        for item in study_plan.study_items.all():
            date = f"{today.year}-{today.month}-{item.allocated_day}"
            item_data = {
                'name': item.title,
                'date': date,
                'completed': item.is_completed
            }
            
            if item.category == "Subject":
                existing_data['subjects'].append(item_data)
            elif item.category == "Chapter":
                existing_data['chapters'].append(item_data)
            elif item.category == "Assignment":
                existing_data['assignments'].append(item_data)
    else:
        # For create mode
        study_plan = None
        is_edit_mode = False
        existing_data = {}

    context = {
        'is_edit_mode': is_edit_mode,
        'study_plan': study_plan if is_edit_mode else None,
        'existing_data': json.dumps(existing_data) if is_edit_mode else '{}'
    }
    return render(request, 'studyplanner/create_study_plan.html', context)

from .forms import FeedbackForm
from .models import Feedback

@login_required
def feedback_view(request):
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            feedback = form.save(commit=False)
            feedback.user = request.user
            feedback.save()
            return redirect('feedback_thankyou')  # Create this view too
    else:
        form = FeedbackForm()
    
    return render(request, 'studyplanner/feedback.html', {'form': form})

def feedback_thankyou(request):
    return render(request, 'studyplanner/feedback_thankyou.html')

import random

@login_required
def progress_tracker(request):
    study_plans = StudyPlan.objects.filter(user=request.user).order_by('-created_at')
    
    plans_data = []
    total_items = 0
    completed_items = 0
    
    for plan in study_plans:
        try:
            data = plan.data
            subjects = data.get('subjects', [])
            chapters = data.get('chapters', [])
            assignments = data.get('assignments', [])
            
            plan_total = len(subjects) + len(chapters) + len(assignments)
            plan_completed = sum(1 for item in subjects if item.get('completed', False)) + \
                           sum(1 for item in chapters if item.get('completed', False)) + \
                           sum(1 for item in assignments if item.get('completed', False))
            
            total_items += plan_total
            completed_items += plan_completed
            
            plans_data.append({
                'id': plan.id,
                'name': plan.plan_name,
                'total_items': plan_total,
                'completed_items': plan_completed,
                'progress_percent': int((plan_completed / plan_total * 100)) if plan_total > 0 else 0,
                'created_date': plan.created_at.strftime('%b %d, %Y'),
            })
        except Exception:
            continue
    
    # Generate recent activity (example data - customize as needed)
    recent_activity = []
    if plans_data:
        for i, plan in enumerate(plans_data[:3]):
            recent_activity.append({
                'type': 'completed' if random.random() > 0.5 else 'created',
                'message': f"Completed {random.randint(1, 5)} items in {plan['name']}" if random.random() > 0.5 
                          else f"Created new plan: {plan['name']}",
                'time': f"{random.randint(1, 24)} hours ago"
            })
    
    overall_progress = int((completed_items / total_items * 100)) if total_items > 0 else 0
    
    context = {
        'plans_data': plans_data,
        'total_plans': len(plans_data),
        'total_items': total_items,
        'completed_items': completed_items,
        'overall_progress': overall_progress,
        'recent_activity': recent_activity,
    }
    return render(request, 'studyplanner/progress_tracker.html', context)


