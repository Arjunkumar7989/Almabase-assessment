from rest_framework import serializers
from .models import Contact, SpamReport

# ✅ Contact Serializer
class ContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields = '__all__'

# ✅ Spam Report Serializer
class SpamReportSerializer(serializers.ModelSerializer):
    class Meta:
        model = SpamReport
        fields = '__all__'

# ✅ (Optional) Register Serializer — used for registering or authenticating users
class RegisterOrAuthenticateSerializer(serializers.Serializer):
    name = serializers.CharField(required=False)
    phone_number = serializers.CharField()
    email = serializers.EmailField(required=False)
