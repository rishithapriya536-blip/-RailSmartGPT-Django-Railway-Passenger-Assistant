from django.contrib import admin
from .models import ChatMessage, BookingRequest, PassengerEnquiry, Train

@admin.register(Train)
class TrainAdmin(admin.ModelAdmin):
    list_display = ('number','name','source','destination','departure','arrival','is_active','is_demo')
    list_filter = ('is_active','is_demo'); search_fields = ('number','name','source','destination')

@admin.register(ChatMessage)
class ChatMessageAdmin(admin.ModelAdmin):
    list_display = ('user','created_at'); search_fields = ('user__username','question','answer'); readonly_fields = ('created_at',)

@admin.register(BookingRequest)
class BookingRequestAdmin(admin.ModelAdmin):
    list_display = ('passenger_name','source','destination','journey_date','passengers','status','created_at')
    list_filter = ('status','journey_date'); search_fields = ('passenger_name','source','destination','user__username')

@admin.register(PassengerEnquiry)
class PassengerEnquiryAdmin(admin.ModelAdmin):
    list_display = ('subject','user','status','resolved','created_at')
    list_filter = ('status','resolved'); search_fields = ('subject','message','user__username')
