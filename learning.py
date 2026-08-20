from PIL import Image
import numpy as np
from pathlib import Path

GRID_SIZE=28

def get_paths(folder):
  folder = Path(folder)
  file_paths = [str(path) for path in folder.iterdir() if path.is_file()]
  return file_paths
  

def split_image(image_path, grid_size=GRID_SIZE):
    image = Image.open(image_path).convert("L")
    width, height = image.size
    pixels = np.array(image)
    block_width = width // grid_size
    block_height = height // grid_size
    blocks = []

    for row in range(grid_size):
        row_blocks = []

        for column in range(grid_size):
            x_start = column * block_width
            y_start = row * block_height
            x_end = (
                width
                if column == grid_size - 1
                else (column + 1) * block_width
            )
            y_end = (
                height
                if row == grid_size - 1
                else (row + 1) * block_height
            )
            block = pixels[y_start:y_end, x_start:x_end]
            row_blocks.append(block)

        blocks.append(row_blocks)
    
    return blocks


# def analys_blocks(blocks):
#   blocks_levels = []
#   for row in blocks:
#     blocks_levels_row = []
#     for block in row:
#       block_pixels_list = []
#       for row_block in block:
#         for pixel in row_block:
#           block_pixels_list.append(pixel)
          
#       level = 1 if block_pixels_list.count(0) / len(block_pixels_list) >= 0.5 else 0
#       blocks_levels_row.append(level)
#     blocks_levels.append(blocks_levels_row)
#   return blocks_levels


def analys_blocks(blocks, threshold=200, fill_ratio=0.05):
    blocks_levels = []
    for row in blocks:
        blocks_levels_row = []
        
        for block in row:
            dark_pixels = (block < threshold).sum()

            dark_ratio = dark_pixels / block.size

            level = 1 if dark_ratio >= fill_ratio else 0

            blocks_levels_row.append(level)

        blocks_levels.append(blocks_levels_row)

    return blocks_levels



# def build_library():
#   lib = {}
#   folders = [str(i) for i in range(0, 10)]

#   for item_index in range(0, 10):
#     files = get_paths(folders[item_index])
#     item_lib = []
    
#     for file in files:
#       blocks = split_image(file)
#       levels = analys_blocks(blocks)
#       item_lib.append(levels)

#     item_levels = []
#     files_count = len(item_lib)
#     for row in range(0, GRID_SIZE):
#       item_levels_row = []
#       for column in range(0, GRID_SIZE):
#         temp = []
#         for file_index in range(0, files_count):
#           temp.append(item_lib[file_index][row][column])
#         block_level = 1 if temp.count(1)/files_count >= 0.5 else 0
#         item_levels_row.append(block_level)
#       item_levels.append(item_levels_row)
      
      
#     lib[item_index] = item_levels

#   return lib

def build_library():
    lib = {}

    for digit in range(10):
        folder = str(digit)
        files = get_paths(folder)

        if not files:
            print(f"Предупреждение: папка {folder} пуста")
            continue

        item_lib = []

        for file in files:
            blocks = split_image(file, grid_size=GRID_SIZE)
            levels = analys_blocks(blocks)
            item_lib.append(levels)
        item_lib = np.array(item_lib)
        average_levels = np.mean(item_lib, axis=0)
        item_levels = (average_levels >= 0.5).astype(int).tolist()

        lib[digit] = item_levels

    return lib


def check_identy(item_index, lib, input_item):
  i_count = 0
  a_count = len(input_item)*len(input_item[0])
  for row in range(0, GRID_SIZE):
    for column in range(0, GRID_SIZE):
      if lib[item_index][row][column] == input_item[row][column]:
        i_count += 1
  return i_count / a_count
    
      

def analys_image(image_path, lib):
  ks = {}
  blocks = split_image(image_path)
  levels = analys_blocks(blocks)

  for item_index in range(0, 10):
    k = check_identy(item_index=item_index, lib=lib, input_item=levels)
    ks[item_index] = k

  return ks

lib = build_library()
ks = analys_image("pic.png", lib)
for i in ks:
  print(f"{i}: {ks[i]}")
best_digit = max(ks, key=ks.get)

print(f"\nРезультат: {best_digit}")
print(f"Сходство: {ks[best_digit]:.2%}")



  
  
    
    
  


