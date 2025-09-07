from django.urls import path
from .views import signup_view, login_view, logout_view

from accounts import views
from django.contrib.auth import views as auth_views
from .views import stress_manager, get_question, submit_stress_test,load_questions
from .views import save_study_plan
from .views import study_plan_list, study_plan_detail
from .views import delete_study_plan
from .views import feedback_view, feedback_thankyou




urlpatterns = [
    path('signup/', signup_view, name='signup'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('password_reset/', auth_views.PasswordResetView.as_view(), name='password_reset'),
    path('password_reset/done/', auth_views.PasswordResetDoneView.as_view(), name='password_reset_done'),
    path('reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(), name='password_reset_confirm'),
    path('reset/done/', auth_views.PasswordResetCompleteView.as_view(), name='password_reset_complete'),
    path('manage-time/', views.manage_time, name='manage_time'),
    path('stress-manager/', stress_manager, name='stress_manager'),
    path('stress-question/<int:question_id>/', get_question, name='get_question'),
    path('submit-stress-test/', submit_stress_test, name='submit_stress_test'),
    path('load-questions/', load_questions, name='load_questions'),
    path("save-study-plan/", save_study_plan, name="save_study_plan"),
    path("study-plans/", study_plan_list, name="study_plan_list"),
    path("study-plans/<int:plan_id>/", study_plan_detail, name="study_plan_detail"),
    path('save-progress/<int:plan_id>/', views.save_progress, name='save_progress'),
    path('study-plans/<int:plan_id>/delete/', delete_study_plan, name='delete_study_plan'),
    path('update-study-plan/', views.update_study_plan, name='update_study_plan'),    
    path('study-plan/create/', views.create_or_edit_study_plan, name='create_study_plan'),
    path('study-plan/<int:plan_id>/edit/', views.create_or_edit_study_plan, name='edit_study_plan'),  
    path('feedback/', feedback_view, name='feedback'),
    path('feedback/thankyou/', feedback_thankyou, name='feedback_thankyou'),
    path('progress-tracker/', views.progress_tracker, name='progress_tracker'),
]
