import vpi_tc_ptcl as tc
import random
seed = random.randint(0, 10000)

RNS_Transmitter = seed
RNS_AWG = seed

tc.warning("RandomNumberSeed in Transmitter is")
tc.warning(RNS_Transmitter)