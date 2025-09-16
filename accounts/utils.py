from rest_framework.response import Response

def api_response(success=True, code=200, message="OK", data=None, errors=None):
    return Response({
        "success": success,
        "code": code,
        "message": message,
        "data": data if success else None,
        "errors": errors if not success else None
    }, status=code)
