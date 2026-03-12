import pydicom as pm
from glob import glob
from tqdm import tqdm
import os

dicom_dir_path = 'D:/MACHINE LEARNING/Medical Imaging/Dataset/dicom_files/images/volume-3'
out_dir_path = 'D:/MACHINE LEARNING/Medical Imaging/Dataset/dicom_files/anonym_output'
os.makedirs(out_dir_path, exist_ok=True)

images = glob(dicom_dir_path + '/*.dcm')

print(len(images), 'dicom fles present.')

for image in tqdm(images):
    dicom_file_path = dicom_dir_path + '/' + os.path.basename(image)
    out_file_path = out_dir_path + '/' + os.path.basename(image)

    dicom_file = pm.dcmread(dicom_file_path)
    dicom_file.PatientName = "Shatin"
    dicom_file.PatientSex = "M"
    pm.dcmwrite(out_file_path, dicom_file)

print(f'New files saved to: ' + out_dir_path + '\n')