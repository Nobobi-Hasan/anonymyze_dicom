import pydicom as pm
from glob import glob
from tqdm import tqdm
import os

dicom_path = 'D:/MACHINE LEARNING/Medical Imaging/Dataset/dicom_files/images/volume-3/IMG0001.dcm'
out_path = 'D:/MACHINE LEARNING/Medical Imaging/Dataset/dicom_files/anonym_output/anonymized_slice.dcm'
os.makedirs(os.path.dirname(out_path), exist_ok=True)

dicom_file = pm.dcmread(dicom_path)
dicom_file.PatientName = "Shatin"
pm.dcmwrite(out_path, dicom_file)

print(f'New file saved to: ' + out_path)
print(dicom_file.PatientSex)