from metafor.ctmc_model.single_server.ctmc import SingleServerCTMC
import numpy as np

print("=== TEST 1: State counts ===")
ctmc_k1 = SingleServerCTMC(
    main_queue_size=20, retry_queue_size=10,
    lambdaas=[9.5], mu0_ps=[10.0],
    timeouts=[3], retries=[4],
    thread_pool=1, k=1
)
ctmc_k3 = SingleServerCTMC(
    main_queue_size=20, retry_queue_size=10,
    lambdaas=[9.5], mu0_ps=[10.0],
    timeouts=[3], retries=[4],
    thread_pool=1, k=3
)
print(f"k=1 states: {ctmc_k1.state_num} (expected 200)")
print(f"k=3 states: {ctmc_k3.state_num} (expected 600)")
assert ctmc_k1.state_num == 200
assert ctmc_k3.state_num == 600
print("PASS\n")

print("=== TEST 2: Stationary distributions sum to 1 ===")
pi1 = ctmc_k1.compute_stationary_distribution()
pi3 = ctmc_k3.compute_stationary_distribution()
print(f"k=1 pi sum: {np.sum(pi1):.6f}")
print(f"k=3 pi sum: {np.sum(pi3):.6f}")
assert abs(sum(pi1) - 1.0) < 0.01
assert abs(sum(pi3) - 1.0) < 0.01
print("PASS\n")

print("=== TEST 3: Queue length averages ===")
avg1 = ctmc_k1.main_queue_size_average(pi1)
avg3 = ctmc_k3.main_queue_size_average(pi3)
print(f"k=1 avg queue length: {float(avg1):.4f}")
print(f"k=3 avg queue length: {float(avg3):.4f}")
print("(These should be similar but not identical — difference is your finding)\n")

print("=== TEST 4: Mixing times ===")
mix1 = ctmc_k1.get_mixing_time()
mix3 = ctmc_k3.get_mixing_time()
print(f"k=1 mixing time: {mix1:.4f}")
print(f"k=3 mixing time: {mix3:.4f}")
print("(Higher k should show different mixing — this is meaningful for your paper)\n")

print("ALL TESTS PASSED")