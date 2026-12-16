import vpi_tc_ptcl as tc
import os

mode_name = "HR-2-DA"

run_id_py = 3

DF_path = "C:\\Users\\20210154\\OneDrive - TU Eindhoven\\VPI_tanh\\input_data\\L3\\"
#"C:\\Users\\20210154\\OneDrive - TU Eindhoven\\VPI_reduced\\noise_reduction\\data\\"

file_name = f"A_partial_HR-2-DA_sample{run_id_py}_L3_input.xls"
DF = str(DF_path+file_name)

seed = 1997
RNS = seed + run_id_py

W_11 = 112.7610350601441/80
W_12 = 0
W_13 = 64.24225174801123/80
W_14 = 0

W_21 = 0
W_22 = 110.25873618971927/80
W_23 = 0
W_24 = 109.61407228163131/80

W_31 = 42.702095596783046/80
W_32 = 112.7610350601441/80
W_33 = 112.7610350601441/80
W_34 = 112.7610350601441/80
# Only 3 classes
W_41 = 74.72568689323066/80
W_42 = 93.81978512259032/80
W_43 = 50.15407661589732/80
W_44 = 71.58173506108092/80

abs_path = f"C:\\Users\\20210154\\OneDrive - TU Eindhoven\\VPI_tanh\\output_data\\L3\\{mode_name}\\"
os.makedirs(abs_path, exist_ok=True)

D1 = abs_path+f"A_partial_N1_run{run_id_py}.csv"
D2 = abs_path+f"A_partial_N2_run{run_id_py}.csv"
D3 = abs_path+f"A_partial_N3_run{run_id_py}.csv"
D4 = abs_path+f"A_partial_N4_run{run_id_py}.csv"

tc.warning(f"Data is {file_name}")
tc.warning(f"Neuron 1 data is written to {D1}")
tc.warning(f"Toplevel RandomNumberSeed is {RNS}")

# ########################
# # Second layer weights #
# ########################

# W_11 = 0
# W_12 = 0
# W_13 = 0
# W_14 = 112.7610350601441/80

# W_21 = 112.7610350601441/80
# W_22 = 43.21128047012608/80
# W_23 = 0
# W_24 = 0

# W_31 = 0
# W_32 = 112.7610350601441/80
# W_33 = 112.7610350601441/80
# W_34 = 104.73845006370837/80

# W_41 = 112.7610350601441/80
# W_42 = 43.80504515358654/80
# W_43 = 0
# W_44 = 0

# ########################
# # Third layer weights #
# ########################

# W_11 = 112.7610350601441/80
# W_12 = 0
# W_13 = 64.24225174801123/80
# W_14 = 0

# W_21 = 0
# W_22 = 110.25873618971927/80
# W_23 = 0
# W_24 = 109.61407228163131/80

# W_31 = 42.702095596783046/80
# W_32 = 112.7610350601441/80
# W_33 = 112.7610350601441/80
# W_34 = 112.7610350601441/80
# # Only 3 classes
# W_41 = 74.72568689323066/80
# W_42 = 93.81978512259032/80
# W_43 = 50.15407661589732/80
# W_44 = 71.58173506108092/80