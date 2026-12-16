# Docker setup for the traffic lab

- `Dockerfile`: image `trafficlab:1.29` (Python 3.14, SUMO 1.29.0, geopandas, matplotlib, osmium). Rebuild: `docker build -t trafficlab:1.29 docker/`
- `lab`: runs one command in a throwaway container. Mounts `lbs-course/` at the same path, runs as your user, no network, passes the X display through so `sumo-gui` / `netedit` open as normal windows.
- `arad-metro/arad-metro/.venv/bin/{python,sumo,sumo-gui,netedit,netconvert,duarouter}` are symlinks to `lab`, so the course commands (`.venv/bin/python tools/x.py`) and the Claude skills work unchanged.
- The teacher's Mac venv was kept as `.venv.mac-original` (unusable on Linux; safe to delete).
- Nothing is installed on the host except the Docker image. To remove everything: `docker rmi trafficlab:1.29`.
- The wrapper waits until any sumo-gui/netedit window is closed before the container exits (needed for `run_scenario.py --gui`).
- The image uses software OpenGL (`LIBGL_ALWAYS_SOFTWARE=1`, mesa llvmpipe): without it sumo-gui crashed inside Docker ("failed to load driver: iris").
