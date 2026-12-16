import vpi_tc_ptcl as tc
# Set the random seed completely at random
import random
seed = random.randint(0, 10000)

RNS_AWG = seed
tc.warning("RandomNumberSeed in AWG is")
tc.warning(RandomNumberSeed)