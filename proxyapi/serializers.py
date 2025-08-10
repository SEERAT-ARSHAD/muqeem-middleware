from rest_framework import serializers

class ProxyRequestSerializer(serializers.Serializer):
    url = serializers.URLField()
    headers = serializers.DictField(child=serializers.CharField(), required=False)
    body = serializers.CharField(required=False, allow_blank=True)
    requesttype = serializers.ChoiceField(choices=["GET", "POST", "PUT", "DELETE", "PATCH"])
