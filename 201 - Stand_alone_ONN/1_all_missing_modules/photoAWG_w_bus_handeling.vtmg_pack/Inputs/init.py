import vpi_tc_ptcl as tc
import random
seed = random.randint(0, 10000)

RNS_MMU = seed
tc.warning(f"RNS_MMU is {RNS_MMU} and RandomNumberSeed in Photonic MMU is {RandomNumberSeed}")