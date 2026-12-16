import vpi_tc_ptcl as tc
import os

mode_name_path = "HR-5-DA"
mode_name_file = "HR-DA-5"

run_id_py = 5

DF_path = "C:\\Users\\20210154\\OneDrive - TU Eindhoven\\VPI_tanh\\input_data\\L3\\"
#"C:\\Users\\20210154\\OneDrive - TU Eindhoven\\VPI_reduced\\noise_reduction\\data\\"
file_name = f"{mode_name_path}_sample{run_id_py}_L3_input.xls"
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

abs_path = f"C:\\Users\\20210154\\OneDrive - TU Eindhoven\\VPI_tanh\\output_data\\L3\\{mode_name_path}\\"
os.makedirs(abs_path, exist_ok=True)

# Generate descriptive output filenames
D1_1 = abs_path+f"N1_1-{mode_name_file}_run{run_id_py}.csv"
D2_1 = abs_path+f"N2_1-{mode_name_file}_run{run_id_py}.csv"
D3_1 = abs_path+f"N3_1-{mode_name_file}_run{run_id_py}.csv"
D4_1 = abs_path+f"N4_1-{mode_name_file}_run{run_id_py}.csv"

D1_2 = abs_path+f"N1_2-{mode_name_file}_run{run_id_py}.csv"
D2_2 = abs_path+f"N2_2-{mode_name_file}_run{run_id_py}.csv"
D3_2 = abs_path+f"N3_2-{mode_name_file}_run{run_id_py}.csv"
D4_2 = abs_path+f"N4_2-{mode_name_file}_run{run_id_py}.csv"

D1_3 = abs_path+f"N1_3-{mode_name_file}_run{run_id_py}.csv"
D2_3 = abs_path+f"N2_3-{mode_name_file}_run{run_id_py}.csv"
D3_3 = abs_path+f"N3_3-{mode_name_file}_run{run_id_py}.csv"
D4_3 = abs_path+f"N4_3-{mode_name_file}_run{run_id_py}.csv"

D1_4 = abs_path+f"N1_4-{mode_name_file}_run{run_id_py}.csv"
D2_4 = abs_path+f"N2_4-{mode_name_file}_run{run_id_py}.csv"
D3_4 = abs_path+f"N3_4-{mode_name_file}_run{run_id_py}.csv"
D4_4 = abs_path+f"N4_4-{mode_name_file}_run{run_id_py}.csv"

D1_5 = abs_path+f"N1_5-{mode_name_file}_run{run_id_py}.csv"
D2_5 = abs_path+f"N2_5-{mode_name_file}_run{run_id_py}.csv"
D3_5 = abs_path+f"N3_5-{mode_name_file}_run{run_id_py}.csv"
D4_5 = abs_path+f"N4_5-{mode_name_file}_run{run_id_py}.csv"

D1_5 = abs_path+f"N1_5-{mode_name_file}_run{run_id_py}.csv"
D2_5 = abs_path+f"N2_5-{mode_name_file}_run{run_id_py}.csv"
D3_5 = abs_path+f"N3_5-{mode_name_file}_run{run_id_py}.csv"
D4_5 = abs_path+f"N4_5-{mode_name_file}_run{run_id_py}.csv"

D1_6 = "not_implemented_1"
D2_6 = "not_implemented_2"
D3_6 = "not_implemented_3"
D4_6 = "not_implemented_4"


tc.warning(f"Data is {file_name}")
tc.warning(f"Neuron 1 data is written to {D1_1}")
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