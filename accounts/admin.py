from django.contrib import admin
from .models import StudyPlan
# Register your models here.

from .models import StressQuestion, StressResponse

admin.site.register(StressQuestion)
admin.site.register(StressResponse)


admin.site.register(StudyPlan)

from .models import Feedback  # Import your Feedback model

@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ('user', 'subject', 'rating', 'created_at')
    list_filter = ('rating', 'created_at')
    search_fields = ('subject', 'message', 'user__username')
    readonly_fields = ('created_at',)  # Make creation timestamp read-only

    # If you want to show more fields in the admin view
    fieldsets = (
        (None, {
            'fields': ('user', 'subject', 'rating')
        }),
        ('Message Content', {
            'fields': ('message',),
            'classes': ('wide',)
        }),
        ('Metadata', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )

