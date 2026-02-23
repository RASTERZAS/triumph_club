from django.contrib import admin
from .models import Application

@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    # Что показывать в списке заявок
    list_display = ('id', 'name', 'phone', 'sport_type', 'created_at')
    
    # По каким полям можно фильтровать
    list_filter = ('sport_type', 'created_at')
    
    # По каким полям можно искать
    search_fields = ('name', 'phone')
    
    # Какие поля только для чтения
    readonly_fields = ('created_at',)
    
    # Разбивка на секции при редактировании
    fieldsets = (
        ('Информация о клиенте', {
            'fields': ('name', 'phone')
        }),
        ('Информация о тренировке', {
            'fields': ('sport_type', 'created_at')
        }),
    )