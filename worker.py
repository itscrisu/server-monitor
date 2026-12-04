import time, math
from prometheus_client import start_http_server, Gauge

ops_gauge = Gauge('worker_ops_per_second', 'operaciones mat x seg')
load_gauge = Gauge('worker_active_load', '1 si esta procesando carga, 0 si esta en reposo')

start_http_server(8000)
print("Sv de metricas en -p 8000")

while True:
    # 10 seg de carga intensa midiendo cada 1 segundo
    load_gauge.set(1)
    for _ in range(10):
        step_start = time.time()
        ops = 0
        while time.time() - step_start < 1.0:
            math.sqrt(123456789)
            ops += 1
        ops_gauge.set(ops)

    # 5s de reposo
    load_gauge.set(0)
    ops_gauge.set(0)
    time.sleep(5)
