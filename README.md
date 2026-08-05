# Prometheus Lab

Educational project for learning application monitoring with Prometheus and Grafana.

## Goal

The purpose of this project is to understand how monitoring works in practice by building a minimal application and integrating it with Prometheus and Grafana.

The project is developed incrementally, from a simple FastAPI application to a complete monitoring stack.

## Planned stack

- Python
- FastAPI
- prometheus-client
- Prometheus
- Grafana
- Docker Compose

## Project structure

```text
prometheus-lab/
├── app/
├── prometheus/
├── grafana/
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## Roadmap

- [x] Create project structure
- [x] Configure Python virtual environment
- [x] Install project dependencies
- [ ] Create minimal FastAPI application
- [ ] Add Prometheus metrics endpoint
- [ ] Deploy Prometheus with Docker Compose
- [ ] Configure metric collection
- [ ] Deploy Grafana
- [ ] Build dashboards
- [ ] Explore Counter, Gauge, Histogram and Summary metrics

## License

This project is intended for educational purposes.