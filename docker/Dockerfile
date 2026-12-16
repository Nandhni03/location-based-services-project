# SUMO 1.29 traffic lab (Arad / Timisoara) - everything stays inside this image.
FROM python:3.14-slim

# Libraries needed by sumo-gui / netedit (X11 + OpenGL) and fonts
RUN apt-get update && apt-get install -y --no-install-recommends \
        libgl1 libglu1-mesa libgl1-mesa-dri libglx-mesa0 libx11-6 libxext6 libxrender1 libxcursor1 libxft2 \
        libxfixes3 libxi6 libxinerama1 libxrandr2 libfontconfig1 libfreetype6 \
        libgomp1 libatomic1 libsm6 libice6 fonts-dejavu-core osmium-tool \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt /tmp/requirements.txt
RUN python -m venv /opt/venv \
    && /opt/venv/bin/pip install --no-cache-dir -r /tmp/requirements.txt

ENV PATH=/opt/venv/bin:$PATH \
    MPLBACKEND=Agg \
    LIBGL_ALWAYS_SOFTWARE=1 \
    HOME=/tmp

# rtree: needed by SUMO tools/import/gtfs/gtfs2pt.py (simulated CTP trams and buses, task 22, 2026-12-16)
RUN /opt/venv/bin/pip install --no-cache-dir rtree==1.4.1
