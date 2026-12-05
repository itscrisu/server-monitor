# Learning observability and containerization (IaC) on WSL

<img width="1749" height="1686" alt="image" src="https://github.com/user-attachments/assets/f606d214-428e-4024-90ae-1170f8f87050" />

This project explores how to use Docker, Prometheus, and Grafana to monitor application workload and real-time system metrics on WSL.

## What I Built & How It Works
I used Docker Compose to orchestrate five containers (`frontend` and internal `monitoring`):

1. **Reverse Proxy (`Nginx`):** Single public entry point on port `8080`, routing external requests to Grafana while keeping internal services isolated from the host.
2. **Custom CPU Load Worker (`Python`):** Alternates between 10 seconds of intense math operations (`math.sqrt`) and 5 seconds of idle sleep, exposing throughput metrics on internal port `8000` via `prometheus_client`.
3. **Host Metrics (`Node Exporter`):** Reads underlying Linux kernel metrics (CPU and RAM usage) on internal port `9100`.
4. **Scraping & Storage (`Prometheus`):** Scrapes both the worker and Node Exporter every 2 seconds and persists time-series data in a named Docker volume (`prometheus_data`).
5. **Visualization (`Grafana`):** Provisioned automatically via code (`grafana/provisioning`) with the Prometheus datasource and a pre-configured dashboard (Worker Throughput, CPU %, and RAM %).

## How to Run It
Make sure Docker is running, then clone the repo, and set up your env variables:

```bash
cp .env.example .env
docker compose up -d --build
```

- Dashboard (Grafana via nginx): http://localhost:8080

You can stop the containers while keeping the stored metrics:
```bash
docker compose down
```
