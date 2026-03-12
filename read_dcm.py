import pydicom as pm

# dicom_path = 'D:/MACHINE LEARNING/Medical Imaging/Dataset/dicom_files/images/volume-3/IMG0001.dcm'
dicom_path = 'D:/MACHINE LEARNING/Medical Imaging/Dataset/dicom_files/anonym_output/volume-4/IMG0011.dcm'

dicom_file = pm.dcmread(dicom_path)
print(dicom_file)