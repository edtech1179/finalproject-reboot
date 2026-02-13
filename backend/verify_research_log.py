import os
import django
import json

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'reboot_backend.settings')
django.setup()

from rest_framework.test import APIClient
from django.contrib.auth import get_user_model

User = get_user_model()
username = 'research_test_user'
password = 'testpassword123'
email = 'research@example.com'

# Create or get user
try:
    user = User.objects.get(username=username)
    print(f"User {username} already exists.")
except User.DoesNotExist:
    user = User.objects.create_user(username=username, password=password, email=email)
    print(f"User {username} created.")

# Test Logging API
client = APIClient()
client.force_authenticate(user=user)

payload = {
    "event_type": "TEST_EVENT",
    "event_data": {"foo": "bar"}
}

response = client.post('/api/research/logs/', payload, format='json')

print(f"API Response Status: {response.status_code}")
print(f"API Response Data: {response.data}")

if response.status_code == 201:
    print("SUCCESS: Log created via API.")
    # Verify DB
    from research.models import ResearchLog
    log = ResearchLog.objects.last()
    print(f"Verified DB Entry: {log}")
    if log.event_type == "TEST_EVENT" and log.user == user:
        print("VERIFICATION PASSED")
    else:
        print("VERIFICATION FAILED: Data mismatch")
else:
    print("VERIFICATION FAILED: API Error")
