import stat

from celery.result import AsyncResult
from django.http.response import JsonResponse
from django.views.decorators.http import require_GET

from taskapp.tasks import add as add_task
from taskapp.tasks import run_add_then_multiply

# Create your views here.


def trigger_addition(request):
    task = add_task.delay(10, 20)
    return JsonResponse({"task_id": task.id, "status": "submitted job!"})


# get task_id and fetch task result
@require_GET
def get_result(request):
    task_id = request.GET.get("task_id")
    if not task_id:
        return JsonResponse({"error": "task_id is requireds!"}, status=400)

    result = AsyncResult(task_id)
    response = {"task_id": task_id, "status": result.status}

    if result.successful():
        response["result"] = result.get()
    elif result.failed():
        response["error"] = str(result.result)

    return JsonResponse(response)


@require_GET
def trigger_chain(request):
    try:
        x = int(request.GET.get("x", 2))
        y = int(request.GET.get("y", 5))
        factor = int(request.GET.get("factor", 1))
    except ValueError:
        return JsonResponse({"error": "x, y, factor must be integers!"}, status=400)

    async_result = run_add_then_multiply(x, y, factor)

    return JsonResponse(
        {
            "message": "chain of commands submitted!",
            "task_id": async_result.id,
            "x": x,
            "y": y,
            "factor": factor,
        }
    )


@require_GET
def get_chain_result(request):
    task_id = request.GET.get("task_id")

    if not task_id:
        return JsonResponse({"error": "task_id is required"}, status=400)

    result = AsyncResult(task_id)

    response = {
        "task_id": task_id,
        "status": result.status,
    }

    if result.successful():
        response["result"] = result.get()

        if result.children:
            response["children"] = [
                {
                    "id": child.id,
                    "status": child.status,
                }
                for child in result.children
            ]

    elif result.failed():
        response["error"] = str(result.result)

    return JsonResponse(response)
