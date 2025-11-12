import os
import shutil


def copy_static_to_public(source_dir="static", dest_dir="public"):

    if os.path.exists(dest_dir):
        print(f"Deleting {dest_dir} directory...")
        shutil.rmtree(dest_dir)

    #
    print(f"Creating {dest_dir} directory...")
    os.mkdir(dest_dir)


    copy_directory_contents(source_dir, dest_dir)


def copy_directory_contents(source, destination):
    items = os.listdir(source)

    for item in items:
        source_path = os.path.join(source, item)
        dest_path = os.path.join(destination, item)

        if os.path.isfile(source_path):
            print(f"Copying file: {source_path} -> {dest_path}")
            shutil.copy(source_path, dest_path)
        else:
            print(f"Creating directory: {dest_path}")
            os.mkdir(dest_path)
            copy_directory_contents(source_path, dest_path)
