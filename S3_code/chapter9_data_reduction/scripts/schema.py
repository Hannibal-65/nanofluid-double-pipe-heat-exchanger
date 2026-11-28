"""Column definitions of the four input files. INPUT_FORMAT.md and templates/ are written from this file."""

CAL_COLS = ["cal_id", "date", "operator", "channel", "probe_serial", "T_ice_read_C", "T_boil_read_C", "P_kPa", "notes"]

SESSION_COLS = ["session", "date", "operator", "fluid", "phi_tio2_pct", "phi_ash_pct", "batch_id", "cal_id",
                "T_amb_C", "sample_point", "hot_curve_gain", "hot_curve_offset_L_min",
                "iso_TC1_raw_C", "iso_TC2_raw_C", "iso_TC3_raw_C", "iso_TC4_raw_C", "iso_TCW_raw_C",
                "iso_sd_TC1_C", "iso_sd_TC2_C", "iso_sd_TC3_C", "iso_sd_TC4_C", "iso_sd_TCW_C", "iso_n_samples",
                "wall_check_TC1_raw_C", "wall_check_TC2_raw_C", "wall_check_TCW_raw_C",
                "ice_check_channel", "ice_check_raw_C", "ice_check_end_raw_C",
                "density_water_g_mL", "density_fluid_g_mL", "anything_disturbed", "not_sonicated", "notes"]

BLOCK_COLS = ["session", "block_type", "Re_target", "rep", "time",
              "TC1_raw_C", "TC2_raw_C", "TC3_raw_C", "TC4_raw_C", "TCW_raw_C",
              "rot_cold_start_L_min", "rot_cold_mid_L_min", "rot_cold_end_L_min",
              "rot_hot_start_L_min", "rot_hot_mid_L_min", "rot_hot_end_L_min",
              "V_target_L_min", "sample_mL", "sample_time_s", "sample_mass_g", "sample_T_C",
              "operator_verdict", "data_file", "notes"]

EFFLUX_COLS = ["session", "date", "T_water_C", "T_batch_C",
               "water_s_1", "water_s_2", "water_s_3", "batch_s_1", "batch_s_2", "batch_s_3", "notes"]

ISO_RECORD_COLS = ["session", "time", "TC1_raw_C", "TC2_raw_C", "TC3_raw_C", "TC4_raw_C", "TCW_raw_C"]

FILES = {"calibration": CAL_COLS, "sessions": SESSION_COLS, "blocks": BLOCK_COLS, "efflux": EFFLUX_COLS, "iso_record": ISO_RECORD_COLS}
OPTIONAL_FILES = {"efflux", "iso_record"}

CHANNELS = ["TC1", "TC2", "TC3", "TC4", "TCW"]
FLOW_RE = [400, 800, 1200, 1600, 2000]
FLUIDS = {"Water", "TiO2", "PalmAsh", "Hybrid"}
BLOCK_TYPES = {"MAIN", "BR_OPEN", "BR_CLOSE"}
