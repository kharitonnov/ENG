from django.contrib import admin
from .models import Word

@admin.register(Word)
class WordAdmin(admin.ModelAdmin):
    list_display = ('term', 'definition', 'user')
    search_fields = ('term', 'definition', 'user__username')
