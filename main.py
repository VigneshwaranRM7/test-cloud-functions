import functions_framework

@functions_framework.http
def hello(request):
    return {"service": "cloud-functions", "status": "ok"}
