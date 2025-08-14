import os

# SOLUTION 1
# folder = input("Enter dir path e.g. /tmp: ")
# files = os.listdir(folder)
# #print(folder)
# #print(files)
#
# for i, filename in enumerate(files, start=1):
#     old_path = os.path.join(folder, filename)
#     #print(old_path)
#     name, ext = os.path.splitext(filename)
#     #print(name, ext)
#     new_name = f"file{i}{ext}"
#     #print(new_name)
#     new_path = os.path.join(folder, new_name)
#     #print(new_path)
#     os.rename(old_path, new_path)
#     #print(new_path)

## SOLUTION 2

folder = input("Enter folder name: ")
prefix = input("Enter file prefix: ")

files = os.listdir(folder)

for i, filename in enumerate(files, start=1):
    old_path = os.path.join(folder, filename)
    name, ext = os.path.splitext(filename)
    new_name = f"{prefix}{i}{ext}"
    new_path = os.path.join(folder, new_name)
    os.rename(old_path, new_path)
    print(new_path)

"""
Author's Solution 1 renames all files in a hardcoded folder called sample_folder using a fileX.ext pattern.

Author's Solution 2 improves flexibility by letting the user input both the folder name and file prefix dynamically.

Comparison:

Solution 1 is quick and straightforward.
Solution 2 is interactive and more practical for reuse.
Both approaches demonstrate how to loop through and rename files.
"""


