# CS-117 Lab 10 - Digital File Storage and Transfer Estimator
# This program estimates storage requirements and ideal upload time.
# The calculation assumes 1 GB = 1024 MB and 1 byte = 8 bits.

student_name = input("Enter your good Name: ")
file_count = int(input("Enter number of files: "))
average_size_mb = float(input("Enter average file size in MB: "))
upload_speed_mbps = float(input("Enter upload speed in Mbps: "))

# Calculate the total size of all files.
total_mb = file_count * average_size_mb
total_Gb = total_mb / 1024

# Convert megabytes to megabits before calculating transfer time.
total_megabits = total_mb * 8
transfer_seconds = total_megabits / upload_speed_mbps
transfer_minutes = transfer_seconds / 60

print("\n===> (Storage and Transfer Estimate) <===")
print("Student:", student_name)
print("Total storage (MB):", total_mb)
print("Approx. total storage (GB):", total_Gb)
print("Total data (megabits):", total_megabits)
print("Ideal transfer time (seconds):", transfer_seconds)
print("Ideal transfer time (minutes):", transfer_minutes)

# Optional challenge: calculate storage for multiple backup copies.
number_of_backup_copies = int(input("\nEnter number of backup copies: "))
total_backup_storage_mb = total_mb * number_of_backup_copies
print("Storage for all backup copies (MB):", total_backup_storage_mb)
