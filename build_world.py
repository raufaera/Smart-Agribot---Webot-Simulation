from pathlib import Path
from design import assets, world

if __name__ == "__main__":
    root=Path(__file__).resolve().parent
    assets.meshes(root)
    assets.textures(root)
    world.write(root)
