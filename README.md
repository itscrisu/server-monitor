# Learning observability and containerization (IaC) on WSL

<img width="1749" height="1686" alt="image" src="https://github.com/user-attachments/assets/f606d214-428e-4024-90ae-1170f8f87050" />

This project explores how to use Docker, Prometheus, and Grafana to monitor application workload and real-time system metrics on WSL.

## What I Built & How It Works
I used Docker Compose to orchestrate four containers: a custom Python worker, Node Exporter, Prometheus, and Grafana.

1. **Custom CPU Load Worker (`Python`):** I wrote a small script that alternates between 10 seconds of intense math operations (`math.sqrt`) and 5 seconds of idle sleep to simulate periodic workload bursts. Using `prometheus_client`, the script tracks operations per second and exposes them on port `8000`.
2. **Host Metrics (`Node Exporter`):** Added to read underlying Linux kernel metrics (CPU and RAM usage) on port `9100`.
3. **Scraping & Storage (`Prometheus`):** Configured to scrape both the Python worker and Node Exporter every 2 seconds, storing the time-series data in a persistent Docker volume (`prometheus_data`).
4. **Visualization (`Grafana`):** Set up with automated provisioning (`grafana/provisioning`) so the Prometheus datasource and a pre-configured dashboard (Worker Throughput, CPU %, and RAM %) load out of the box without manual UI setup.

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
