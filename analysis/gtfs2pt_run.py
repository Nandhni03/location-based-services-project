"""Run SUMO's gtfs2pt inside the lab container (sets SUMO_HOME, which the image does not export).
usage: gtfs2pt_run.py <gtfs2pt arguments...>"""
import os, sys, runpy, sumo
os.environ["SUMO_HOME"] = os.path.dirname(sumo.__file__)
os.environ["PATH"] = os.path.join(os.environ["SUMO_HOME"], "bin") + os.pathsep + os.environ["PATH"]
tool = os.path.join(os.environ["SUMO_HOME"], "tools", "import", "gtfs", "gtfs2pt.py")
sys.path.insert(0, os.path.dirname(tool))
sys.argv = [tool] + sys.argv[1:]
runpy.run_path(tool, run_name="__main__")
