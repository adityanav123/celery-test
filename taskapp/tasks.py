import time

from celery import chain, shared_task


@shared_task
def add(x, y):
    print(f"[add] Starting add({x}, {y})...")
    time.sleep(2)
    result = x + y
    print(f"[add] Finished add({x}, {y}) = {result}")
    return result


@shared_task
def multiply(value, factor):
    print(f"[multiply] Starting multiply({value}, {factor})...")
    time.sleep(2)
    result = value * factor
    print(f"[multiply] Finished multiply({value}, {factor}) = {result}")
    return result


# CHained methods
def run_add_then_multiply(x, y, factor):
    workflow = chain(
        add.s(x, y),  # first task
        multiply.s(factor),  # second task; gets (result_of_add, factor)
    )
    return workflow.apply_async()
