import base64
import requests
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status


class ProxyAPIView(APIView):
    def post(self, request):
        url = request.data.get("url")
        headers = request.data.get("headers", {})
        body = request.data.get("body", None)
        method = request.data.get("requesttype", "GET").upper()

        if not url:
            return Response({"error": "Missing 'url'"}, status=status.HTTP_400_BAD_REQUEST)

        
        content_type = headers.get("Content-Type", "").lower()
        data = body

        
        if content_type == "application/json" and isinstance(body, str):
            try:
                import json
                data = json.loads(body)
            except Exception:
                return Response({"error": "Invalid JSON in 'body'"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            response = requests.request(
                method=method,
                url=url,
                headers=headers,
                data=body if content_type == "application/x-www-form-urlencoded" else None,
                json=data if content_type == "application/json" else None,
            )
        except requests.RequestException as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        
        if response.headers.get("Content-Type", "").lower() == "application/pdf":
            encoded_pdf = base64.b64encode(response.content).decode("utf-8")
            return Response({
                "statusCode": response.status_code,
                "fileType": "pdf",
                "base64": encoded_pdf
            }, status=status.HTTP_200_OK)

        
        try:
            body = response.json()
        except Exception:
            body = response.text

        return Response({
            "status_code": response.status_code,
            # "headers": dict(response.headers),
            "body": body
        }, status=status.HTTP_200_OK)
