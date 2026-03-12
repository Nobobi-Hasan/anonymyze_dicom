import pydicom as pm
from glob import glob
from tqdm import tqdm
import os

dicom_dir_path = 'D:/MACHINE LEARNING/Medical Imaging/Dataset/dicom_files/images'
out_dir_path = 'D:/MACHINE LEARNING/Medical Imaging/Dataset/dicom_files/anonym_output'
os.makedirs(out_dir_path, exist_ok=True)

patients = glob(dicom_dir_path + '/*')

for patient in patients:
    patient_dir_path = os.path.join(dicom_dir_path, os.path.basename(patient))
    out_patien_dir_path = os.path.join(out_dir_path, os.path.basename(patient))
    os.makedirs(out_patien_dir_path, exist_ok=True)

    images = glob(patient_dir_path + '/*.dcm')
    print(len(images), 'dicom fles present.')

    for image in tqdm(images):
        patient_file_path = patient_dir_path + '/' + os.path.basename(image)
        out_file_path = out_patien_dir_path + '/' + os.path.basename(image)

        dicom_file = pm.dcmread(patient_file_path)
        dicom_file.PatientName = ""
        dicom_file.PatientSex = ""
        pm.dcmwrite(out_file_path, dicom_file)

print(f'New files saved to: ' + out_dir_path + '\n')