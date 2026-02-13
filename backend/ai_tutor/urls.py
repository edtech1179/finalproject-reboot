from django.urls import path
from .views import ChatSessionListView, ChatMessageView

urlpatterns = [
    path('sessions/', ChatSessionListView.as_view(), name='chat_session_list'),
    path('sessions/<int:session_id>/messages/', ChatMessageView.as_view(), name='chat_message_create'),
]
