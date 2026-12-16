import vpi_tc_ptcl as tc
import os

mode_name_dir   = "HR-3-OA"
mode_name_path  = "HR-OA-3"

run_id_py = 5

DF_path = "C:\\Users\\20210154\\OneDrive - TU Eindhoven\\VPI_essential\\input_data\\L1\\"
#"C:\\Users\\20210154\\OneDrive - TU Eindhoven\\VPI_reduced\\noise_reduction\\data\\"
file_name = "Iris_L1_input.xls"
DF = str(DF_path+file_name)

seed = 42
RNS = seed + run_id_py

# First layer weights
W_11 = 90.8515087471044/80
W_12 = 0
W_13 = 112.7610350601441/80
W_14 = 112.7610350601441/80
W_21 = 90.8515087471044/80
W_22 = 0
W_23 = 112.7610350601441/80
W_24 = 112.7610350601441/80
W_31 = 90.8515087471044/80
W_32 = 0
W_33 = 112.7610350601441/80
W_34 = 112.7610350601441/80
W_41 = 112.7610350601441/80
W_42 = 112.7610350601441/80
W_43 = 85.99145606330288/80
W_44 = 112.7610350601441/80

abs_path = f"C:\\Users\\20210154\\OneDrive - TU Eindhoven\\VPI_essential\\output_data\\L1\\{mode_name_dir}\\"
os.makedirs(abs_path, exist_ok=True)

D1 = abs_path+f"N1-{mode_name_path}_run{run_id_py}.csv"
D2 = abs_path+f"N2-{mode_name_path}_run{run_id_py}.csv"
D3 = abs_path+f"N3-{mode_name_path}_run{run_id_py}.csv"
D4 = abs_path+f"N4-{mode_name_path}_run{run_id_py}.csv"

tc.warning(f"Data is {file_name}")
tc.warning(f"Neuron 1 data is written to {D1}")
tc.warning(f"Toplevel RandomNumberSeed is {RNS}")

# ########################
# # Second layer weights #
# ########################

# W_11 = 0
# W_12 = 0
# W_13 = 0
# W_14 = 0
# W_21 = 112.7610350601441/80
# W_22 = 112.7610350601441/80
# W_23 = 112.7610350601441/80
# W_24 = 112.7610350601441/80
# W_31 = 0
# W_32 = 0
# W_33 = 0
# W_34 = 112.7610350601441/80
# W_41 = 112.7610350601441/80
# W_42 = 112.7610350601441/80
# W_43 = 112.7610350601441/80
# W_44 = 0

# ########################
# # Third layer weights #
# ########################

# W_11 = 112.7610350601441/80
# W_12 = 33.6679427375873/80
# W_13 = 112.7610350601441/80
# W_14 = 7.642947925114162/80
# W_21 = 0
# W_22 = 112.2469231764928/80
# W_23 = 0
# W_24 = 100.89400784127712/80
# W_31 = 0
# W_32 = 20.27186379704362/80
# W_33 = 112.76084694847374/80
# W_34 = 112.76084694847374/80
# # Only 3 classes
# W_41 = 74.72568689323066/80
# W_42 = 93.81978512259032/80
# W_43 = 50.15407661589732/80
# W_44 = 71.58173506108092/80