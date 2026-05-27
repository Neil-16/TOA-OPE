from metafor.dsl.dsl import Server, Work, Source, Program
from metafor.analysis.visualize import Visualizer

def make_program(k):
    api = {"insert": Work(10, [])}
    server = Server("svc", api, qsize=100, orbit_size=50, thread_pool=1)
    src = Source("client", "insert", arrival_rate=9.5, timeout=3, retries=4, k=k)
    p = Program(f"Service_k{k}")
    p.add_server(server)
    p.add_source(src)
    p.connect("client", "svc")
    return p

# Generate side-by-side visualizations
for k in [1, 3, 5]:
    print(f"Generating visualization for k={k}...")
    p = make_program(k)
    v = Visualizer(p)
    v.visualize(show_equilibrium=True)
    # save if the visualizer supports it, otherwise it will display