// author = haru233 (haruse31/haruse#31)
// Fight Club (PS2/XBOX) ARK files

import std.core;

struct ARK_Header {
    char MAGIC[4];
    u32 num_files;
    padding[8];
};


struct File_Metadata {
    str filename;
    padding[32-sizeof(filename)-1];
    u32 unknown_3; // Hash Maybe ?
    u32 File_Offset;
    u32 File_Size;
    padding[4];
};





ARK_Header ark_header @0x00;

File_Metadata file_metadata[ark_header.num_files] @0x10;

struct File_Data {
    u64 i = std::core::array_index();
   
    u8 data[file_metadata[i].File_Size] @ file_metadata[i].File_Offset;
};

File_Data file_data[ark_header.num_files] @(sizeof(ark_header)+sizeof(file_metadata));