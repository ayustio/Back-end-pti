from django.contrib import admin
from django.utils.html import format_html
from .models import Event

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'date', 'location', 'action_buttons')
    list_display_links = ('id', 'title')

    def action_buttons(self, obj):
        return format_html(
            '''
            <a class="button" href="/admin/events/event/{}/change/">Edit</a>
            &nbsp;
            <a class="button" style="color:red;" href="/admin/events/event/{}/delete/">Delete</a>
            ''',
            obj.id,
            obj.id
        )

    action_buttons.short_description = "Actions"
