import os
import mne
# import pandas as pd
# import matplotlib.pyplot as plt


dataset_path = r"D:\test\py\task-1\dataset"

edf_files = [f for f in os.listdir(dataset_path) if f.endswith(".edf")]
seizure_files = [f for f in os.listdir(dataset_path) if f.endswith(".edf.seizures")]

print("Total EDF files:", len(edf_files))
print("Total seizure files:", len(seizure_files))
print("Sample files:", edf_files[:5])

file_path = os.path.join(dataset_path, "chb01_03.edf")

raw = mne.io.read_raw_edf(file_path, preload=True)

# print(raw)

print("Channels:", len(raw.ch_names))
print("Sampling rate:", raw.info['sfreq'])
print("Channel names:", raw.ch_names[:5])

raw.plot(duration=10, block=True)
