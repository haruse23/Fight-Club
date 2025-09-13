# author = haru233
# Fight Club (PS2/XBOX) ARK files

import struct
import os
import sys


def Extract_ARK(ark_path, out_dir):
    with open(ark_path, "rb") as f:    
        ark_position = f.tell()
        
        MAGIC = f.read(4)
        Num_files = struct.unpack("<I", f.read(4))[0]
        f.seek(8, 1)

        entries = []
        for i in range(Num_files):
            # Read filename
            chunks = []
            while True:
                b = f.read(1)          # Read one byte at a time
                if not b or b == b'\x00':  # Stop at EOF or delimiter (null-byte)
                    break
                chunks.append(b)

            Filename = b''.join(chunks).decode("ascii", errors="replace")
            
            f.seek(32-len(Filename)-1, 1)
            print(f.tell())
            data = f.read(16)

            unknown_1 = struct.unpack_from("<I", data, 0x00)[0] # Hash Maybe ?

            File_Offset = struct.unpack_from("<I", data, 0x4)[0] # Offset of the file relative to the offset of the ARK file

            File_Size = struct.unpack_from("<I", data, 0x8)[0]

            print(Filename)
            entries.append((Filename, File_Offset, File_Size))


        for Filename, File_Offset, File_Size in entries:
            f.seek(ark_position + File_Offset, 0)

            data = f.read(File_Size)

            os.makedirs(out_dir, exist_ok=True)
            out_path = os.path.join(out_dir, Filename)
            with open(out_path, "wb") as out:
                out.write(data)




if __name__ == "__main__":
    # sys.argv[1:] contains the file paths dropped onto the script
    if len(sys.argv) < 2:
        print("Drag and drop one or more .ark files onto this script.")
        sys.exit(1)

    for ark_file in sys.argv[1:]:
        if not os.path.isfile(ark_file):
            print(f"Skipping {ark_file}: not a file.")
            continue

        # Create output folder with the same name as the ARK file (without extension)
        base_name = os.path.splitext(os.path.basename(ark_file))[0]
        out_dir = os.path.join(os.path.dirname(ark_file), base_name)
        os.makedirs(out_dir, exist_ok=True)

        print(f"Extracting {ark_file} → {out_dir}")
        Extract_ARK(ark_file, out_dir)

    print("Done.")







