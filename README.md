# DPW Container Tracking API

Internal API for tracking container movements across terminals.

## Endpoints
- `GET /api/containers/:id` - Get container status
- `POST /api/containers/:id/move` - Record container movement
- `GET /api/yard/occupancy` - Get yard block occupancy
- `GET /api/vessels/:id/manifest` - Get vessel manifest

## Setup
```bash
pip install -r requirements.txt
python app.py
```
