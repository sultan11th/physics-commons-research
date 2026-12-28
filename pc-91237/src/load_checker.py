# Loads verify.py as a module by its path, without running its checks.
import importlib.util,sys
sys.dont_write_bytecode=True
def load(path):
    spec=importlib.util.spec_from_file_location("checker",path); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
