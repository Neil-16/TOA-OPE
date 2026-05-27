from metafor.dsl.dsl import Server, Work, Source, Program
from metafor.analysis.visualize import Visualizer

api = {"insert": Work(10, [])}
server = Server("simple", api, qsize=150, orbit_size=50, thread_pool=1)
src = Source("client", "insert", arrival_rate=5, timeout=5, retries=5)

p = Program("SimpleService")
p.add_server(server)
p.add_source(src)
p.connect("client", "simple")

v = Visualizer(p)
v.visualize(show_equilibrium=True)