import vpi_tc_ptcl as tc
import random
seed = random.randint(0, 10000)

RNS_Rx = seed
tc.warning(f"RNS_Rx is {RNS_Rx} and RandomNumberSeed is {RandomNumberSeed}")