#!/usr/bin/env python3
"""
scripts/blender/build_3d_shots.py
================================================================================
Headless Blender 5.2.3 LTS procedural 3D Minecraft scene, character, and shot generator.
Generates genuine 3D Minecraft voxel scenes, rigged articulable characters (Steve, Alex, Herobrine, Creeper),
dynamic 9:16 vertical cameras (1080x1920), realistic environmental lighting with World Background Sky Shaders,
and renders 5 distinct narrative shot clips (~45s total) in output/3d_shots/.

Engine: BLENDER_EEVEE (EEVEE Next GPU accelerated)
Resolution: 1080x1920 (9:16 vertical for YouTube Shorts)
================================================================================
"""

import sys
import os
import math
import shutil
import subprocess
import argparse
from pathlib import Path

# When executed inside Blender, bpy and mathutils are built-in
try:
    import bpy
    import mathutils
except ImportError:
    bpy = None
    mathutils = None


# -----------------------------------------------------------------------------
# Configuration & Path Resolution
# -----------------------------------------------------------------------------
def get_project_root() -> Path:
    """Finds the root directory of the stickman-video-director project."""
    env_root = os.environ.get("PROJECT_ROOT")
    if env_root and os.path.isdir(env_root):
        return Path(env_root).resolve()
    
    current = Path(__file__).resolve().parent
    for parent in [current, current.parent, current.parent.parent]:
        if (parent / "assets" / "minecraft").exists():
            return parent
    return Path("d:/du_an/stickman-video-director").resolve()


PROJECT_ROOT = get_project_root()
ASSETS_DIR = PROJECT_ROOT / "assets" / "minecraft"
BLOCKS_DIR_CANDIDATES = [
    ASSETS_DIR / "textures" / "blocks",
    ASSETS_DIR / "environments" / "textures" / "blocks"
]
SKINS_DIR = ASSETS_DIR / "skins"
DEFAULT_OUTPUT_DIR = PROJECT_ROOT / "output" / "3d_shots"
DEFAULT_TEMP_DIR = PROJECT_ROOT / "output" / "temp_3d_frames"


def resolve_block_texture(filename: str) -> str:
    """Resolves a block texture filename across potential asset directories."""
    for candidate in BLOCKS_DIR_CANDIDATES:
        p = candidate / filename
        if p.exists():
            return str(p)
    return ""


def get_ffmpeg_binary() -> str:
    """Resolve path to ffmpeg binary with multiple fallbacks."""
    candidates = [
        shutil.which("ffmpeg"),
        os.environ.get("FFMPEG_PATH"),
        r"C:\Users\HP Laptop\AppData\Local\Microsoft\WinGet\Links\ffmpeg.exe",
        r"C:\Users\HP Laptop\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.0.2-full_build\bin\ffmpeg.exe",
    ]
    for c in candidates:
        if c and os.path.exists(c):
            return c
    return "ffmpeg"


# -----------------------------------------------------------------------------
# Scene & Render Setup
# -----------------------------------------------------------------------------
def clear_blender_scene():
    """Wipes the current Blender scene completely and clears material caches."""
    global _MATERIAL_CACHE
    _MATERIAL_CACHE.clear()
    if not bpy:
        return
    bpy.ops.wm.read_factory_settings(use_empty=True)
    for collection in [bpy.data.meshes, bpy.data.materials, bpy.data.images, bpy.data.armatures, bpy.data.cameras, bpy.data.lights, bpy.data.worlds]:
        for item in list(collection):
            collection.remove(item)


def setup_render_engine(scene, width=1080, height=1920, fps=30, samples=1):
    """Configures high-performance EEVEE Next settings for vibrant 9:16 vertical Minecraft render."""
    scene.render.engine = 'BLENDER_EEVEE'
    scene.render.resolution_x = width
    scene.render.resolution_y = height
    scene.render.resolution_percentage = 100
    scene.render.fps = fps

    # Vibrant Minecraft shader color management (prevents muddy/washed-out colors)
    try:
        scene.view_settings.view_transform = 'Standard'
        scene.view_settings.look = 'None'
        scene.view_settings.exposure = 0.08
        scene.view_settings.gamma = 1.0
    except Exception:
        pass

    if hasattr(scene, "eevee"):
        scene.eevee.taa_render_samples = samples
        if hasattr(scene.eevee, "use_raytracing"):
            scene.eevee.use_raytracing = False
        if hasattr(scene.eevee, "use_fast_gi"):
            scene.eevee.use_fast_gi = False

    scene.render.image_settings.file_format = 'PNG'
    scene.render.image_settings.color_mode = 'RGBA'


# -----------------------------------------------------------------------------
# Material Factory (Nearest-Neighbor Pixel-Perfect Minecraft Shaders)
# -----------------------------------------------------------------------------
_MATERIAL_CACHE = {}


def get_or_create_texture_material(
    name: str,
    texture_path: str,
    is_emissive=False,
    emission_strength=1.0,
    tint_color=None,
    roughness=0.72,
    metallic=0.0,
) -> 'bpy.types.Material':
    """Creates or retrieves a cached Principled BSDF material with 'Closest' texture interpolation and optional biome tint."""
    cache_key = f"{name}_{texture_path}_{is_emissive}_{emission_strength}_{tint_color}_{roughness}_{metallic}"
    try:
        if cache_key in _MATERIAL_CACHE and _MATERIAL_CACHE[cache_key].name in bpy.data.materials:
            return _MATERIAL_CACHE[cache_key]
    except Exception:
        pass

    mat = bpy.data.materials.new(name=name)
    nodes = mat.node_tree.nodes
    nodes.clear()

    node_output = nodes.new('ShaderNodeOutputMaterial')
    node_bsdf = nodes.new('ShaderNodeBsdfPrincipled')
    node_bsdf.inputs['Roughness'].default_value = roughness
    if 'Metallic' in node_bsdf.inputs:
        node_bsdf.inputs['Metallic'].default_value = metallic
    if 'Specular IOR Level' in node_bsdf.inputs:
        node_bsdf.inputs['Specular IOR Level'].default_value = 0.15

    if texture_path and os.path.exists(texture_path):
        img = bpy.data.images.load(texture_path, check_existing=True)
        node_tex = nodes.new('ShaderNodeTexImage')
        node_tex.image = img
        node_tex.interpolation = 'Closest'  # Crucial for pixel-crisp Minecraft textures

        color_socket = node_tex.outputs['Color']
        if tint_color is not None:
            node_mix = nodes.new('ShaderNodeMix')
            node_mix.data_type = 'RGBA'
            node_mix.blend_type = 'MULTIPLY'
            node_mix.inputs['Factor'].default_value = 1.0
            node_mix.inputs['B'].default_value = tint_color
            mat.node_tree.links.new(color_socket, node_mix.inputs['A'])
            color_socket = node_mix.outputs['Result']

        mat.node_tree.links.new(color_socket, node_bsdf.inputs['Base Color'])

        if is_emissive:
            mat.node_tree.links.new(color_socket, node_bsdf.inputs['Emission Color'])
            node_bsdf.inputs['Emission Strength'].default_value = emission_strength
    else:
        base_col = tint_color if tint_color is not None else (0.6, 0.6, 0.6, 1.0)
        node_bsdf.inputs['Base Color'].default_value = base_col
        if is_emissive:
            node_bsdf.inputs['Emission Color'].default_value = base_col
            node_bsdf.inputs['Emission Strength'].default_value = emission_strength

    mat.node_tree.links.new(node_bsdf.outputs['BSDF'], node_output.inputs['Surface'])
    _MATERIAL_CACHE[cache_key] = mat
    return mat


def create_solid_color_material(
    name: str,
    color=(1.0, 1.0, 1.0, 1.0),
    is_emissive=False,
    emission_strength=1.0,
    roughness=0.45,
    metallic=0.0,
) -> 'bpy.types.Material':
    """Creates a solid colored Principled BSDF material."""
    mat = bpy.data.materials.new(name=name)
    nodes = mat.node_tree.nodes
    nodes.clear()

    node_output = nodes.new('ShaderNodeOutputMaterial')
    node_bsdf = nodes.new('ShaderNodeBsdfPrincipled')
    node_bsdf.inputs['Base Color'].default_value = color
    node_bsdf.inputs['Roughness'].default_value = roughness
    if 'Metallic' in node_bsdf.inputs:
        node_bsdf.inputs['Metallic'].default_value = metallic

    if is_emissive:
        node_bsdf.inputs['Emission Color'].default_value = color
        node_bsdf.inputs['Emission Strength'].default_value = emission_strength

    mat.node_tree.links.new(node_bsdf.outputs['BSDF'], node_output.inputs['Surface'])
    return mat


# -----------------------------------------------------------------------------
# Minecraft Mesh & Genuine UV Mapping
# -----------------------------------------------------------------------------
def create_minecraft_box_mesh(
    name: str,
    sx: float,
    sy: float,
    sz: float,
    u0: float,
    v0: float,
    dx: float,
    dy: float,
    dz: float,
    pivot_z: str = "center",
    tex_w: float = 64.0,
    tex_h: float = 64.0,
    mat: 'bpy.types.Material' = None
) -> 'bpy.types.Mesh':
    """
    Builds a box mesh with strictly outward face normals and exact 64x64 Minecraft skin UV coordinates.
    sx = width (X dimension in meters)
    sy = depth (Y dimension in meters)
    sz = height (Z dimension in meters)
    u0, v0 = origin of unwrap on 64x64 skin
    dx, dy, dz = pixel dimensions (dx: X pixels, dy: Z/height pixels, dz: Y/depth pixels)
    pivot_z: "center" (-sz/2..sz/2), "bottom" (0..sz), "top" (-sz..0)
    """
    mesh = bpy.data.meshes.new(name)
    hx, hy, hz = sx / 2.0, sy / 2.0, sz / 2.0
    
    if pivot_z == "bottom":
        z_min, z_max = 0.0, sz
    elif pivot_z == "top":
        z_min, z_max = -sz, 0.0
    else:  # center
        z_min, z_max = -hz, hz
        
    verts = [
        # 0: Front-Bottom-Left (-X, -Y, z_min)
        (-hx, -hy, z_min),
        # 1: Front-Bottom-Right (+X, -Y, z_min)
        (+hx, -hy, z_min),
        # 2: Front-Top-Right (+X, -Y, z_max)
        (+hx, -hy, z_max),
        # 3: Front-Top-Left (-X, -Y, z_max)
        (-hx, -hy, z_max),
        # 4: Back-Bottom-Left (-X, +Y, z_min)
        (-hx, +hy, z_min),
        # 5: Back-Bottom-Right (+X, +Y, z_min)
        (+hx, +hy, z_min),
        # 6: Back-Top-Right (+X, +Y, z_max)
        (+hx, +hy, z_max),
        # 7: Back-Top-Left (-X, +Y, z_max)
        (-hx, +hy, z_max)
    ]
    
    # Counter-clockwise winding seen from outside (strictly outward normals):
    # Face 0: Front (-Y): (0, 1, 2, 3) -> Normal (0, -1, 0)
    # Face 1: Back (+Y):  (5, 4, 7, 6) -> Normal (0, +1, 0)
    # Face 2: Right (-X): (4, 0, 3, 7) -> Normal (-1, 0, 0) (Character's Right)
    # Face 3: Left (+X):  (1, 5, 6, 2) -> Normal (+1, 0, 0) (Character's Left)
    # Face 4: Top (+Z):   (3, 2, 6, 7) -> Normal (0, 0, +1)
    # Face 5: Bottom (-Z):(4, 5, 1, 0) -> Normal (0, 0, -1)
    faces = [
        (0, 1, 2, 3), # 0: Front (-Y)
        (5, 4, 7, 6), # 1: Back (+Y)
        (4, 0, 3, 7), # 2: Right (-X)
        (1, 5, 6, 2), # 3: Left (+X)
        (3, 2, 6, 7), # 4: Top (+Z)
        (4, 5, 1, 0)  # 5: Bottom (-Z)
    ]
    
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    
    # UV Coordinates
    def uv_pt(px, py):
        return (px / tex_w, 1.0 - (py / tex_h))
        
    # Standard Minecraft unwrap layout:
    # Right: (u0, v0 + dz) to (u0 + dz, v0 + dz + dy)
    # Front: (u0 + dz, v0 + dz) to (u0 + dz + dx, v0 + dz + dy)
    # Left:  (u0 + dz + dx, v0 + dz) to (u0 + 2*dz + dx, v0 + dz + dy)
    # Back:  (u0 + 2*dz + dx, v0 + dz) to (u0 + 2*dz + 2*dx, v0 + dz + dy)
    # Top:   (u0 + dz, v0) to (u0 + dz + dx, v0 + dz)
    # Bottom:(u0 + dz + dx, v0) to (u0 + 2*dz + dx, v0 + dz)
    
    front_uv = [
        uv_pt(u0 + dz, v0 + dz + dy),
        uv_pt(u0 + dz + dx, v0 + dz + dy),
        uv_pt(u0 + dz + dx, v0 + dz),
        uv_pt(u0 + dz, v0 + dz)
    ]
    back_uv = [
        uv_pt(u0 + 2*dz + dx, v0 + dz + dy),
        uv_pt(u0 + 2*dz + 2*dx, v0 + dz + dy),
        uv_pt(u0 + 2*dz + 2*dx, v0 + dz),
        uv_pt(u0 + 2*dz + dx, v0 + dz)
    ]
    right_uv = [
        uv_pt(u0, v0 + dz + dy),
        uv_pt(u0 + dz, v0 + dz + dy),
        uv_pt(u0 + dz, v0 + dz),
        uv_pt(u0, v0 + dz)
    ]
    left_uv = [
        uv_pt(u0 + dz + dx, v0 + dz + dy),
        uv_pt(u0 + 2*dz + dx, v0 + dz + dy),
        uv_pt(u0 + 2*dz + dx, v0 + dz),
        uv_pt(u0 + dz + dx, v0 + dz)
    ]
    top_uv = [
        uv_pt(u0 + dz, v0 + dz),
        uv_pt(u0 + dz + dx, v0 + dz),
        uv_pt(u0 + dz + dx, v0),
        uv_pt(u0 + dz, v0)
    ]
    bottom_uv = [
        uv_pt(u0 + dz + dx, v0),
        uv_pt(u0 + 2*dz + dx, v0),
        uv_pt(u0 + 2*dz + dx, v0 + dz),
        uv_pt(u0 + dz + dx, v0 + dz)
    ]
    
    uv_layer = mesh.uv_layers.new(name="UVMap")
    face_uvs = [front_uv, back_uv, right_uv, left_uv, top_uv, bottom_uv]
    
    for f_idx, poly in enumerate(mesh.polygons):
        uvs = face_uvs[f_idx]
        for i, loop_idx in enumerate(poly.loop_indices):
            uv_layer.data[loop_idx].uv = uvs[i]
            
    if mat:
        mesh.materials.append(mat)
        
    return mesh


def create_minecraft_limb_mesh(
    name: str,
    sx: float, sy: float, sz: float,
    u0: int, v0: int,
    dx: int, dy: int, dz: int,
    part: str = "upper",
    pivot_z: str = "top",
    tex_w: int = 64, tex_h: int = 64,
    mat: 'bpy.types.Material' = None
) -> 'bpy.types.Mesh':
    """
    Creates pixel-perfect Minecraft limb geometry partitioned into Upper (Shoulder/Thigh)
    or Lower (Forearm/Calf) segments while preserving exact 6-sided UV unwrap mapping.
    """
    mesh = bpy.data.meshes.new(name)
    hx, hy = sx / 2.0, sy / 2.0
    
    if pivot_z == "bottom":
        z_min, z_max = 0.0, sz
    elif pivot_z == "top":
        z_min, z_max = -sz, 0.0
    else:
        z_min, z_max = -sz / 2.0, sz / 2.0
        
    verts = [
        (-hx, -hy, z_min), (+hx, -hy, z_min), (+hx, -hy, z_max), (-hx, -hy, z_max),
        (-hx, +hy, z_min), (+hx, +hy, z_min), (+hx, +hy, z_max), (-hx, +hy, z_max)
    ]
    faces = [
        (0, 1, 2, 3), # 0: Front (-Y)
        (5, 4, 7, 6), # 1: Back (+Y)
        (4, 0, 3, 7), # 2: Right (-X)
        (1, 5, 6, 2), # 3: Left (+X)
        (3, 2, 6, 7), # 4: Top (+Z)
        (4, 5, 1, 0)  # 5: Bottom (-Z)
    ]
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    
    def uv_pt(px, py):
        return (px / tex_w, 1.0 - (py / tex_h))
        
    half_dy = dy // 2
    if part == "upper":
        v_start = v0 + dz
        v_end = v0 + dz + half_dy
    else:  # lower / forearm / calf
        v_start = v0 + dz + half_dy
        v_end = v0 + dz + dy
        
    front_uv = [
        uv_pt(u0 + dz, v_end),
        uv_pt(u0 + dz + dx, v_end),
        uv_pt(u0 + dz + dx, v_start),
        uv_pt(u0 + dz, v_start)
    ]
    back_uv = [
        uv_pt(u0 + 2*dz + dx, v_end),
        uv_pt(u0 + 2*dz + 2*dx, v_end),
        uv_pt(u0 + 2*dz + 2*dx, v_start),
        uv_pt(u0 + 2*dz + dx, v_start)
    ]
    right_uv = [
        uv_pt(u0, v_end),
        uv_pt(u0 + dz, v_end),
        uv_pt(u0 + dz, v_start),
        uv_pt(u0, v_start)
    ]
    left_uv = [
        uv_pt(u0 + dz + dx, v_end),
        uv_pt(u0 + 2*dz + dx, v_end),
        uv_pt(u0 + 2*dz + dx, v_start),
        uv_pt(u0 + dz + dx, v_start)
    ]
    top_uv = [
        uv_pt(u0 + dz, v0 + dz),
        uv_pt(u0 + dz + dx, v0 + dz),
        uv_pt(u0 + dz + dx, v0),
        uv_pt(u0 + dz, v0)
    ]
    bottom_uv = [
        uv_pt(u0 + dz + dx, v0),
        uv_pt(u0 + 2*dz + dx, v0),
        uv_pt(u0 + 2*dz + dx, v0 + dz),
        uv_pt(u0 + dz + dx, v0 + dz)
    ]
    
    uv_layer = mesh.uv_layers.new(name="UVMap")
    face_uvs = [front_uv, back_uv, right_uv, left_uv, top_uv, bottom_uv]
    for f_idx, poly in enumerate(mesh.polygons):
        uvs = face_uvs[f_idx]
        for i, loop_idx in enumerate(poly.loop_indices):
            uv_layer.data[loop_idx].uv = uvs[i]
            
    if mat:
        mesh.materials.append(mat)
    return mesh


def apply_standard_cube_uv(mesh: 'bpy.types.Mesh'):
    """Maps full (0,0)-(1,1) UV coordinates to all 6 faces of a standard 1x1x1 block."""
    uv_layer = mesh.uv_layers.active or mesh.uv_layers.new(name="UVMap")
    standard_quad = [(0.0, 0.0), (1.0, 0.0), (1.0, 1.0), (0.0, 1.0)]
    for poly in mesh.polygons:
        for i, loop_idx in enumerate(poly.loop_indices):
            uv_layer.data[loop_idx].uv = standard_quad[i]


# -----------------------------------------------------------------------------
# Minecraft Voxel Block Builder
# -----------------------------------------------------------------------------
def build_minecraft_block(scene, block_type: str, x: float, y: float, z: float, collection=None) -> 'bpy.types.Object':
    """
    Instantiates a 3D Minecraft block at coordinate (x, y, z) with proper UV and textures.
    """
    mesh = bpy.data.meshes.new(f"mesh_{block_type}")
    hx = hy = hz = 0.5
    verts = [
        (-hx, -hy, -hz), (+hx, -hy, -hz), (+hx, -hy, +hz), (-hx, -hy, +hz),
        (-hx, +hy, -hz), (+hx, +hy, -hz), (+hx, +hy, +hz), (-hx, +hy, +hz)
    ]
    faces = [
        (0, 1, 2, 3), # Front (-Y)
        (5, 4, 7, 6), # Back (+Y)
        (4, 0, 3, 7), # Right (-X)
        (1, 5, 6, 2), # Left (+X)
        (3, 2, 6, 7), # Top (+Z)
        (4, 5, 1, 0)  # Bottom (-Z)
    ]
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    apply_standard_cube_uv(mesh)
    
    obj = bpy.data.objects.new(f"{block_type}_{int(x)}_{int(y)}_{int(z)}", mesh)
    obj.location = (x, y, z)
    
    target_col = collection or bpy.context.collection
    target_col.objects.link(obj)

    # Material assignments
    if block_type == "grass":
        top_tex = resolve_block_texture("grass_block_top.png")
        side_tex = resolve_block_texture("grass_block_side.png")
        bot_tex = resolve_block_texture("dirt.png")

        # Grass top in vanilla Minecraft textures is grayscale; apply vibrant plains green tint
        m_top = get_or_create_texture_material(
            "mat_grass_top", top_tex, tint_color=(0.45, 0.92, 0.25, 1.0)
        )
        m_side = get_or_create_texture_material("mat_grass_side", side_tex)
        m_bot = get_or_create_texture_material("mat_dirt", bot_tex)

        mesh.materials.append(m_top)   # 0
        mesh.materials.append(m_side)  # 1
        mesh.materials.append(m_bot)   # 2

        # Face 4 is Top (+Z), Face 5 is Bottom (-Z), Faces 0..3 are sides
        for p in mesh.polygons:
            if p.normal[2] > 0.5:
                p.material_index = 0
            elif p.normal[2] < -0.5:
                p.material_index = 2
            else:
                p.material_index = 1

    elif block_type == "oak_leaves":
        tex = resolve_block_texture("oak_leaves.png")
        m = get_or_create_texture_material(
            "mat_oak_leaves", tex, tint_color=(0.30, 0.80, 0.20, 1.0), roughness=0.82
        )
        mesh.materials.append(m)

    elif block_type == "water":
        tex = resolve_block_texture("water_still.png")
        m = get_or_create_texture_material(
            "mat_water", tex, is_emissive=True, emission_strength=0.25,
            tint_color=(0.14, 0.62, 1.0, 1.0), roughness=0.12
        )
        mesh.materials.append(m)

    elif block_type == "tnt":
        top_tex = resolve_block_texture("tnt_top.png")
        side_tex = resolve_block_texture("tnt_side.png")
        m_top = get_or_create_texture_material("mat_tnt_top", top_tex)
        m_side = get_or_create_texture_material("mat_tnt_side", side_tex)
        mesh.materials.append(m_top)
        mesh.materials.append(m_side)
        for p in mesh.polygons:
            if abs(p.normal[2]) > 0.5:
                p.material_index = 0
            else:
                p.material_index = 1

    elif block_type == "diamond_ore":
        tex = resolve_block_texture("diamond_ore.png")
        m = get_or_create_texture_material(
            "mat_diamond_ore", tex, is_emissive=True, emission_strength=0.25, roughness=0.55
        )
        mesh.materials.append(m)

    elif block_type == "diamond_block":
        tex = resolve_block_texture("water_still.png")
        m = get_or_create_texture_material(
            "mat_diamond_block", tex,
            is_emissive=True, emission_strength=0.75,
            tint_color=(0.10, 0.88, 0.98, 1.0), roughness=0.18
        )
        mesh.materials.append(m)

    elif block_type == "gold_block":
        tex = resolve_block_texture("water_still.png")
        m = get_or_create_texture_material(
            "mat_gold_block", tex,
            is_emissive=True, emission_strength=0.75,
            tint_color=(1.0, 0.78, 0.08, 1.0), roughness=0.18
        )
        mesh.materials.append(m)

    elif block_type == "sand":
        tex = resolve_block_texture("sand.png")
        m = get_or_create_texture_material(
            "mat_sand_warm", tex,
            tint_color=(1.0, 0.88, 0.48, 1.0), roughness=0.75
        )
        mesh.materials.append(m)

    elif block_type == "nether_portal":
        tex = resolve_block_texture("water_still.png")
        m = get_or_create_texture_material(
            "mat_nether_portal", tex,
            is_emissive=True, emission_strength=0.95,
            tint_color=(0.58, 0.05, 0.92, 1.0), roughness=0.15
        )
        mesh.materials.append(m)

    elif block_type == "cactus":
        tex = resolve_block_texture("oak_log.png")
        m = get_or_create_texture_material(
            "mat_cactus", tex,
            tint_color=(0.14, 0.65, 0.18, 1.0), roughness=0.72
        )
        mesh.materials.append(m)
        obj.scale = (0.88, 0.88, 1.0)

    elif block_type == "brick_wall":
        tex = resolve_block_texture("cobblestone.png")
        m = get_or_create_texture_material(
            "mat_brick_wall", tex,
            tint_color=(0.85, 0.32, 0.22, 1.0), roughness=0.65
        )
        mesh.materials.append(m)

    elif block_type == "lava":
        tex = resolve_block_texture("lava_still.png")
        m = get_or_create_texture_material("mat_lava", tex, is_emissive=True, emission_strength=3.5)
        mesh.materials.append(m)

    elif block_type == "redstone_lamp":
        tex = resolve_block_texture("redstone_lamp_on.png")
        m = get_or_create_texture_material("mat_redstone_lamp", tex, is_emissive=True, emission_strength=2.2)
        mesh.materials.append(m)

    elif block_type == "glowstone":
        tex = resolve_block_texture("glowstone.png")
        m = get_or_create_texture_material("mat_glowstone", tex, is_emissive=True, emission_strength=2.0)
        mesh.materials.append(m)

    elif block_type == "sea_lantern":
        tex = resolve_block_texture("sea_lantern.png")
        m = get_or_create_texture_material("mat_sea_lantern", tex, is_emissive=True, emission_strength=2.0)
        mesh.materials.append(m)

    else:
        tex_filename = f"{block_type}.png"
        tex = resolve_block_texture(tex_filename)
        m = get_or_create_texture_material(f"mat_{block_type}", tex)
        mesh.materials.append(m)

    return obj


# -----------------------------------------------------------------------------
# 3D Character Rigging & Rigid Hierarchies
# -----------------------------------------------------------------------------
def animate_lip_sync(mouth_obj: 'bpy.types.Object', speech_frames: list, closed_scale: float = 0.1, open_scale: float = 1.15):
    """Animates mouth opening/closing synchronously with dialogue syllable frames."""
    mouth_obj.scale = (1.0, 1.0, closed_scale)
    mouth_obj.keyframe_insert('scale', frame=1)
    for s_start, s_end in speech_frames:
        dur = max(2, s_end - s_start)
        mid = s_start + dur // 2
        mouth_obj.scale = (1.0, 1.0, closed_scale)
        mouth_obj.keyframe_insert('scale', frame=max(1, s_start - 1))
        mouth_obj.scale = (1.1, 1.0, open_scale)
        mouth_obj.keyframe_insert('scale', frame=mid)
        mouth_obj.scale = (1.0, 1.0, closed_scale)
        mouth_obj.keyframe_insert('scale', frame=s_end + 1)


def animate_eye_blinks(eyelids: list, total_frames: int, interval_frames: int = 75, blink_duration: int = 4):
    """Adds natural cartoon eye blinks across the scene timeline."""
    for lid in eyelids:
        lid.scale = (1.0, 1.0, 0.001)
        lid.keyframe_insert('scale', frame=1)
        for f in range(interval_frames, total_frames, interval_frames):
            lid.scale = (1.0, 1.0, 0.001)
            lid.keyframe_insert('scale', frame=max(1, f - 1))
            lid.scale = (1.0, 1.0, 1.0)
            lid.keyframe_insert('scale', frame=f + blink_duration // 2)
            lid.scale = (1.0, 1.0, 0.001)
            lid.keyframe_insert('scale', frame=f + blink_duration)


def build_humanoid_character(
    name: str,
    skin_path: str,
    location=(0.0, 0.0, 0.0),
    rotation=(0.0, 0.0, 0.0),
    is_herobrine: bool = False,
    skin_tone_color=(0.74, 0.55, 0.42, 1.0)
) -> dict:
    """
    Builds an authentic Bendy-Limb humanoid Minecraft character with:
    1. Upper Arm + Forearm articulated elbow joints
    2. Thigh + Calf articulated knee joints
    3. Facial Rig with mouth overlay (viseme lip-sync) and eyelid overlays (blinking/startled expressions)
    4. Full backward-compatible dictionary mapping (arm_r, arm_l, leg_r, leg_l)
    """
    col = bpy.data.collections.new(name)
    bpy.context.scene.collection.children.link(col)
    
    # 1. Root Empty
    root_obj = bpy.data.objects.new(f"{name}_Root", None)
    root_obj.location = location
    root_obj.rotation_euler = rotation
    col.objects.link(root_obj)
    
    # Material
    skin_mat = get_or_create_texture_material(f"mat_{name}_skin", skin_path)
    
    # 2. Torso Object (Parent is Root)
    # Dimensions: 0.50m wide (X) x 0.25m deep (Y) x 0.75m tall (Z)
    # Texture: (16, 16), dx=8, dy=12, dz=4
    m_torso = create_minecraft_box_mesh(
        f"{name}_MeshTorso", 0.50, 0.25, 0.75, 16, 16, 8, 12, 4,
        pivot_z="center", mat=skin_mat
    )
    o_torso = bpy.data.objects.new(f"{name}_Torso", m_torso)
    o_torso.location = (0.0, 0.0, 1.125)
    o_torso.parent = root_obj
    col.objects.link(o_torso)
    
    # 3. Head Object (Parent is Torso)
    # Dimensions: 0.50m x 0.50m x 0.50m (8x8x8 pixels)
    # Origin at neck (bottom of head, pivot_z="bottom")
    # Location relative to Torso: (0.0, 0.0, 0.375) -> top of torso!
    m_head = create_minecraft_box_mesh(
        f"{name}_MeshHead", 0.50, 0.50, 0.50, 0, 0, 8, 8, 8,
        pivot_z="bottom", mat=skin_mat
    )
    o_head = bpy.data.objects.new(f"{name}_Head", m_head)
    o_head.location = (0.0, 0.0, 0.375)
    o_head.parent = o_torso
    col.objects.link(o_head)
    
    # 3a. Facial Rig: Mouth Overlay (viseme lip-sync)
    mouth_mat = create_solid_color_material(f"mat_{name}_mouth", color=(0.18, 0.06, 0.06, 1.0))
    m_mouth = create_minecraft_box_mesh(f"{name}_MeshMouth", 0.14, 0.005, 0.05, 0, 0, 1, 1, 1, pivot_z="center", mat=mouth_mat)
    o_mouth = bpy.data.objects.new(f"{name}_Mouth", m_mouth)
    o_mouth.location = (0.0, -0.252, 0.095)
    o_mouth.parent = o_head
    o_mouth.scale = (1.0, 1.0, 0.1) # Resting closed
    col.objects.link(o_mouth)
    
    # 3b. Facial Rig: Eyelid Overlays (eye blinking)
    eyelid_mat = create_solid_color_material(f"mat_{name}_eyelid", color=skin_tone_color)
    eyelids = []
    for side, x in [("R", -0.095), ("L", 0.095)]:
        m_lid = create_minecraft_box_mesh(f"{name}_MeshEyelid{side}", 0.075, 0.005, 0.075, 0, 0, 1, 1, 1, pivot_z="top", mat=eyelid_mat)
        o_lid = bpy.data.objects.new(f"{name}_Eyelid{side}", m_lid)
        o_lid.location = (x, -0.2525, 0.255) # Top of eye socket
        o_lid.scale = (1.0, 1.0, 0.001)     # Fully open by default
        o_lid.parent = o_head
        col.objects.link(o_lid)
        eyelids.append(o_lid)
        
    # Glowing white eyes for Herobrine
    if is_herobrine:
        eye_mat = create_solid_color_material("mat_herobrine_eyes", color=(1.0, 1.0, 1.0, 1.0), is_emissive=True, emission_strength=8.0)
        m_eye_r = create_minecraft_box_mesh(f"{name}_EyeR", 0.065, 0.01, 0.065, 0, 0, 1, 1, 1, pivot_z="center", mat=eye_mat)
        o_eye_r = bpy.data.objects.new(f"{name}_EyeR", m_eye_r)
        o_eye_r.location = (-0.095, -0.252, 0.22)
        o_eye_r.parent = o_head
        col.objects.link(o_eye_r)
        
        m_eye_l = create_minecraft_box_mesh(f"{name}_EyeL", 0.065, 0.01, 0.065, 0, 0, 1, 1, 1, pivot_z="center", mat=eye_mat)
        o_eye_l = bpy.data.objects.new(f"{name}_EyeL", m_eye_l)
        o_eye_l.location = (0.095, -0.252, 0.22)
        o_eye_l.parent = o_head
        col.objects.link(o_eye_l)
        
        # Eye glow point light
        eye_light = bpy.data.lights.new(f"{name}_EyeLight", 'POINT')
        eye_light.color = (1.0, 1.0, 1.0)
        eye_light.energy = 40.0
        eye_light_obj = bpy.data.objects.new(f"{name}_EyeLight", eye_light)
        eye_light_obj.location = (0.0, -0.35, 0.22)
        eye_light_obj.parent = o_head
        col.objects.link(eye_light_obj)

    # 4. Right Arm: Upper Arm + Forearm (Bendy Elbow)
    m_arm_r_up = create_minecraft_limb_mesh(
        f"{name}_MeshArmR_Up", 0.23, 0.23, 0.375, 40, 16, 4, 12, 4,
        part="upper", pivot_z="top", mat=skin_mat
    )
    o_arm_r_up = bpy.data.objects.new(f"{name}_ArmR_Upper", m_arm_r_up)
    o_arm_r_up.location = (-0.395, 0.0, 0.375)
    o_arm_r_up.rotation_euler = (0.0, math.radians(-3.0), 0.0)
    o_arm_r_up.parent = o_torso
    col.objects.link(o_arm_r_up)

    m_arm_r_fore = create_minecraft_limb_mesh(
        f"{name}_MeshArmR_Fore", 0.23, 0.23, 0.375, 40, 16, 4, 12, 4,
        part="lower", pivot_z="top", mat=skin_mat
    )
    o_arm_r_fore = bpy.data.objects.new(f"{name}_ArmR_Forearm", m_arm_r_fore)
    o_arm_r_fore.location = (0.0, 0.0, -0.375) # Elbow joint
    o_arm_r_fore.parent = o_arm_r_up
    col.objects.link(o_arm_r_fore)

    # 5. Left Arm: Upper Arm + Forearm (Bendy Elbow)
    m_arm_l_up = create_minecraft_limb_mesh(
        f"{name}_MeshArmL_Up", 0.23, 0.23, 0.375, 32, 48, 4, 12, 4,
        part="upper", pivot_z="top", mat=skin_mat
    )
    o_arm_l_up = bpy.data.objects.new(f"{name}_ArmL_Upper", m_arm_l_up)
    o_arm_l_up.location = (0.395, 0.0, 0.375)
    o_arm_l_up.rotation_euler = (0.0, math.radians(3.0), 0.0)
    o_arm_l_up.parent = o_torso
    col.objects.link(o_arm_l_up)

    m_arm_l_fore = create_minecraft_limb_mesh(
        f"{name}_MeshArmL_Fore", 0.23, 0.23, 0.375, 32, 48, 4, 12, 4,
        part="lower", pivot_z="top", mat=skin_mat
    )
    o_arm_l_fore = bpy.data.objects.new(f"{name}_ArmL_Forearm", m_arm_l_fore)
    o_arm_l_fore.location = (0.0, 0.0, -0.375) # Elbow joint
    o_arm_l_fore.parent = o_arm_l_up
    col.objects.link(o_arm_l_fore)

    # 6. Right Leg: Thigh + Calf (Bendy Knee)
    m_leg_r_thigh = create_minecraft_limb_mesh(
        f"{name}_MeshLegR_Thigh", 0.22, 0.22, 0.375, 0, 16, 4, 12, 4,
        part="upper", pivot_z="top", mat=skin_mat
    )
    o_leg_r_thigh = bpy.data.objects.new(f"{name}_LegR_Thigh", m_leg_r_thigh)
    o_leg_r_thigh.location = (-0.14, 0.0, -0.375)
    o_leg_r_thigh.parent = o_torso
    col.objects.link(o_leg_r_thigh)

    m_leg_r_calf = create_minecraft_limb_mesh(
        f"{name}_MeshLegR_Calf", 0.22, 0.22, 0.375, 0, 16, 4, 12, 4,
        part="lower", pivot_z="top", mat=skin_mat
    )
    o_leg_r_calf = bpy.data.objects.new(f"{name}_LegR_Calf", m_leg_r_calf)
    o_leg_r_calf.location = (0.0, 0.0, -0.375) # Knee joint
    o_leg_r_calf.parent = o_leg_r_thigh
    col.objects.link(o_leg_r_calf)

    # 7. Left Leg: Thigh + Calf (Bendy Knee)
    m_leg_l_thigh = create_minecraft_limb_mesh(
        f"{name}_MeshLegL_Thigh", 0.22, 0.22, 0.375, 16, 48, 4, 12, 4,
        part="upper", pivot_z="top", mat=skin_mat
    )
    o_leg_l_thigh = bpy.data.objects.new(f"{name}_LegL_Thigh", m_leg_l_thigh)
    o_leg_l_thigh.location = (0.14, 0.0, -0.375)
    o_leg_l_thigh.parent = o_torso
    col.objects.link(o_leg_l_thigh)

    m_leg_l_calf = create_minecraft_limb_mesh(
        f"{name}_MeshLegL_Calf", 0.22, 0.22, 0.375, 16, 48, 4, 12, 4,
        part="lower", pivot_z="top", mat=skin_mat
    )
    o_leg_l_calf = bpy.data.objects.new(f"{name}_LegL_Calf", m_leg_l_calf)
    o_leg_l_calf.location = (0.0, 0.0, -0.375) # Knee joint
    o_leg_l_calf.parent = o_leg_l_thigh
    col.objects.link(o_leg_l_calf)

    return {
        "root": root_obj,
        "torso": o_torso,
        "head": o_head,
        # Backward compatibility aliases:
        "arm_r": o_arm_r_up,
        "arm_l": o_arm_l_up,
        "leg_r": o_leg_r_thigh,
        "leg_l": o_leg_l_thigh,
        # Explicit bendy limb accessors:
        "arm_r_upper": o_arm_r_up,
        "arm_r_forearm": o_arm_r_fore,
        "arm_l_upper": o_arm_l_up,
        "arm_l_forearm": o_arm_l_fore,
        "leg_r_thigh": o_leg_r_thigh,
        "leg_r_calf": o_leg_r_calf,
        "leg_l_thigh": o_leg_l_thigh,
        "leg_l_calf": o_leg_l_calf,
        # Facial rig accessors:
        "mouth": o_mouth,
        "eyelid_r": eyelids[0],
        "eyelid_l": eyelids[1],
        "eyelids": eyelids,
        "collection": col
    }


def build_creeper_character(
    name: str,
    skin_path: str,
    location=(0.0, 0.0, 0.0),
    rotation=(0.0, 0.0, 0.0)
) -> dict:
    """
    Builds an articulable 3D Creeper with Head, Body, and 4 Legs rigidly parented:
    Root Empty -> Body -> Head, 4 Legs (Front-Left, Front-Right, Back-Left, Back-Right).
    Legs are separated with clear gaps and black toes on feet.
    """
    col = bpy.data.collections.new(name)
    bpy.context.scene.collection.children.link(col)
    
    root_obj = bpy.data.objects.new(f"{name}_Root", None)
    root_obj.location = location
    root_obj.rotation_euler = rotation
    col.objects.link(root_obj)
    
    skin_mat = get_or_create_texture_material(f"mat_{name}_skin", skin_path)
    
    # Body: 0.50m wide x 0.25m deep x 0.75m tall, center at 0.775
    m_body = create_minecraft_box_mesh(
        f"{name}_MeshBody", 0.50, 0.25, 0.75, 16, 16, 8, 12, 4,
        pivot_z="center", mat=skin_mat
    )
    o_body = bpy.data.objects.new(f"{name}_Body", m_body)
    o_body.location = (0.0, 0.0, 0.775)
    o_body.parent = root_obj
    col.objects.link(o_body)
    
    # Head: 0.50m x 0.50m x 0.50m (8x8x8), origin at neck (pivot_z="bottom")
    m_head = create_minecraft_box_mesh(
        f"{name}_MeshHead", 0.50, 0.50, 0.50, 0, 0, 8, 8, 8,
        pivot_z="bottom", mat=skin_mat
    )
    o_head = bpy.data.objects.new(f"{name}_Head", m_head)
    o_head.location = (0.0, 0.0, 0.375)
    o_head.parent = o_body
    col.objects.link(o_head)
    
    # 4 Legs: 0.22m x 0.22m x 0.40m each with distinct front/back protrusion
    legs_cfg = [
        ('leg_fl', (0.14, -0.16, -0.375)),
        ('leg_fr', (-0.14, -0.16, -0.375)),
        ('leg_bl', (0.14, 0.16, -0.375)),
        ('leg_br', (-0.14, 0.16, -0.375))
    ]
    limbs = {}
    for leg_name, leg_pos in legs_cfg:
        m_leg = create_minecraft_box_mesh(
            f"{name}_Mesh_{leg_name}", 0.22, 0.22, 0.40, 0, 16, 4, 6, 4,
            pivot_z="top", mat=skin_mat
        )
        o_leg = bpy.data.objects.new(f"{name}_{leg_name}", m_leg)
        o_leg.location = leg_pos
        o_leg.parent = o_body
        col.objects.link(o_leg)
        limbs[leg_name] = o_leg
        
    return {
        "root": root_obj,
        "body": o_body,
        "head": o_head,
        "limbs": limbs,
        "collection": col
    }


def equip_diamond_pickaxe(char_dict: dict, arm_name: str = "arm_r") -> 'bpy.types.Object':
    """
    Procedurally builds an authentic Minecraft 3D Diamond Pickaxe and mounts it rigidly
    to the character's right hand oriented 45 degrees forward.
    - Brown wooden handle: exactly 0.62m long (from z=-0.16 to z=+0.46)
    - Curved cyan glowing pickaxe blade symmetric on both sides (span: 0.44m, z=0.32 to 0.49)
    - Hand grip center at local (0, 0, 0) eliminating all wrist penetration
    """
    verts = []
    faces = []
    mat_indices = []

    def add_box(x0: float, y0: float, z0: float, x1: float, y1: float, z1: float, mat_idx: int):
        base_idx = len(verts)
        v = [
            (x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0),
            (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)
        ]
        verts.extend(v)
        f = [
            (base_idx + 0, base_idx + 1, base_idx + 2, base_idx + 3), # Bottom (-Z)
            (base_idx + 4, base_idx + 7, base_idx + 6, base_idx + 5), # Top (+Z)
            (base_idx + 0, base_idx + 4, base_idx + 5, base_idx + 1), # Front (-Y)
            (base_idx + 2, base_idx + 6, base_idx + 7, base_idx + 3), # Back (+Y)
            (base_idx + 1, base_idx + 5, base_idx + 6, base_idx + 2), # Right (+X)
            (base_idx + 3, base_idx + 7, base_idx + 4, base_idx + 0), # Left (-X)
        ]
        faces.extend(f)
        mat_indices.extend([mat_idx] * 6)

    # 1. Wooden handle: 0.62m long, 0.04m x 0.04m cross-section
    # Grip point at z=0.0m. Extends -0.16m downward through palm, +0.46m upward to head.
    add_box(-0.02, -0.02, -0.16, 0.02, 0.02, 0.46, 0)

    # 2. Minecraft Diamond Pickaxe Head (Curved Cyan Glowing Blade, symmetric on X):
    # 2a. Center mount over handle top:
    add_box(-0.035, -0.025, 0.43, 0.035, 0.025, 0.49, 1)

    # 2b. Horizontal crossbar wings (inner blade):
    add_box(0.035, -0.025, 0.43, 0.11, 0.025, 0.49, 1)
    add_box(-0.11, -0.025, 0.43, -0.035, 0.025, 0.49, 1)

    # 2c. Downward curved steps (mid blade):
    add_box(0.11, -0.025, 0.39, 0.17, 0.025, 0.46, 1)
    add_box(-0.17, -0.025, 0.39, -0.11, 0.025, 0.46, 1)

    # 2d. Curved sharp beak tips (outer downward hooks):
    add_box(0.17, -0.025, 0.32, 0.22, 0.025, 0.41, 1)
    add_box(-0.22, -0.025, 0.32, -0.17, 0.025, 0.41, 1)

    mesh = bpy.data.meshes.new("DiamondPickaxeMesh")
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    apply_standard_cube_uv(mesh)

    # Materials: Slot 0 = Brown Wood, Slot 1 = Emissive Cyan Diamond
    mat_handle = create_solid_color_material("mat_pickaxe_handle", color=(0.42, 0.26, 0.14, 1.0), is_emissive=False)
    mat_blade = create_solid_color_material("mat_pickaxe_cyan", color=(0.12, 0.85, 0.95, 1.0), is_emissive=True, emission_strength=3.0)
    mesh.materials.append(mat_handle)
    mesh.materials.append(mat_blade)

    for poly, mat_idx in zip(mesh.polygons, mat_indices):
        poly.material_index = mat_idx

    pick_obj = bpy.data.objects.new("DiamondPickaxe", mesh)
    char_dict["collection"].objects.link(pick_obj)

    # Mount to forearm if bendy limbs enabled, else fallback to full arm
    if arm_name in ("arm_r", "arm_r_upper") and "arm_r_forearm" in char_dict:
        parent_obj = char_dict["arm_r_forearm"]
        mount_loc = (0.0, -0.10, -0.34)
    else:
        parent_obj = char_dict[arm_name]
        mount_loc = (0.0, -0.10, -0.70)

    pick_obj.parent = parent_obj
    pick_obj.location = mount_loc
    # Point blade outward (-Y / away from body & face) so arm swings never clip the head
    pick_obj.rotation_euler = (math.radians(-75), 0, 0)
    return pick_obj


# -----------------------------------------------------------------------------
# Lighting, World Shaders & Vertical Camera Factory
# -----------------------------------------------------------------------------
def setup_lighting(
    scene,
    sun_color=(1.0, 0.96, 0.88),
    sun_energy=4.8,
    sun_angle=(-48, 28, -15),
    point_lights=None,
    sky_color=(0.16, 0.58, 0.98, 1.0),
    horizon_color=(0.62, 0.88, 1.0, 1.0),
    sky_strength=1.25,
    fill_pos=(0.0, -4.0, 2.2),
    fill_energy=220.0,
    fill_color=(1.0, 1.0, 1.0),
    area_bounce_energy=145.0
):
    """
    Sets up vibrant Minecraft shader-inspired illumination with a gradient sky dome,
    directional sunlight, front character fill light, and soft rim/bounce fill.
    """
    effective_sun_energy = max(4.0, float(sun_energy))
    effective_sky_strength = max(1.0, float(sky_strength))

    # 1. World Gradient Sky Shader (horizon mist -> vibrant sky zenith)
    world = bpy.data.worlds.new("SkyWorld")
    scene.world = world
    wnodes = world.node_tree.nodes
    wlinks = world.node_tree.links
    wnodes.clear()
    w_out = wnodes.new('ShaderNodeOutputWorld')
    w_bg = wnodes.new('ShaderNodeBackground')
    w_bg.inputs['Strength'].default_value = effective_sky_strength

    w_texcoord = wnodes.new('ShaderNodeTexCoord')
    w_sep = wnodes.new('ShaderNodeSeparateXYZ')
    w_map = wnodes.new('ShaderNodeMapRange')
    w_map.inputs['From Min'].default_value = -0.05
    w_map.inputs['From Max'].default_value = 0.45
    w_map.clamp = True

    w_ramp = wnodes.new('ShaderNodeValToRGB')
    w_ramp.color_ramp.elements[0].position = 0.0
    w_ramp.color_ramp.elements[0].color = horizon_color
    w_ramp.color_ramp.elements[1].position = 1.0
    w_ramp.color_ramp.elements[1].color = sky_color

    wlinks.new(w_texcoord.outputs['Generated'], w_sep.inputs['Vector'])
    wlinks.new(w_sep.outputs['Z'], w_map.inputs['Value'])
    wlinks.new(w_map.outputs['Result'], w_ramp.inputs['Fac'])
    wlinks.new(w_ramp.outputs['Color'], w_bg.inputs['Color'])
    wlinks.new(w_bg.outputs['Background'], w_out.inputs['Surface'])

    # 2. Primary Sun Light
    sun_data = bpy.data.lights.new(name="SunLight", type='SUN')
    sun_data.color = sun_color
    sun_data.energy = effective_sun_energy
    sun_obj = bpy.data.objects.new(name="SunLight", object_data=sun_data)
    sun_obj.rotation_euler = (math.radians(sun_angle[0]), math.radians(sun_angle[1]), math.radians(sun_angle[2]))
    bpy.context.collection.objects.link(sun_obj)

    # 3. Dedicated Front Fill Light
    fill_data = bpy.data.lights.new(name="FrontFillLight", type='POINT')
    fill_data.color = fill_color
    fill_data.energy = fill_energy
    fill_data.shadow_soft_size = 1.5
    fill_obj = bpy.data.objects.new(name="FrontFillLight", object_data=fill_data)
    fill_obj.location = fill_pos
    bpy.context.collection.objects.link(fill_obj)

    # 3b. Secondary Bounce / Rim Area Light
    area_data = bpy.data.lights.new(name="BounceAreaLight", type='AREA')
    area_data.color = (0.92, 0.96, 1.0)
    area_data.energy = max(120.0, min(150.0, float(area_bounce_energy)))
    area_data.size = 6.0
    area_obj = bpy.data.objects.new(name="BounceAreaLight", object_data=area_data)
    area_obj.location = (0.0, 1.0, 0.0)
    area_obj.rotation_euler = (math.radians(-65), 0.0, 0.0)
    bpy.context.collection.objects.link(area_obj)

    # 4. Point Lights (portals, torches, lava, diamonds)
    if point_lights:
        for idx, pt_spec in enumerate(point_lights):
            if len(pt_spec) == 4:
                pos, color, energy, radius = pt_spec
            else:
                pos, color, energy = pt_spec
                radius = 1.2
            pt_data = bpy.data.lights.new(name=f"PointLight_{idx}", type='POINT')
            pt_data.color = color
            pt_data.energy = energy
            pt_data.shadow_soft_size = radius
            pt_obj = bpy.data.objects.new(name=f"PointLight_{idx}", object_data=pt_data)
            pt_obj.location = pos
            bpy.context.collection.objects.link(pt_obj)


def create_vertical_camera(lens=26.0) -> 'bpy.types.Object':
    """Creates a 9:16 vertical camera set as active scene camera."""
    cam_data = bpy.data.cameras.new("ShortsCamera")
    cam_data.lens = lens
    cam_data.sensor_fit = 'VERTICAL'
    cam_obj = bpy.data.objects.new("ShortsCamera", cam_data)
    bpy.context.collection.objects.link(cam_obj)
    bpy.context.scene.camera = cam_obj
    return cam_obj


def animate_camera_cuts(cam: 'bpy.types.Object', segments: list):
    """
    Applies snappy @hackkertop1vc-style camera cuts alternating Wide / Medium / Reaction / Tight shots.
    Each segment tuple: (f_start, f_end, loc_start, loc_end, target_start, target_end, lens)
    """
    cam_data = cam.data
    for f_start, f_end, loc_start, loc_end, tgt_start, tgt_end, lens in segments:
        v_loc_s = mathutils.Vector(loc_start)
        v_loc_e = mathutils.Vector(loc_end)
        v_tgt_s = mathutils.Vector(tgt_start)
        v_tgt_e = mathutils.Vector(tgt_end)
        span = max(1, f_end - f_start)
        for f in range(f_start, f_end + 1):
            t = (f - f_start) / float(span)
            loc = v_loc_s.lerp(v_loc_e, t)
            tgt = v_tgt_s.lerp(v_tgt_e, t)
            cam.location = loc
            cam.rotation_euler = (tgt - loc).to_track_quat('-Z', 'Y').to_euler()
            cam_data.lens = lens
            cam.keyframe_insert(data_path='location', frame=f)
            cam.keyframe_insert(data_path='rotation_euler', frame=f)
            cam_data.keyframe_insert(data_path='lens', frame=f)


def animate_walk_cycle(char_dict: dict, frame_start: int, frame_end: int, period: int = 14, swing_deg: float = 32.0):
    """Animates brisk energetic Minecraft walking/running limb swings."""
    arm_r = char_dict["arm_r"]
    arm_l = char_dict["arm_l"]
    leg_r = char_dict["leg_r"]
    leg_l = char_dict["leg_l"]
    for f in range(frame_start, frame_end + 1, period):
        arm_r.rotation_euler = (math.radians(-swing_deg), 0, 0)
        arm_l.rotation_euler = (math.radians(swing_deg), 0, 0)
        leg_r.rotation_euler = (math.radians(swing_deg), 0, 0)
        leg_l.rotation_euler = (math.radians(-swing_deg), 0, 0)
        for p in (arm_r, arm_l, leg_r, leg_l):
            p.keyframe_insert(data_path='rotation_euler', frame=f)
        mid = min(f + period // 2, frame_end)
        arm_r.rotation_euler = (math.radians(swing_deg), 0, 0)
        arm_l.rotation_euler = (math.radians(-swing_deg), 0, 0)
        leg_r.rotation_euler = (math.radians(-swing_deg), 0, 0)
        leg_l.rotation_euler = (math.radians(swing_deg), 0, 0)
        for p in (arm_r, arm_l, leg_r, leg_l):
            p.keyframe_insert(data_path='rotation_euler', frame=mid)


# -----------------------------------------------------------------------------
# HELPER: Voxel Props, Clouds, Trees, Nether Portal & Treasure Chest
# -----------------------------------------------------------------------------
def create_voxel_cube(name: str, size: float = 0.5, mat=None) -> 'bpy.types.Object':
    mesh = bpy.data.meshes.new(f"mesh_{name}")
    h = size / 2.0
    verts = [
        (-h, -h, -h), (+h, -h, -h), (+h, -h, +h), (-h, -h, +h),
        (-h, +h, -h), (+h, +h, -h), (+h, +h, +h), (-h, +h, +h)
    ]
    faces = [
        (0, 1, 2, 3), (5, 4, 7, 6), (4, 0, 3, 7),
        (1, 5, 6, 2), (3, 2, 6, 7), (4, 5, 1, 0)
    ]
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    apply_standard_cube_uv(mesh)
    obj = bpy.data.objects.new(name, mesh)
    if mat:
        mesh.materials.append(mat)
    bpy.context.collection.objects.link(obj)
    return obj


def build_sky_clouds_and_sun(scene, frame_end: int, sun_color=(1.0, 0.98, 0.75, 1.0)):
    """
    Builds authentic stepped Minecraft voxel clouds prominently visible in the upper 40%
    of the 9:16 vertical frame, drifting smoothly across the vibrant sky, plus a radiant Sun.
    """
    m_cloud = create_solid_color_material(
        "mat_mc_cloud", color=(1.0, 1.0, 1.0, 1.0),
        is_emissive=True, emission_strength=1.4, roughness=0.1
    )
    m_sun = create_solid_color_material(
        "mat_mc_sun", color=sun_color,
        is_emissive=True, emission_strength=4.5
    )

    # Radiant Minecraft Sun positioned in upper sky
    sun = create_voxel_cube("MinecraftSun", size=2.8, mat=m_sun)
    sun.location = (4.5, 14.5, 8.2)
    sun.scale = (1.0, 0.15, 1.0)

    # Multi-tier stepped 3D Minecraft cloud formations directly in the 9:16 camera frustum (Y=7.5..16.0, Z=4.8..9.2)
    # Each formation is built with compound stepped voxel slabs for canonical Minecraft cloud geometry!
    cloud_formations = [
        # 1. Front-Left stepped cloud (directly visible above bridge)
        (
            "Cloud_FL", (-6.5, 8.5, 5.2),
            [
                (0.0, 0.0, 0.0, 6.5, 2.2, 0.45),
                (1.8, 0.3, 0.0, 4.2, 1.6, 0.45),
                (-1.5, -0.2, 0.0, 3.2, 1.5, 0.45),
            ],
            1.8
        ),
        # 2. Monumental stepped cloud over and behind Nether Portal
        (
            "Cloud_Center_Portal", (0.5, 9.2, 5.9),
            [
                (0.0, 0.0, 0.0, 7.5, 2.4, 0.45),
                (2.2, -0.3, 0.0, 4.8, 1.8, 0.45),
                (-2.0, 0.2, 0.0, 3.8, 1.6, 0.45),
            ],
            -1.6
        ),
        # 3. Front-Right stepped cloud balancing the frame
        (
            "Cloud_FR", (7.2, 8.8, 5.4),
            [
                (0.0, 0.0, 0.0, 6.0, 2.0, 0.45),
                (-1.6, 0.2, 0.0, 4.0, 1.5, 0.45),
                (1.5, -0.2, 0.0, 3.5, 1.4, 0.45),
            ],
            1.5
        ),
        # 4. Mid-Sky Left sweeping cloud band
        (
            "Cloud_Mid_L", (-8.0, 12.5, 7.2),
            [
                (0.0, 0.0, 0.0, 8.2, 2.8, 0.50),
                (2.5, 0.4, 0.0, 5.0, 2.0, 0.50),
                (-2.2, -0.3, 0.0, 4.5, 1.8, 0.50),
            ],
            -1.9
        ),
        # 5. Mid-Sky Center high cloud slab
        (
            "Cloud_Mid_C", (2.0, 13.0, 7.8),
            [
                (0.0, 0.0, 0.0, 9.0, 2.8, 0.50),
                (-2.8, 0.3, 0.0, 5.5, 2.0, 0.50),
                (2.5, -0.2, 0.0, 4.8, 1.8, 0.50),
            ],
            1.7
        ),
        # 6. Mid-Sky Right cloud
        (
            "Cloud_Mid_R", (9.5, 12.2, 7.4),
            [
                (0.0, 0.0, 0.0, 7.0, 2.5, 0.50),
                (-2.0, -0.3, 0.0, 4.2, 1.8, 0.50),
            ],
            -1.4
        ),
        # 7. Far Horizon grand cloud layer
        (
            "Cloud_Far_Horizon", (-1.0, 16.0, 9.2),
            [
                (0.0, 0.0, 0.0, 12.0, 3.2, 0.55),
                (3.5, 0.5, 0.0, 7.0, 2.2, 0.55),
                (-3.5, -0.4, 0.0, 6.5, 2.0, 0.55),
            ],
            1.2
        )
    ]

    for cname, (bx, by, bz), slabs, drift_x in cloud_formations:
        for s_i, (ox, oy, oz, sx, sy, sz) in enumerate(slabs):
            c_obj = create_voxel_cube(f"{cname}_{s_i}", size=1.0, mat=m_cloud)
            c_obj.location = (bx + ox, by + oy, bz + oz)
            c_obj.scale = (sx, sy, sz)
            c_obj.keyframe_insert('location', frame=1)
            
            # Smooth horizontal cloud drift
            c_obj.location = (bx + ox + drift_x, by + oy, bz + oz)
            c_obj.keyframe_insert('location', frame=frame_end)


def build_oak_tree(scene, base_x: int, base_y: int, base_z: int = 1):
    """Builds a lush Minecraft oak tree starting at trunk base (base_x, base_y, base_z)."""
    for tz in range(base_z, base_z + 4):
        build_minecraft_block(scene, "oak_log", base_x, base_y, tz)
    for lx in range(base_x - 2, base_x + 3):
        for ly in range(base_y - 2, base_y + 3):
            for lz in range(base_z + 3, base_z + 5):
                if abs(lx - base_x) == 2 and abs(ly - base_y) == 2 and lz == base_z + 4:
                    continue
                build_minecraft_block(scene, "oak_leaves", lx, ly, lz)
    for lx in range(base_x - 1, base_x + 2):
        for ly in range(base_y - 1, base_y + 2):
            build_minecraft_block(scene, "oak_leaves", lx, ly, base_z + 5)


def build_nether_portal(scene, center_x: int = 0, y: int = 7, base_z: int = 1):
    """Builds a monumental glowing Nether Portal arch (5 wide x 6 tall) with crying obsidian corners."""
    for x in range(center_x - 2, center_x + 3):
        blk_b = "crying_obsidian" if abs(x - center_x) == 2 else "obsidian"
        blk_t = "crying_obsidian" if abs(x - center_x) == 2 else "obsidian"
        build_minecraft_block(scene, blk_b, x, y, base_z)
        build_minecraft_block(scene, blk_t, x, y, base_z + 5)
    for z in range(base_z + 1, base_z + 5):
        build_minecraft_block(scene, "obsidian", center_x - 2, y, z)
        build_minecraft_block(scene, "obsidian", center_x + 2, y, z)
        for px in range(center_x - 1, center_x + 2):
            p = build_minecraft_block(scene, "nether_portal", px, y, z)
            p.scale = (1.0, 0.25, 1.0)


def build_floating_diamond(name: str, location=(0.0, 0.0, 1.5), frame_end: int = 240, scale: float = 0.42) -> 'bpy.types.Object':
    """Creates a spinning glowing 3D diamond gem prop."""
    m_dia = create_solid_color_material(
        "mat_floating_diamond", color=(0.14, 0.92, 1.0, 1.0),
        is_emissive=True, emission_strength=2.2, roughness=0.15, metallic=0.25
    )
    obj = create_voxel_cube(name, size=scale, mat=m_dia)
    obj.location = location
    obj.rotation_euler = (math.radians(45), math.radians(35), 0)
    obj.keyframe_insert('rotation_euler', frame=1)
    obj.keyframe_insert('location', frame=1)

    mid = max(2, frame_end // 2)
    obj.location = (location[0], location[1], location[2] + 0.22)
    obj.rotation_euler = (math.radians(45), math.radians(35), math.radians(180))
    obj.keyframe_insert('rotation_euler', frame=mid)
    obj.keyframe_insert('location', frame=mid)

    obj.location = location
    obj.rotation_euler = (math.radians(45), math.radians(35), math.radians(360))
    obj.keyframe_insert('rotation_euler', frame=frame_end)
    obj.keyframe_insert('location', frame=frame_end)
    return obj


def build_treasure_chest(scene, x: float, y: float, z: float) -> 'bpy.types.Object':
    """Creates a classic Minecraft wooden chest with gold latch and obsidian trim."""
    m_wood = create_solid_color_material("mat_chest_wood", color=(0.56, 0.34, 0.14, 1.0), roughness=0.65)
    m_latch = create_solid_color_material("mat_chest_latch", color=(1.0, 0.84, 0.20, 1.0), is_emissive=True, emission_strength=0.6)
    base = create_voxel_cube("TreasureChestBase", size=0.85, mat=m_wood)
    base.location = (x, y, z)
    base.scale = (1.0, 1.0, 0.85)
    latch = create_voxel_cube("TreasureChestLatch", size=0.18, mat=m_latch)
    latch.location = (0.0, -0.45, 0.10)
    latch.parent = base
    return base


def reset_scene(duration_sec: float = 8.0, fps: int = 30):
    """Clears the Blender scene, configures EEVEE Next render settings, and sets frame range."""
    clear_blender_scene()
    scene = bpy.context.scene
    setup_render_engine(scene, fps=fps)
    scene.frame_start = 1
    scene.frame_end = int(round(duration_sec * fps))
    return scene


def build_cactus_column(scene, x: int, y: int, base_z: int = 1, height: int = 3):
    """Builds a classic 3-block green Minecraft desert cactus."""
    for dz in range(height):
        build_minecraft_block(scene, "cactus", x, y, base_z + dz)


def build_outdoor_arena(scene, include_portal: bool = True, include_trees: bool = False):
    """
    Builds the authentic @hackkertop1vc ("Thử Thách Đấm Bức Tường Đá" / mUkzOZU1Aek)
    Desert & Ocean Challenge Bridge Arena:
    - Center Oak Plank Challenge Bridge (x in -1..1, y in -3..5) over a crystal-blue water pool
    - Left-bank Oak Plank Spectator Deck (x in -4..-3, y in -3..2) across the water channel
    - Obsidian trim around the water pool and spectator deck
    - Golden Desert Sand Island with 3-block green Minecraft Cacti & unobstructed horizon
    - Deep Blue Ocean horizon & Monumental Deep-Purple Nether Portal at y=6
    """
    for x in range(-10, 11):
        for y in range(-6, 14):
            # Center Oak Bridge Runway (x in -1..1, y in -3..5)
            if abs(x) <= 1 and (-3 <= y <= 5):
                build_minecraft_block(scene, "oak_planks", x, y, 0)
                if abs(x) == 1:
                    build_minecraft_block(scene, "oak_log", x, y, -1)
            # Left Spectator Deck across the water channel (x in -4..-3, y in -3..2)
            elif (-4 <= x <= -3) and (-3 <= y <= 2):
                build_minecraft_block(scene, "oak_planks", x, y, 0)
                build_minecraft_block(scene, "oak_log", x, y, -1)
            # Wooden footbridge connecting spectator deck to main bridge at y=-3
            elif x == -2 and y == -3:
                build_minecraft_block(scene, "oak_planks", x, y, 0)
                build_minecraft_block(scene, "oak_log", x, y, -1)
            # Crystal-blue Water Pool flanking the bridge (x in -4..4, y in -3..5)
            elif (-4 <= x <= 4) and (-3 <= y <= 5):
                w = build_minecraft_block(scene, "water", x, y, 0)
                w.location.z = -0.25
                build_minecraft_block(scene, "sand", x, y, -1)
            # Obsidian border curbing around water pool (matching @hackkertop1vc)
            elif (abs(x) == 5 and -4 <= y <= 6) or (y == -4 and -5 <= x <= 5) or (y == 6 and abs(x) <= 5):
                build_minecraft_block(scene, "obsidian", x, y, 0)
            # Deep Blue Ocean beyond the island (y >= 11 or abs(x) >= 9)
            elif y >= 11 or abs(x) >= 9:
                w = build_minecraft_block(scene, "water", x, y, 0)
                w.location.z = -0.15
            # Warm Golden Desert Sand Island surrounding the arena
            else:
                build_minecraft_block(scene, "sand", x, y, 0)
                if (abs(x) >= 7 and y >= 7) or (y == 10 and abs(x) >= 4):
                    build_minecraft_block(scene, "sand", x, y, 1)

    # Iconic 3-block Green Minecraft Cacti on the Desert Sand (visible in background, never blocking portal)
    cactus_coords = [(-6, 0, 1), (-6, 4, 1), (6, 3, 1), (-7, 7, 1), (7, 7, 1), (-4, 9, 1), (4, 9, 1)]
    for cx, cy, cz in cactus_coords:
        build_cactus_column(scene, cx, cy, base_z=cz, height=3)

    # Far corner Oasis Trees only if requested, placed far away from portal
    if include_trees:
        build_oak_tree(scene, -14, 14, 2)
        build_oak_tree(scene, 14, 14, 2)

    # Monumental Deep-Purple Nether Portal at the end of the Oak Bridge (y=6)
    if include_portal:
        build_nether_portal(scene, center_x=0, y=6, base_z=1)


def build_sliding_wall_and_shatter(
    scene,
    name_prefix: str,
    block_type: str,
    start_frame: int,
    impact_frame: int,
    frame_end: int,
    slide_start_y: float = 5.5,
    impact_y: float = 2.0,
    shatter: bool = True,
    spark_color=(0.25, 0.92, 1.0, 1.0),
    alt_block_type: str = None,
):
    """
    Spawns a 3x3 wall of Minecraft blocks emerging from the Nether Portal (slide_start_y)
    that slides along the oak bridge to impact_y.
    If shatter=True, instantly fractures into 45 dynamic mini-voxel debris chunks (0.22-0.28m cubes),
    16 billowing white smoke puff voxels, and 20 glowing shockwave sparks!
    If shatter=False, slams forward to pin/knock back the challenger.
    """
    wall_blocks = []
    for wx in (-1, 0, 1):
        for wz in (1, 2, 3):
            btype = alt_block_type if (alt_block_type and (wx + wz) % 2 == 1) else block_type
            blk = build_minecraft_block(scene, btype, wx, slide_start_y, wz)
            if start_frame > 1:
                blk.scale = (0.0001, 0.0001, 0.0001)
                blk.keyframe_insert('scale', frame=1)
                blk.keyframe_insert('scale', frame=max(1, start_frame - 1))
            blk.scale = (1.0, 1.0, 1.0)
            blk.location = (wx, slide_start_y, wz)
            blk.keyframe_insert('scale', frame=start_frame)
            blk.keyframe_insert('location', frame=start_frame)

            blk.location = (wx, impact_y, wz)
            blk.keyframe_insert('location', frame=impact_frame)
            wall_blocks.append((blk, wx, wz, btype))

    if shatter:
        # 1. Instant destruction of the 1.0m parent blocks at impact_frame
        for blk, wx, wz, btype in wall_blocks:
            blk.scale = (1.0, 1.0, 1.0)
            blk.keyframe_insert('scale', frame=impact_frame)

            # Immediately disappear at impact_frame + 1 and remain gone
            blk.scale = (0.0001, 0.0001, 0.0001)
            blk.location = (wx, impact_y, -100.0)
            blk.keyframe_insert('scale', frame=min(frame_end, impact_frame + 1))
            blk.keyframe_insert('location', frame=min(frame_end, impact_frame + 1))
            blk.keyframe_insert('scale', frame=frame_end)
            blk.keyframe_insert('location', frame=frame_end)

        # 2. Spawn 45 genuine mini-voxel debris chunks (0.22 - 0.28m cubes)
        # Each block produces 5 mini chunks inheriting the block's texture material!
        debris_count = 0
        for blk, wx, wz, btype in wall_blocks:
            mat = blk.data.materials[0] if (blk.data and blk.data.materials) else None
            mat_alt = blk.data.materials[1] if (blk.data and blk.data.materials and len(blk.data.materials) > 1) else mat

            for c_idx in range(5):
                debris_count += 1
                c_mat = mat_alt if (c_idx % 2 == 1 and mat_alt) else mat
                chunk_size = 0.22 + (debris_count % 3) * 0.03
                chunk = create_voxel_cube(f"{name_prefix}_debris_{debris_count}", size=chunk_size, mat=c_mat)

                # Sub-block offset in grid
                ox = ((c_idx % 3) - 1.0) * 0.28 + ((debris_count % 5) - 2.0) * 0.04
                oz = ((c_idx // 3) - 0.5) * 0.35 + ((debris_count % 3) - 1.0) * 0.04
                oy = ((debris_count % 4) - 1.5) * 0.10
                init_x = wx + ox
                init_y = impact_y + oy
                init_z = wz + oz

                # Hidden before impact
                chunk.location = (init_x, init_y, -100.0)
                chunk.scale = (0.0001, 0.0001, 0.0001)
                chunk.keyframe_insert('scale', frame=1)
                chunk.keyframe_insert('location', frame=1)
                if impact_frame > 1:
                    chunk.keyframe_insert('scale', frame=impact_frame - 1)
                    chunk.keyframe_insert('location', frame=impact_frame - 1)

                # Pop into existence at impact_frame
                chunk.location = (init_x, init_y, init_z)
                chunk.scale = (1.0, 1.0, 1.0)
                chunk.rotation_euler = (0, 0, 0)
                chunk.keyframe_insert('location', frame=impact_frame)
                chunk.keyframe_insert('scale', frame=impact_frame)
                chunk.keyframe_insert('rotation_euler', frame=impact_frame)

                # Radial explosive velocity away from punch center (x=0, z=2.0)
                dir_x = (init_x - 0.0)
                dir_z = (init_z - 2.0)
                vx = dir_x * 2.8 + ((debris_count * 7) % 11 - 5) * 0.22
                vy = -1.6 - ((debris_count * 3) % 7) * 0.40
                vz = max(0.8, dir_z * 1.5) + 1.2 + ((debris_count * 5) % 9) * 0.22

                peak_f = min(frame_end - 2, impact_frame + 7)
                fall_f = min(frame_end - 1, impact_frame + 18)
                end_f = min(frame_end, impact_frame + 28)

                # Peak arc (+7 frames) with rapid 3D tumbling rotation
                rot_x = math.radians((debris_count * 47) % 360)
                rot_y = math.radians((debris_count * 61) % 360)
                rot_z = math.radians((debris_count * 83) % 360)
                chunk.location = (init_x + vx * 0.45, init_y + vy * 0.45, init_z + vz * 0.55)
                chunk.rotation_euler = (rot_x, rot_y, rot_z)
                chunk.keyframe_insert('location', frame=peak_f)
                chunk.keyframe_insert('rotation_euler', frame=peak_f)

                # Parabolic gravity fall downward (+18 frames)
                chunk.location = (init_x + vx * 0.85, init_y + vy * 0.85, max(-0.35, init_z + vz * 0.3 - 2.2))
                chunk.rotation_euler = (rot_x * 2.2, rot_y * 2.2, rot_z * 2.2)
                chunk.keyframe_insert('location', frame=fall_f)
                chunk.keyframe_insert('rotation_euler', frame=fall_f)

                # Splashes into water / settles on bridge (+28 frames)
                chunk.location = (init_x + vx * 1.05, init_y + vy * 1.05, -0.45)
                chunk.scale = (0.0001, 0.0001, 0.0001)
                chunk.keyframe_insert('location', frame=end_f)
                chunk.keyframe_insert('scale', frame=end_f)
                if end_f < frame_end:
                    chunk.keyframe_insert('scale', frame=frame_end)

        # 3. Fluffy White Minecraft Block Break Smoke Puffs (16 smoke voxels)
        m_smoke = create_solid_color_material(
            f"mat_smoke_{name_prefix}",
            color=(0.94, 0.96, 0.98, 1.0),
            is_emissive=True, emission_strength=1.1
        )
        for s_idx in range(16):
            spuff = create_voxel_cube(f"{name_prefix}_smoke_{s_idx}", size=0.32, mat=m_smoke)
            angle = (s_idx / 16.0) * math.pi * 2.0
            elev = math.sin(s_idx * 1.3) * 0.8
            spuff.location = (0.0, impact_y, 2.0)
            spuff.scale = (0.0001, 0.0001, 0.0001)
            spuff.keyframe_insert('location', frame=1)
            spuff.keyframe_insert('scale', frame=1)
            if impact_frame > 1:
                spuff.keyframe_insert('scale', frame=impact_frame - 1)

            # Puff pops out at impact
            spuff.scale = (0.6, 0.6, 0.6)
            spuff.keyframe_insert('scale', frame=impact_frame)
            spuff.keyframe_insert('location', frame=impact_frame)

            # Expands outwards at +9 frames
            mid_f = min(frame_end - 1, impact_frame + 9)
            spuff.location = (
                math.cos(angle) * 1.8,
                impact_y + math.sin(angle) * 1.4,
                2.0 + elev
            )
            spuff.scale = (1.2, 1.2, 1.2)
            spuff.keyframe_insert('location', frame=mid_f)
            spuff.keyframe_insert('scale', frame=mid_f)

            # Dissolves at +19 frames
            fade_f = min(frame_end, impact_frame + 19)
            spuff.location = (
                math.cos(angle) * 2.7,
                impact_y + math.sin(angle) * 2.1,
                2.0 + elev * 1.5
            )
            spuff.scale = (0.0001, 0.0001, 0.0001)
            spuff.keyframe_insert('location', frame=fade_f)
            spuff.keyframe_insert('scale', frame=fade_f)
            if fade_f < frame_end:
                spuff.keyframe_insert('scale', frame=frame_end)

        # 4. Glowing Shockwave Sparks (20 spark voxels)
        m_spark = create_solid_color_material(
            f"mat_spark_{name_prefix}", color=spark_color,
            is_emissive=True, emission_strength=3.2
        )
        for s_idx in range(20):
            sp = create_voxel_cube(f"{name_prefix}_spark_{s_idx}", size=0.20, mat=m_spark)
            angle = (s_idx / 20.0) * math.pi * 2.0
            sp.location = (0.0, impact_y, 2.0)
            sp.scale = (0.0001, 0.0001, 0.0001)
            sp.keyframe_insert('location', frame=1)
            sp.keyframe_insert('scale', frame=1)
            if impact_frame > 1:
                sp.keyframe_insert('scale', frame=impact_frame - 1)

            sp.scale = (1.0, 1.0, 1.0)
            sp.keyframe_insert('scale', frame=impact_frame)
            sp.keyframe_insert('location', frame=impact_frame)

            out_f = min(frame_end, impact_frame + 15)
            sp.location = (
                math.cos(angle) * 3.4,
                impact_y + math.sin(angle) * 2.6 - 0.8,
                2.0 + math.sin(s_idx * 1.7) * 1.5
            )
            sp.scale = (0.0001, 0.0001, 0.0001)
            sp.rotation_euler = (angle * 2.0, angle * 3.0, angle)
            sp.keyframe_insert('location', frame=out_f)
            sp.keyframe_insert('scale', frame=out_f)
            sp.keyframe_insert('rotation_euler', frame=out_f)
            if out_f < frame_end:
                sp.keyframe_insert('scale', frame=frame_end)

    else:
        settle_f = min(frame_end, impact_frame + 12)
        for blk, wx, wz, btype in wall_blocks:
            blk.location = (wx, impact_y - 0.75, wz)
            blk.keyframe_insert('location', frame=settle_f)


def attach_fist_aura(char_dict: dict, name: str, color=(0.2, 0.95, 1.0, 1.0)):
    """Attaches a glowing martial-arts aura cube around the character's right fist (never clips head)."""
    m_aura = create_solid_color_material(
        f"mat_fist_aura_{name}", color=color, is_emissive=True, emission_strength=1.8
    )
    aura = create_voxel_cube(f"FistAura_{name}", size=0.30, mat=m_aura)
    parent_obj = char_dict.get("arm_r_forearm") or char_dict["arm_r"]
    aura.parent = parent_obj
    aura.location = (0.0, -0.04, -0.28)
    return aura


def build_side_spectators(scene, frame_end: int, exclude_name: str = ""):
    """Places cheering spectators on the left-bank spectator deck (-3.5, y) facing the bridge (+X)."""
    specs = []
    roster = [
        ("AlexSpec", "alex.png", (-3.5, -2.2, 0.5)),
        ("TechSpec", "technoblade.png", (-3.5, -0.4, 0.5)),
        ("HeroSpec", "herobrine.png", (-3.5, 1.4, 0.5)),
    ]
    for sname, skin_file, pos in roster:
        if exclude_name and exclude_name.lower() in sname.lower():
            continue
        skin_p = SKINS_DIR / skin_file
        if not skin_p.exists():
            skin_p = SKINS_DIR / "steve.png"
        ch = build_humanoid_character(sname, str(skin_p), location=pos, rotation=(0, 0, math.radians(-75)))
        specs.append(ch)

    for idx, sp in enumerate(specs):
        phase = idx * 1.3
        for f in range(1, frame_end + 1, 12):
            wave = math.sin(f * 0.35 + phase) * math.radians(28)
            bob = abs(math.sin(f * 0.35 + phase)) * 0.08
            sp["root"].location.z = 0.5 + bob
            sp["root"].keyframe_insert('location', frame=f)
            sp["arm_r"].rotation_euler = (math.radians(-125) + wave, 0, math.radians(-12))
            sp["arm_l"].rotation_euler = (math.radians(-45) - wave, 0, math.radians(12))
            sp["arm_r"].keyframe_insert('rotation_euler', frame=f)
            sp["arm_l"].keyframe_insert('rotation_euler', frame=f)
    return specs


# -----------------------------------------------------------------------------
# SHOT 1: THE GOLDEN HOOK (0.0s – 8.0s / 240 Frames)
# @hackkertop1vc "Thử Thách Đấm Bức Tường Đá": Steve boasts to camera, punches Wall 1, flattened by Wall 2
# -----------------------------------------------------------------------------
def build_shot_1_hook(fps=30):
    scene = reset_scene(duration_sec=8.0, fps=fps)
    setup_lighting(
        scene,
        sun_color=(1.0, 0.97, 0.90),
        sun_energy=5.2,
        sun_angle=(-48, 24, -18),
        sky_color=(0.12, 0.54, 0.98, 1.0),
        horizon_color=(0.55, 0.85, 1.0, 1.0),
        sky_strength=1.35,
        point_lights=[
            ((1.5, 0.5, 3.0), (1.0, 0.96, 0.88), 220.0),
            ((0.0, 5.0, 3.5), (0.65, 0.20, 1.0), 180.0),
        ]
    )
    build_sky_clouds_and_sun(scene, scene.frame_end)
    build_outdoor_arena(scene, include_portal=True, include_trees=False)
    specs = build_side_spectators(scene, scene.frame_end)

    # Challenger 1: Steve starts facing the camera (3/4 front-right, rotation Z=30 deg) so his face & mouth are visible!
    steve = build_humanoid_character("Steve", str(SKINS_DIR / "steve.png"), location=(0.0, 0.6, 0.5), rotation=(0, 0, math.radians(32)))
    attach_fist_aura(steve, "SteveCyan", color=(0.18, 0.92, 1.0, 1.0))

    # Wall 1 (Cobblestone & Stone): slides out f=15..88 and shatters when Steve punches it!
    build_sliding_wall_and_shatter(
        scene, "Shot1_Wall1", "cobblestone",
        start_frame=15, impact_frame=88, frame_end=scene.frame_end,
        slide_start_y=5.4, impact_y=2.1, shatter=True,
        spark_color=(0.25, 0.92, 1.0, 1.0), alt_block_type="stone"
    )

    # Wall 2 (Diamond Ore & Obsidian): slides out f=125..180 and knocks Steve down!
    build_sliding_wall_and_shatter(
        scene, "Shot1_Wall2", "diamond_ore",
        start_frame=125, impact_frame=180, frame_end=scene.frame_end,
        slide_start_y=5.4, impact_y=1.9, shatter=False,
        alt_block_type="obsidian"
    )

    # Frames 1..42: Steve faces camera boasting ("Chúng mày đã sẵn sàng chưa? Đầu tiên để tao nhé!")
    steve["root"].location = (0.0, 0.6, 0.5)
    steve["root"].rotation_euler = (0, 0, math.radians(32))
    steve["arm_r"].rotation_euler = (math.radians(-115), 0, math.radians(-20))
    steve["arm_l"].rotation_euler = (math.radians(-45), 0, math.radians(15))
    steve["root"].keyframe_insert('location', frame=1)
    steve["root"].keyframe_insert('rotation_euler', frame=1)
    steve["arm_r"].keyframe_insert('rotation_euler', frame=1)
    steve["arm_l"].keyframe_insert('rotation_euler', frame=1)

    # Frame 55: Turns 3/4 toward Nether Portal (145 deg so right-side camera sees 3/4 face!) & winds up punch
    steve["root"].location = (0.0, 0.9, 0.5)
    steve["root"].rotation_euler = (0, 0, math.radians(148))
    steve["arm_r"].rotation_euler = (math.radians(50), 0, math.radians(-25))
    steve["root"].keyframe_insert('location', frame=65)
    steve["root"].keyframe_insert('rotation_euler', frame=65)
    steve["arm_r"].keyframe_insert('rotation_euler', frame=65)

    # Frame 88: Super Lunge Punch shatters Wall 1 ("Vỡ ra nào!")
    steve["root"].location = (0.0, 1.35, 0.75)
    steve["root"].rotation_euler = (0, 0, math.radians(155))
    steve["arm_r"].rotation_euler = (math.radians(-98), 0, math.radians(5))
    steve["arm_l"].rotation_euler = (math.radians(35), 0, math.radians(20))
    steve["root"].keyframe_insert('location', frame=88)
    steve["root"].keyframe_insert('rotation_euler', frame=88)
    steve["arm_r"].keyframe_insert('rotation_euler', frame=88)
    steve["arm_l"].keyframe_insert('rotation_euler', frame=88)

    # Frame 130: Turns back to camera flexing ("Cái tiếp theo cho ta! Chúng mày thấy...")
    steve["root"].location = (0.0, 1.0, 0.5)
    steve["root"].rotation_euler = (0, 0, math.radians(40))
    steve["arm_r"].rotation_euler = (math.radians(-135), 0, math.radians(-22))
    steve["root"].keyframe_insert('location', frame=130)
    steve["root"].keyframe_insert('rotation_euler', frame=130)
    steve["arm_r"].keyframe_insert('rotation_euler', frame=130)

    # Frame 180..202: Wall 2 slams Steve flat onto the oak bridge ("Ôi mẹ ơi!")
    steve["root"].location = (0.0, 1.0, 0.5)
    steve["root"].rotation_euler = (0, 0, math.radians(150))
    steve["root"].keyframe_insert('location', frame=174)
    steve["root"].keyframe_insert('rotation_euler', frame=174)

    steve["root"].location = (0.0, -0.9, 0.28)
    steve["root"].rotation_euler = (math.radians(-80), 0, math.radians(150))
    steve["arm_r"].rotation_euler = (math.radians(-145), 0, math.radians(-45))
    steve["arm_l"].rotation_euler = (math.radians(-145), 0, math.radians(45))
    steve["root"].keyframe_insert('location', frame=198)
    steve["root"].keyframe_insert('rotation_euler', frame=198)
    steve["arm_r"].keyframe_insert('rotation_euler', frame=198)
    steve["arm_l"].keyframe_insert('rotation_euler', frame=198)

    animate_lip_sync(steve["mouth"], [(5, 42), (48, 84), (100, 165), (175, 220)])
    animate_eye_blinks(steve["eyelids"], scene.frame_end, interval_frames=65)

    # Unobstructed 3/4 Right-Side Camera Cuts showing Steve's face, Bridge, Blue Water, Left Spectators, Cacti & Purple Portal!
    cam = create_vertical_camera(lens=24.0)
    animate_camera_cuts(cam, [
        # Cut 1 (0.0-2.4s): 3/4 Front-Right Medium-Wide of Steve boasting on bridge with Portal, Water & Spectators behind
        (1, 72, (3.2, -2.6, 2.3), (2.6, -1.8, 2.0), (-0.2, 1.8, 1.5), (-0.1, 2.0, 1.5), 24.0),
        # Cut 2 (2.4-5.2s): 3/4 Action View as Steve shatters Cobblestone Wall 1 in front of Purple Portal
        (73, 156, (3.5, -1.2, 2.3), (2.8, -0.4, 2.1), (-0.2, 2.2, 1.5), (-0.2, 2.4, 1.5), 24.0),
        # Cut 3 (5.2-8.0s): Elevated 3/4 View as Wall 2 knocks Steve down while Left Spectators react
        (157, scene.frame_end, (3.4, -2.8, 2.5), (2.6, -3.2, 2.3), (-0.4, 0.8, 1.2), (-0.4, 0.2, 1.0), 24.0),
    ])
    return scene


# -----------------------------------------------------------------------------
# SHOT 2: RISING TENSION (8.0s – 17.0s / 270 Frames)
# @hackkertop1vc Challenger 2 (Technoblade) unleashes "Cú Đấm Sấm Sét" on Red Brick Wall!
# -----------------------------------------------------------------------------
def build_shot_2_tension(fps=30):
    scene = reset_scene(duration_sec=9.0, fps=fps)
    setup_lighting(
        scene,
        sun_color=(1.0, 0.96, 0.88),
        sun_energy=5.0,
        sun_angle=(-44, 26, -22),
        sky_color=(0.12, 0.54, 0.98, 1.0),
        horizon_color=(0.55, 0.85, 1.0, 1.0),
        sky_strength=1.32,
        point_lights=[
            ((1.5, 1.2, 3.0), (0.35, 0.92, 1.0), 250.0),
            ((0.0, 5.0, 3.5), (0.68, 0.18, 1.0), 190.0),
        ]
    )
    build_sky_clouds_and_sun(scene, scene.frame_end)
    build_outdoor_arena(scene, include_portal=True, include_trees=False)
    build_side_spectators(scene, scene.frame_end, exclude_name="Tech")

    # Challenger 2: Technoblade starts on bridge facing 3/4 camera (rotation Z=28 deg) so we see his face!
    fighter_skin = SKINS_DIR / "technoblade.png" if (SKINS_DIR / "technoblade.png").exists() else SKINS_DIR / "alex.png"
    fighter = build_humanoid_character("Challenger2", str(fighter_skin), location=(0.0, 0.5, 0.5), rotation=(0, 0, math.radians(28)))
    attach_fist_aura(fighter, "LightningFist", color=(0.15, 0.95, 1.0, 1.0))

    # Wall 1 (Red Brick Wall - matching Tile 6 of mUkz_timeline.jpg): slides out f=12..115 and shatters!
    build_sliding_wall_and_shatter(
        scene, "Shot2_BrickWall", "brick_wall",
        start_frame=12, impact_frame=115, frame_end=scene.frame_end,
        slide_start_y=5.4, impact_y=2.1, shatter=True,
        spark_color=(0.15, 0.96, 1.0, 1.0), alt_block_type="cobblestone"
    )

    # Wall 2 (Gold & Stone Wall): slides out f=145..210 and shatters!
    build_sliding_wall_and_shatter(
        scene, "Shot2_Wall2", "gold_block",
        start_frame=145, impact_frame=210, frame_end=scene.frame_end,
        slide_start_y=5.4, impact_y=2.1, shatter=True,
        spark_color=(1.0, 0.88, 0.20, 1.0), alt_block_type="cobblestone"
    )

    # Frames 1..45: Challenger 2 laughs & boasts to camera ("Cười chết ta rồi trời ơi! Lần này để ta thể hiện nhé!")
    fighter["root"].location = (0.0, 0.5, 0.5)
    fighter["root"].rotation_euler = (0, 0, math.radians(28))
    fighter["arm_r"].rotation_euler = (math.radians(-125), 0, math.radians(-20))
    fighter["arm_l"].rotation_euler = (math.radians(-55), 0, math.radians(18))
    fighter["root"].keyframe_insert('location', frame=1)
    fighter["root"].keyframe_insert('rotation_euler', frame=1)
    fighter["arm_r"].keyframe_insert('rotation_euler', frame=1)
    fighter["arm_l"].keyframe_insert('rotation_euler', frame=1)

    # Frame 85: Turns 3/4 toward Brick Wall & charges Lightning Punch ("Cú đấm sấm sét!")
    fighter["root"].location = (0.0, 0.9, 0.5)
    fighter["root"].rotation_euler = (0, 0, math.radians(148))
    fighter["arm_r"].rotation_euler = (math.radians(55), 0, math.radians(-25))
    fighter["root"].keyframe_insert('location', frame=85)
    fighter["root"].keyframe_insert('rotation_euler', frame=85)
    fighter["arm_r"].keyframe_insert('rotation_euler', frame=85)

    # Frame 115: Lightning Punch impact shatters Red Brick Wall!
    fighter["root"].location = (0.0, 1.45, 0.85)
    fighter["root"].rotation_euler = (0, 0, math.radians(155))
    fighter["arm_r"].rotation_euler = (math.radians(-102), 0, math.radians(8))
    fighter["arm_l"].rotation_euler = (math.radians(40), 0, math.radians(22))
    fighter["root"].keyframe_insert('location', frame=115)
    fighter["root"].keyframe_insert('rotation_euler', frame=115)
    fighter["arm_r"].keyframe_insert('rotation_euler', frame=115)
    fighter["arm_l"].keyframe_insert('rotation_euler', frame=115)

    # Frame 180..210: Second punch shatters Wall 2 ("Tiếp đi nào! Mình đỉnh quá!")
    fighter["root"].location = (0.0, 1.0, 0.5)
    fighter["arm_r"].rotation_euler = (math.radians(45), 0, math.radians(-20))
    fighter["root"].keyframe_insert('location', frame=180)
    fighter["arm_r"].keyframe_insert('rotation_euler', frame=180)

    fighter["root"].location = (0.0, 1.4, 0.78)
    fighter["arm_r"].rotation_euler = (math.radians(-105), 0, 0)
    fighter["root"].keyframe_insert('location', frame=210)
    fighter["arm_r"].keyframe_insert('rotation_euler', frame=210)

    # Frame 240: Victory pose facing camera ("Chúng mày thấy sao?")
    fighter["root"].location = (0.0, 0.9, 0.5)
    fighter["root"].rotation_euler = (0, 0, math.radians(25))
    fighter["arm_r"].rotation_euler = (math.radians(-145), 0, math.radians(-25))
    fighter["arm_l"].rotation_euler = (math.radians(-145), 0, math.radians(25))
    fighter["root"].keyframe_insert('location', frame=240)
    fighter["root"].keyframe_insert('rotation_euler', frame=240)
    fighter["arm_r"].keyframe_insert('rotation_euler', frame=240)
    fighter["arm_l"].keyframe_insert('rotation_euler', frame=240)

    animate_lip_sync(fighter["mouth"], [(8, 55), (65, 125), (140, 205), (215, 260)])

    cam = create_vertical_camera(lens=24.0)
    animate_camera_cuts(cam, [
        # Cut 1 (0.0-2.5s): Unobstructed 3/4 Right-Front view of Challenger 2, Left Spectators over Blue Water & Red Brick Wall
        (1, 75, (3.3, -2.4, 2.2), (2.7, -1.5, 2.0), (-0.3, 1.5, 1.4), (-0.2, 2.0, 1.5), 24.0),
        # Cut 2 (2.5-6.0s): Dynamic 3/4 Portal view as Red Brick Wall shatters under Cyan Lightning Punch
        (76, 180, (3.5, -0.8, 2.3), (2.6, 0.2, 2.0), (-0.2, 2.3, 1.5), (-0.2, 2.4, 1.5), 24.0),
        # Cut 3 (6.0-9.0s): Heroic 3/4 angle as Gold Wall shatters & Challenger 2 poses to camera
        (181, scene.frame_end, (3.1, -2.2, 2.2), (2.3, -2.6, 2.0), (-0.2, 1.4, 1.4), (-0.1, 1.0, 1.4), 24.0),
    ])
    return scene


# -----------------------------------------------------------------------------
# SHOT 3: THE CHALLENGE ESCALATION (17.0s – 26.0s / 270 Frames)
# @hackkertop1vc Challenger 3 (Maizen/Golden Hero) obliterates Gold & Diamond Walls!
# -----------------------------------------------------------------------------
def build_shot_3_pause(fps=30):
    scene = reset_scene(duration_sec=9.0, fps=fps)
    setup_lighting(
        scene,
        sun_color=(1.0, 0.96, 0.86),
        sun_energy=5.2,
        sun_angle=(-42, 28, -16),
        sky_color=(0.12, 0.54, 0.98, 1.0),
        horizon_color=(0.56, 0.86, 1.0, 1.0),
        sky_strength=1.35,
        point_lights=[
            ((1.5, 1.5, 3.0), (1.0, 0.88, 0.30), 250.0),
            ((0.0, 5.0, 3.5), (0.68, 0.18, 1.0), 190.0),
        ]
    )
    build_sky_clouds_and_sun(scene, scene.frame_end)
    build_outdoor_arena(scene, include_portal=True, include_trees=False)
    build_side_spectators(scene, scene.frame_end)

    # Challenger 3: Maizen JJ / Golden Hero starts facing 3/4 camera (rotation Z=30 deg)
    jj_skin = SKINS_DIR / "maizen_jj.png" if (SKINS_DIR / "maizen_jj.png").exists() else SKINS_DIR / "alex.png"
    hero3 = build_humanoid_character("Challenger3", str(jj_skin), location=(0.0, 0.6, 0.5), rotation=(0, 0, math.radians(30)))
    attach_fist_aura(hero3, "GoldFistR", color=(1.0, 0.85, 0.12, 1.0))

    # Wall 1 (Gold & Diamond Wall - matching Tile 10 of mUkz_timeline.jpg): f=12..112
    build_sliding_wall_and_shatter(
        scene, "Shot3_GoldWall", "gold_block",
        start_frame=12, impact_frame=112, frame_end=scene.frame_end,
        slide_start_y=5.4, impact_y=2.1, shatter=True,
        spark_color=(1.0, 0.88, 0.15, 1.0), alt_block_type="diamond_block"
    )

    # Wall 2 (Diamond & Gold Wall): f=140..205
    build_sliding_wall_and_shatter(
        scene, "Shot3_DiaWall", "diamond_block",
        start_frame=140, impact_frame=205, frame_end=scene.frame_end,
        slide_start_y=5.4, impact_y=2.1, shatter=True,
        spark_color=(0.18, 0.95, 1.0, 1.0), alt_block_type="gold_block"
    )

    # Frames 1..42: Faces camera boasting ("Ghê vậy sao? Chả là gì so với ta cả!")
    hero3["root"].location = (0.0, 0.6, 0.5)
    hero3["root"].rotation_euler = (0, 0, math.radians(30))
    hero3["arm_r"].rotation_euler = (math.radians(-120), 0, math.radians(-22))
    hero3["arm_l"].rotation_euler = (math.radians(-50), 0, math.radians(18))
    hero3["root"].keyframe_insert('location', frame=1)
    hero3["root"].keyframe_insert('rotation_euler', frame=1)
    hero3["arm_r"].keyframe_insert('rotation_euler', frame=1)
    hero3["arm_l"].keyframe_insert('rotation_euler', frame=1)

    # Frame 80: Turns 3/4 toward Gold Wall ("Chúng mày xem đây mà lác mắt nè!")
    hero3["root"].location = (0.0, 0.9, 0.45)
    hero3["root"].rotation_euler = (0, 0, math.radians(148))
    hero3["arm_r"].rotation_euler = (math.radians(60), 0, math.radians(-28))
    hero3["root"].keyframe_insert('location', frame=80)
    hero3["root"].keyframe_insert('rotation_euler', frame=80)
    hero3["arm_r"].keyframe_insert('rotation_euler', frame=80)

    # Frame 112: Flying Golden Punch shatters Gold Wall ("Cút ra cho ta!")
    hero3["root"].location = (0.0, 1.48, 0.92)
    hero3["root"].rotation_euler = (0, 0, math.radians(155))
    hero3["arm_r"].rotation_euler = (math.radians(-105), 0, math.radians(10))
    hero3["arm_l"].rotation_euler = (math.radians(-85), 0, math.radians(-10))
    hero3["root"].keyframe_insert('location', frame=112)
    hero3["root"].keyframe_insert('rotation_euler', frame=112)
    hero3["arm_r"].keyframe_insert('rotation_euler', frame=112)
    hero3["arm_l"].keyframe_insert('rotation_euler', frame=112)

    # Frame 175..205: Spinning Tornado Strike shatters Diamond Wall ("Tiếp đi nào!")
    hero3["root"].location = (0.0, 1.0, 0.5)
    hero3["root"].rotation_euler = (0, 0, math.radians(150))
    hero3["root"].keyframe_insert('location', frame=170)
    hero3["root"].keyframe_insert('rotation_euler', frame=170)

    hero3["root"].location = (0.0, 1.45, 0.85)
    hero3["root"].rotation_euler = (0, 0, math.radians(510))
    hero3["arm_r"].rotation_euler = (math.radians(-98), 0, math.radians(-15))
    hero3["root"].keyframe_insert('location', frame=205)
    hero3["root"].keyframe_insert('rotation_euler', frame=205)
    hero3["arm_r"].keyframe_insert('rotation_euler', frame=205)

    # Frame 235: Lands facing camera ("Ôi cậu ngầu quá đi!")
    hero3["root"].location = (0.0, 0.8, 0.5)
    hero3["root"].rotation_euler = (0, 0, math.radians(385))
    hero3["root"].keyframe_insert('location', frame=235)
    hero3["root"].keyframe_insert('rotation_euler', frame=235)

    animate_lip_sync(hero3["mouth"], [(8, 60), (70, 130), (145, 225)])

    cam = create_vertical_camera(lens=24.0)
    animate_camera_cuts(cam, [
        # Cut 1 (0.0-2.6s): 3/4 Right-Front view of Challenger 3 boasting with Gold Wall emerging from Purple Portal
        (1, 78, (3.2, -2.4, 2.2), (2.5, -1.4, 2.0), (-0.2, 1.8, 1.4), (-0.2, 2.1, 1.5), 24.0),
        # Cut 2 (2.6-6.2s): 3/4 Action view as Gold & Diamond Wall explodes into yellow sparks
        (79, 186, (3.5, -1.0, 2.3), (2.7, 0.0, 2.0), (-0.2, 2.3, 1.5), (-0.2, 2.4, 1.5), 24.0),
        # Cut 3 (6.2-9.0s): Wide 3/4 celebration view framing Bridge, Blue Water & Cheering Left Spectators
        (187, scene.frame_end, (3.6, -3.2, 2.5), (2.8, -3.6, 2.4), (-0.6, 0.8, 1.3), (-0.6, 0.4, 1.3), 24.0),
    ])
    return scene


# -----------------------------------------------------------------------------
# SHOT 4: THE CLIMAX & INTERACTIVE CTA DILEMMA (26.0s – 35.0s / 270 Frames)
# @hackkertop1vc Herobrine steps up -> Crushed by Giant Obsidian Wall -> "Khoan đã các bạn!" CTA
# -----------------------------------------------------------------------------
def build_shot_4_climax(fps=30):
    scene = reset_scene(duration_sec=9.0, fps=fps)
    setup_lighting(
        scene,
        sun_color=(1.0, 0.95, 0.86),
        sun_energy=5.0,
        sun_angle=(-45, 25, -18),
        sky_color=(0.12, 0.54, 0.98, 1.0),
        horizon_color=(0.56, 0.86, 1.0, 1.0),
        sky_strength=1.32,
        point_lights=[
            ((1.5, 1.5, 3.2), (1.0, 0.92, 0.85), 240.0),
            ((0.0, 5.0, 3.5), (0.72, 0.16, 1.0), 210.0),
        ]
    )
    build_sky_clouds_and_sun(scene, scene.frame_end)
    build_outdoor_arena(scene, include_portal=True, include_trees=False)
    build_side_spectators(scene, scene.frame_end, exclude_name="Hero")

    # Herobrine starts angled 3/4 toward camera (rotation Z=35 deg) so glowing white eyes & face are clearly visible!
    herobrine = build_humanoid_character(
        "Herobrine", str(SKINS_DIR / "herobrine.png"),
        location=(0.0, 0.7, 0.5), rotation=(0, 0, math.radians(35)),
        is_herobrine=True
    )
    attach_fist_aura(herobrine, "HeroFist", color=(0.85, 0.95, 1.0, 1.0))

    # Wall 1 (Cobblestone): slides out f=10..55 and Herobrine smashes it easily!
    build_sliding_wall_and_shatter(
        scene, "Shot4_Wall1", "cobblestone",
        start_frame=10, impact_frame=55, frame_end=scene.frame_end,
        slide_start_y=5.4, impact_y=2.1, shatter=True,
        spark_color=(0.85, 0.95, 1.0, 1.0), alt_block_type="stone"
    )

    # Wall 2 (Colossal Unbreakable Obsidian & Crying Obsidian Wall - Tile 13 of mUkz_timeline.jpg):
    # Slams out at f=72..112 and pins Herobrine spread-eagle ("Ôi mẹ ơi! Khoan đã các bạn...")
    build_sliding_wall_and_shatter(
        scene, "Shot4_ObsidianBossWall", "obsidian",
        start_frame=72, impact_frame=112, frame_end=scene.frame_end,
        slide_start_y=5.4, impact_y=2.0, shatter=False,
        alt_block_type="crying_obsidian"
    )

    # Frames 1..30: Herobrine boasts to camera ("Cuối cùng cũng đến tôi! Xem tôi đây!")
    herobrine["root"].location = (0.0, 0.7, 0.5)
    herobrine["root"].rotation_euler = (0, 0, math.radians(35))
    herobrine["arm_r"].rotation_euler = (math.radians(-115), 0, math.radians(-18))
    herobrine["root"].keyframe_insert('location', frame=1)
    herobrine["root"].keyframe_insert('rotation_euler', frame=1)
    herobrine["arm_r"].keyframe_insert('rotation_euler', frame=1)

    # Frame 55: Turns 3/4 & smashes Wall 1 ("Vỡ ra nào!")
    herobrine["root"].location = (0.0, 1.35, 0.72)
    herobrine["root"].rotation_euler = (0, 0, math.radians(150))
    herobrine["arm_r"].rotation_euler = (math.radians(-98), 0, 0)
    herobrine["root"].keyframe_insert('location', frame=55)
    herobrine["root"].keyframe_insert('rotation_euler', frame=55)
    herobrine["arm_r"].keyframe_insert('rotation_euler', frame=55)

    herobrine["root"].location = (0.0, 1.1, 0.5)
    herobrine["root"].rotation_euler = (0, 0, math.radians(150))
    herobrine["root"].keyframe_insert('location', frame=104)
    herobrine["root"].keyframe_insert('rotation_euler', frame=104)

    # Frame 115: Flattened spread-eagle against the front of the Obsidian Wall (matching Tile 13 of mUkz_timeline.jpg!)
    herobrine["root"].location = (0.0, 0.65, 1.25)
    herobrine["root"].rotation_euler = (0, 0, 0)
    herobrine["arm_r"].rotation_euler = (0, 0, math.radians(-58))
    herobrine["arm_l"].rotation_euler = (0, 0, math.radians(58))
    herobrine["leg_r"].rotation_euler = (0, 0, math.radians(-35))
    herobrine["leg_l"].rotation_euler = (0, 0, math.radians(35))
    for p in (herobrine["root"], herobrine["arm_r"], herobrine["arm_l"], herobrine["leg_r"], herobrine["leg_l"]):
        p.keyframe_insert('location' if p == herobrine["root"] else 'rotation_euler', frame=116)
    herobrine["root"].keyframe_insert('rotation_euler', frame=116)

    # Struggles spread-eagle against the Obsidian Wall & Oak Bridge during the CTA (Tiles 14-17)
    for f in range(140, scene.frame_end + 1, 15):
        struggle = math.sin(f * 0.55) * math.radians(16)
        herobrine["root"].location = (0.0, 0.55, 0.95)
        herobrine["root"].rotation_euler = (0, 0, 0)
        herobrine["arm_r"].rotation_euler = (0, 0, math.radians(-58) + struggle)
        herobrine["arm_l"].rotation_euler = (0, 0, math.radians(58) - struggle)
        herobrine["root"].keyframe_insert('location', frame=f)
        herobrine["root"].keyframe_insert('rotation_euler', frame=f)
        herobrine["arm_r"].keyframe_insert('rotation_euler', frame=f)
        herobrine["arm_l"].keyframe_insert('rotation_euler', frame=f)

    animate_lip_sync(herobrine["mouth"], [(8, 50), (58, 115)])

    cam = create_vertical_camera(lens=24.0)
    animate_camera_cuts(cam, [
        # Cut 1 (0.0-2.6s / Tile 12): 3/4 Right-Front view of Herobrine boasting & smashing Wall 1
        (1, 78, (3.2, -2.2, 2.2), (2.5, -1.0, 2.0), (-0.2, 1.9, 1.5), (-0.2, 2.2, 1.5), 24.0),
        # Cut 2 (2.6-4.8s / Tile 13): Front-diagonal view as Obsidian Wall slams Herobrine spread-eagle!
        (79, 144, (2.6, -2.6, 2.2), (1.8, -2.8, 2.0), (-0.1, 1.3, 1.4), (0.0, 1.1, 1.3), 24.0),
        # Cut 3 (4.8-9.0s / Tiles 14-17): Scenic 3/4 CTA Orbit showing Desert, Green Cacti, Blue Water, Portal & Pinned Herobrine
        (145, scene.frame_end, (3.6, -3.6, 2.7), (-2.8, -4.0, 2.6), (0.0, 1.8, 1.5), (0.0, 1.8, 1.5), 24.0),
    ])
    return scene


# -----------------------------------------------------------------------------
# SHOT 5: RED LASER AWAKENING & FINALE (35.0s – 45.0s / 300 Frames)
# @hackkertop1vc Red Power-Up Beam (Tile 18) -> Super Awakened Herobrine smashes all walls (Tiles 19-20)!
# -----------------------------------------------------------------------------
def build_shot_5_cta(fps=30):
    scene = reset_scene(duration_sec=10.0, fps=fps)
    setup_lighting(
        scene,
        sun_color=(1.0, 0.96, 0.88),
        sun_energy=5.2,
        sun_angle=(-42, 26, -15),
        sky_color=(0.12, 0.54, 0.98, 1.0),
        horizon_color=(0.56, 0.86, 1.0, 1.0),
        sky_strength=1.35,
        point_lights=[
            ((1.5, 1.2, 3.0), (1.0, 0.35, 0.20), 260.0),
            ((0.0, 5.0, 3.5), (0.72, 0.18, 1.0), 200.0),
        ]
    )
    build_sky_clouds_and_sun(scene, scene.frame_end)
    build_outdoor_arena(scene, include_portal=True, include_trees=False)
    build_side_spectators(scene, scene.frame_end, exclude_name="Hero")

    # Treasure rewards unlocked on the side deck
    build_treasure_chest(scene, x=-3.5, y=2.4, z=0.85)
    build_floating_diamond("VictoryDia_L", location=(-3.5, 2.4, 1.85), frame_end=scene.frame_end, scale=0.42)

    # Super Awakened Herobrine on the Oak Bridge (starts facing 3/4 camera so we see him inside the crimson beam!)
    herobrine = build_humanoid_character(
        "HerobrineAwakened", str(SKINS_DIR / "herobrine.png"),
        location=(0.0, 0.6, 0.5), rotation=(0, 0, math.radians(32)),
        is_herobrine=True
    )
    attach_fist_aura(herobrine, "AwakenedRedR", color=(0.95, 0.08, 0.08, 1.0))

    # 1. Iconic Deep Crimson Power-Up Energy Pillar (matching Tile 18 of mUkz_timeline.jpg, f=1..55)
    # Placed slightly behind Herobrine (y=0.95) with textured deep-crimson shader so Herobrine is visible in front!
    tex_beam = resolve_block_texture("water_still.png")
    m_beam = get_or_create_texture_material(
        "mat_power_beam_crimson", tex_beam,
        is_emissive=True, emission_strength=1.05,
        tint_color=(0.95, 0.04, 0.04, 1.0), roughness=0.15
    )
    beam = create_voxel_cube("RedPowerBeamPillar", size=1.0, mat=m_beam)
    beam.location = (0.0, 1.05, 4.5)
    beam.scale = (0.72, 0.72, 9.0)
    beam.keyframe_insert('location', frame=1)
    beam.keyframe_insert('scale', frame=1)
    beam.scale = (0.92, 0.92, 9.0)
    beam.keyframe_insert('scale', frame=28)
    beam.scale = (0.0001, 0.0001, 0.0001)
    beam.location = (0.0, 1.05, -100.0)
    beam.keyframe_insert('scale', frame=55)
    beam.keyframe_insert('location', frame=55)
    beam.keyframe_insert('scale', frame=scene.frame_end)
    beam.keyframe_insert('location', frame=scene.frame_end)

    # 2. Crushing Obsidian Wall explodes at f=32 when the Red Beam strikes!
    build_sliding_wall_and_shatter(
        scene, "Shot5_ObsidianBreak", "obsidian",
        start_frame=1, impact_frame=32, frame_end=scene.frame_end,
        slide_start_y=2.2, impact_y=1.9, shatter=True,
        spark_color=(1.0, 0.20, 0.08, 1.0), alt_block_type="gold_block"
    )

    # 3. Barrage Wall 2 (TNT & Gold Wall - Tile 20): slides out f=65..125 and explodes!
    build_sliding_wall_and_shatter(
        scene, "Shot5_BarrageWall2", "tnt",
        start_frame=65, impact_frame=125, frame_end=scene.frame_end,
        slide_start_y=5.4, impact_y=2.1, shatter=True,
        spark_color=(1.0, 0.35, 0.12, 1.0), alt_block_type="gold_block"
    )

    # 4. Barrage Wall 3 (Diamond & Obsidian Final Wall): slides out f=140..198 and explodes!
    build_sliding_wall_and_shatter(
        scene, "Shot5_BarrageWall3", "diamond_block",
        start_frame=140, impact_frame=198, frame_end=scene.frame_end,
        slide_start_y=5.4, impact_y=2.1, shatter=True,
        spark_color=(0.20, 0.95, 1.0, 1.0), alt_block_type="obsidian"
    )

    # Herobrine rises in Red Beam facing camera (f=1..55, "Đáng ghét! Mày dám đè ông sao?"), then punches walls!
    herobrine["root"].location = (0.0, 0.55, 0.65)
    herobrine["root"].rotation_euler = (0, 0, math.radians(32))
    herobrine["arm_r"].rotation_euler = (math.radians(-140), 0, math.radians(-25))
    herobrine["arm_l"].rotation_euler = (math.radians(-140), 0, math.radians(25))
    herobrine["root"].keyframe_insert('location', frame=1)
    herobrine["root"].keyframe_insert('rotation_euler', frame=1)
    herobrine["arm_r"].keyframe_insert('rotation_euler', frame=1)
    herobrine["arm_l"].keyframe_insert('rotation_euler', frame=1)

    # Power-up levitation at f=32
    herobrine["root"].location = (0.0, 0.55, 0.98)
    herobrine["root"].rotation_euler = (0, 0, math.radians(25))
    herobrine["root"].keyframe_insert('location', frame=32)
    herobrine["root"].keyframe_insert('rotation_euler', frame=32)

    # Turns 3/4 toward Portal at f=65 ("Chúng mày tới đây đi nào!")
    herobrine["root"].location = (0.0, 1.0, 0.5)
    herobrine["root"].rotation_euler = (0, 0, math.radians(148))
    herobrine["arm_r"].rotation_euler = (math.radians(50), 0, math.radians(-20))
    herobrine["root"].keyframe_insert('location', frame=65)
    herobrine["root"].keyframe_insert('rotation_euler', frame=65)
    herobrine["arm_r"].keyframe_insert('rotation_euler', frame=65)

    # Mega Punch 1 at f=125 ("Tao sẽ đập hết chúng mày!")
    herobrine["root"].location = (0.0, 1.5, 0.88)
    herobrine["root"].rotation_euler = (0, 0, math.radians(155))
    herobrine["arm_r"].rotation_euler = (math.radians(-105), 0, math.radians(8))
    herobrine["arm_l"].rotation_euler = (math.radians(-95), 0, math.radians(-8))
    herobrine["root"].keyframe_insert('location', frame=125)
    herobrine["root"].keyframe_insert('rotation_euler', frame=125)
    herobrine["arm_r"].keyframe_insert('rotation_euler', frame=125)
    herobrine["arm_l"].keyframe_insert('rotation_euler', frame=125)

    # Mega Punch 2 at f=198 ("Cút hết cho tao!")
    herobrine["root"].location = (0.0, 1.0, 0.5)
    herobrine["arm_r"].rotation_euler = (math.radians(55), 0, math.radians(-25))
    herobrine["root"].keyframe_insert('location', frame=165)
    herobrine["arm_r"].keyframe_insert('rotation_euler', frame=165)

    herobrine["root"].location = (0.0, 1.55, 0.92)
    herobrine["arm_r"].rotation_euler = (math.radians(-110), 0, 0)
    herobrine["root"].keyframe_insert('location', frame=198)
    herobrine["arm_r"].keyframe_insert('rotation_euler', frame=198)

    # Turns to camera in victory pose at f=228..300 ("Chúng mày thấy sao hả!")
    herobrine["root"].location = (0.0, 0.7, 0.5)
    herobrine["root"].rotation_euler = (0, 0, math.radians(25))
    herobrine["arm_r"].rotation_euler = (math.radians(-145), 0, math.radians(-22))
    herobrine["arm_l"].rotation_euler = (math.radians(-145), 0, math.radians(22))
    herobrine["root"].keyframe_insert('location', frame=228)
    herobrine["root"].keyframe_insert('rotation_euler', frame=228)
    herobrine["arm_r"].keyframe_insert('rotation_euler', frame=228)
    herobrine["arm_l"].keyframe_insert('rotation_euler', frame=228)

    animate_lip_sync(herobrine["mouth"], [(10, 65), (75, 145), (155, 235)])

    cam = create_vertical_camera(lens=24.0)
    animate_camera_cuts(cam, [
        # Cut 1 (0.0-2.2s / Tile 18): 3/4 Right-Front view of Crimson Power-Up Beam & Herobrine awakening
        (1, 66, (3.3, -2.6, 2.4), (2.6, -1.8, 2.1), (-0.2, 1.6, 1.6), (-0.2, 1.8, 1.5), 24.0),
        # Cut 2 (2.2-6.8s / Tiles 19-20): Dynamic 3/4 view as Awakened Herobrine obliterates TNT & Diamond Walls
        (67, 204, (3.5, -1.0, 2.3), (2.7, 0.0, 2.1), (-0.2, 2.3, 1.5), (-0.2, 2.4, 1.5), 24.0),
        # Cut 3 (6.8-10.0s): Wide triumphant finale framing Bridge, Blue Water, Cacti, Treasures & Heroes
        (205, scene.frame_end, (3.4, -3.4, 2.5), (-2.6, -3.8, 2.5), (-0.3, 1.2, 1.4), (-0.2, 1.2, 1.4), 24.0),
    ])
    return scene


# -----------------------------------------------------------------------------
# BIOME: OAK FOREST TREEHOUSE (Căn Cứ Nhà Trên Cây)
# -----------------------------------------------------------------------------
def build_treehouse_environment(scene):
    """
    Constructs a lush Minecraft Treehouse environment.
    Design:
    - Ground grass terrain (X: -7..7, Y: -7..7, Z: 0)
    - Front water clutch pool (X: -2..3, Y: -2..1, Z: 0)
    - Treehouse elevated deck at Z=3.0 (oak_planks, X: -2..2, Y: 0..3)
    - Back ladder column at (0, 3.5, 1..3) connecting ground to deck
    - Treasure chest at (0.0, 2.3, 3.5) on deck
    - 4 Oak Trees positioned at BACK and SIDES so the front camera corridor (Y <= 0) is 100% UNBLOCKED!
      Tree 1 (Back-Left): (-3.5, 4.0)
      Tree 2 (Back-Right): (3.5, 4.0)
      Tree 3 (Side-Left): (-4.0, 1.0)
      Tree 4 (Side-Right): (4.0, 1.0)
    """
    col = bpy.data.collections.new("TreehouseEnvironment")
    scene.collection.children.link(col)
    
    # 1. Ground grass terrain
    for x in range(-7, 8):
        for y in range(-7, 8):
            # Water pond for clutch jump at (X: -2..3, Y: -2..1, Z: 0)
            if -2 <= x <= 3 and -2 <= y <= 1:
                build_minecraft_block(scene, "water_still", x, y, 0, collection=col)
            else:
                build_minecraft_block(scene, "grass_block_top", x, y, 0, collection=col)

    # 2. Four Giant Oak Trees at back and sides (leaves never intersect frontal camera corridor)
    tree_coords = [(-3.5, 4.0), (3.5, 4.0), (-4.0, 1.0), (4.0, 1.0)]
    for tx, ty in tree_coords:
        for tz in range(1, 9):
            build_minecraft_block(scene, "oak_log", tx, ty, tz, collection=col)
        for lx in range(int(tx - 2), int(tx + 3)):
            for ly in range(int(ty - 2), int(ty + 3)):
                for lz in range(6, 9):
                    if abs(lx - tx) >= 2 and abs(ly - ty) >= 2 and lz == 8:
                        continue
                    # Keep frontal camera corridor (y <= 0, |x| <= 2.5) clear of low leaves
                    if ly <= 0 and abs(lx) <= 2.5 and lz <= 7:
                        continue
                    build_minecraft_block(scene, "oak_leaves", lx, ly, lz, collection=col)
        for lx in range(int(tx - 1), int(tx + 2)):
            for ly in range(int(ty - 1), int(ty + 2)):
                build_minecraft_block(scene, "oak_leaves", lx, ly, 9, collection=col)

    # 3. Elevated Treehouse Wooden Deck at Z=3 (X: -2..2, Y: 0..3)
    for px in range(-2, 3):
        for py in range(0, 4):
            build_minecraft_block(scene, "oak_planks", px, py, 3, collection=col)

    # Treehouse back support stilts (oak_log at Z=1..2 under back deck corners)
    for sx, sy in [(-2, 3), (2, 3)]:
        for sz in range(1, 3):
            build_minecraft_block(scene, "oak_log", sx, sy, sz, collection=col)

    # Wooden ladder column at back (0, 3.5) from ground Z=1 up to deck Z=3
    for lz in range(1, 4):
        build_minecraft_block(scene, "oak_log", 0, 3.5, lz, collection=col)

    # Treasure chest at (0.0, 2.3, 3.5)
    build_treasure_chest(scene, 0.0, 2.3, 3.5)
    return col


def build_treehouse_shot_1_hook(fps=30):
    """
    Shot 1 (0.0s – 8.0s / 240 Frames):
    Steve, Alex & Maizen JJ discover the empty treasure chest on the treehouse deck.
    Camera glides in front of the treehouse in an unblocked 3/4 cinematic shot.
    """
    scene = reset_scene(duration_sec=8.0, fps=fps)
    setup_lighting(
        scene,
        sun_color=(1.0, 0.98, 0.88),
        sun_energy=5.8,
        sun_angle=(-40, 20, -25),
        sky_color=(0.14, 0.58, 0.98, 1.0),
        horizon_color=(0.60, 0.88, 1.0, 1.0),
        sky_strength=1.4,
        point_lights=[
            ((0.0, 2.0, 5.0), (1.0, 0.95, 0.85), 260.0),
            ((1.5, -0.5, 4.5), (0.4, 0.85, 1.0), 180.0),
        ]
    )
    build_sky_clouds_and_sun(scene, scene.frame_end)
    build_treehouse_environment(scene)

    steve = build_humanoid_character("Steve", str(SKINS_DIR / "steve.png"), location=(0.6, 1.2, 3.5), rotation=(0, 0, math.radians(20)))
    alex = build_humanoid_character("Alex", str(SKINS_DIR / "alex.png"), location=(-0.7, 1.2, 3.5), rotation=(0, 0, math.radians(-30)))
    maizen = build_humanoid_character("MaizenJJ", str(SKINS_DIR / "maizen_jj.png"), location=(0.0, 2.2, 3.5), rotation=(0, 0, math.radians(10)))

    # Alex waves hands angrily at empty chest
    alex["arm_r"].rotation_euler = (math.radians(-110), 0, math.radians(-25))
    alex["arm_l"].rotation_euler = (math.radians(-50), 0, math.radians(15))
    alex["arm_r"].keyframe_insert('rotation_euler', frame=1)
    alex["arm_l"].keyframe_insert('rotation_euler', frame=1)

    alex["arm_r"].rotation_euler = (math.radians(-145), 0, math.radians(-35))
    alex["arm_l"].rotation_euler = (math.radians(-130), 0, math.radians(30))
    alex["arm_r"].keyframe_insert('rotation_euler', frame=120)
    alex["arm_l"].keyframe_insert('rotation_euler', frame=120)

    steve["arm_r"].rotation_euler = (math.radians(-135), 0, math.radians(-20))
    steve["arm_r"].keyframe_insert('rotation_euler', frame=60)
    steve["head"].rotation_euler = (math.radians(25), 0, math.radians(30))
    steve["head"].keyframe_insert('rotation_euler', frame=60)

    animate_lip_sync(alex["mouth"], [(10, 65), (75, 140), (150, 220)])
    animate_lip_sync(steve["mouth"], [(80, 130), (160, 210)])
    animate_eye_blinks(alex["eyelids"], scene.frame_end, interval_frames=60)
    animate_eye_blinks(steve["eyelids"], scene.frame_end, interval_frames=70)

    # Completely unblocked frontal 3/4 camera cuts
    cam = create_vertical_camera(lens=24.0)
    animate_camera_cuts(cam, [
        (1, 90, (1.6, -2.6, 4.8), (1.3, -2.0, 4.5), (0.0, 1.4, 4.3), (0.0, 1.4, 4.3), 24.0),
        (91, 165, (-1.4, -2.2, 4.7), (-1.1, -1.8, 4.5), (-0.3, 1.3, 4.3), (-0.3, 1.3, 4.3), 26.0),
        (166, scene.frame_end, (0.5, -2.4, 4.6), (0.3, -2.0, 4.5), (0.0, 1.4, 4.3), (0.0, 1.4, 4.3), 24.0),
    ])
    return scene


def build_treehouse_shot_2_tension(fps=30):
    """
    Shot 2 (8.0s – 17.0s / 270 Frames):
    Rising tension on the wooden deck. Alex questions Maizen JJ while a Creeper creeps
    out from the side branch right behind Steve!
    """
    scene = reset_scene(duration_sec=9.0, fps=fps)
    setup_lighting(
        scene,
        sun_color=(1.0, 0.95, 0.85),
        sun_energy=5.5,
        sun_angle=(-35, 15, -30),
        sky_color=(0.14, 0.58, 0.98, 1.0),
        horizon_color=(0.60, 0.88, 1.0, 1.0),
        sky_strength=1.35,
        point_lights=[((0.0, 1.5, 5.2), (1.0, 0.95, 0.85), 250.0)]
    )
    build_sky_clouds_and_sun(scene, scene.frame_end)
    build_treehouse_environment(scene)

    steve = build_humanoid_character("Steve", str(SKINS_DIR / "steve.png"), location=(0.4, 1.0, 3.5), rotation=(0, 0, math.radians(20)))
    alex = build_humanoid_character("Alex", str(SKINS_DIR / "alex.png"), location=(-0.7, 1.0, 3.5), rotation=(0, 0, math.radians(-35)))
    maizen = build_humanoid_character("MaizenJJ", str(SKINS_DIR / "maizen_jj.png"), location=(-0.1, 2.1, 3.5), rotation=(0, 0, math.radians(15)))
    creeper = build_creeper_character("Creeper", str(SKINS_DIR / "creeper.png"), location=(2.2, 1.2, 3.5), rotation=(0, 0, math.radians(160)))

    creeper["root"].location = (2.2, 1.2, 3.5)
    creeper["root"].keyframe_insert('location', frame=1)
    creeper["root"].location = (1.2, 1.0, 3.5)
    creeper["root"].keyframe_insert('location', frame=180)

    alex["arm_r"].rotation_euler = (math.radians(-90), 0, math.radians(-30))
    alex["arm_l"].rotation_euler = (math.radians(-90), 0, math.radians(30))
    alex["arm_r"].keyframe_insert('rotation_euler', frame=60)
    alex["arm_l"].keyframe_insert('rotation_euler', frame=60)

    animate_lip_sync(alex["mouth"], [(15, 80), (100, 175), (190, 250)])
    animate_lip_sync(maizen["mouth"], [(40, 110), (130, 200)])
    animate_eye_blinks(alex["eyelids"], scene.frame_end)
    animate_eye_blinks(steve["eyelids"], scene.frame_end)

    cam = create_vertical_camera(lens=24.0)
    animate_camera_cuts(cam, [
        (1, 105, (-1.2, -2.5, 4.8), (-0.9, -2.0, 4.6), (0.2, 1.2, 4.4), (0.2, 1.2, 4.4), 24.0),
        (106, scene.frame_end, (1.2, -2.6, 4.8), (0.9, -2.2, 4.6), (0.7, 1.0, 4.4), (0.7, 1.0, 4.4), 24.0),
    ])
    return scene


def build_treehouse_shot_3_pause(fps=30):
    """
    Shot 3 (17.0s – 26.0s / 270 Frames):
    Dramatic pause! Steve turns around hearing the fuse hiss 'sssss'.
    The Creeper puffs up and flashes, ready to detonate!
    """
    scene = reset_scene(duration_sec=9.0, fps=fps)
    setup_lighting(
        scene,
        sun_color=(1.0, 0.90, 0.80),
        sun_energy=5.2,
        sun_angle=(-30, 10, -35),
        sky_color=(0.14, 0.54, 0.95, 1.0),
        horizon_color=(0.60, 0.85, 1.0, 1.0),
        sky_strength=1.3,
        point_lights=[
            ((1.0, 1.0, 4.8), (1.0, 0.2, 0.2), 240.0),
            ((0.0, 1.0, 5.0), (1.0, 1.0, 1.0), 200.0)
        ]
    )
    build_sky_clouds_and_sun(scene, scene.frame_end)
    build_treehouse_environment(scene)

    steve = build_humanoid_character("Steve", str(SKINS_DIR / "steve.png"), location=(0.3, 0.9, 3.5), rotation=(0, 0, math.radians(20)))
    alex = build_humanoid_character("Alex", str(SKINS_DIR / "alex.png"), location=(-0.8, 1.0, 3.5), rotation=(0, 0, math.radians(-30)))
    creeper = build_creeper_character("Creeper", str(SKINS_DIR / "creeper.png"), location=(1.1, 0.9, 3.5), rotation=(0, 0, math.radians(160)))

    # Steve turns toward Creeper (110 deg so frontal/side camera sees 3/4 of his face!)
    steve["root"].rotation_euler = (0, 0, math.radians(20))
    steve["root"].keyframe_insert('rotation_euler', frame=1)
    steve["root"].rotation_euler = (0, 0, math.radians(115))
    steve["root"].keyframe_insert('rotation_euler', frame=45)

    # Creeper swelling animation (fuse hiss)
    for f in range(50, scene.frame_end, 15):
        pulse = 1.0 + 0.05 * (f - 50) / float(scene.frame_end - 50) + (0.09 if (f // 15) % 2 == 1 else -0.04)
        creeper["root"].scale = (pulse, pulse, pulse)
        creeper["root"].keyframe_insert('scale', frame=f)

    # Alex throws hands up in terror
    alex["arm_r"].rotation_euler = (math.radians(-160), 0, math.radians(-35))
    alex["arm_l"].rotation_euler = (math.radians(-160), 0, math.radians(35))
    alex["arm_r"].keyframe_insert('rotation_euler', frame=65)
    alex["arm_l"].keyframe_insert('rotation_euler', frame=65)

    animate_lip_sync(steve["mouth"], [(45, 110), (130, 210)])
    animate_lip_sync(alex["mouth"], [(120, 190), (200, 260)])
    animate_eye_blinks(steve["eyelids"], scene.frame_end)
    animate_eye_blinks(alex["eyelids"], scene.frame_end)

    cam = create_vertical_camera(lens=24.0)
    animate_camera_cuts(cam, [
        (1, 90, (1.8, -1.6, 4.6), (1.5, -1.3, 4.5), (0.7, 0.9, 4.3), (0.7, 0.9, 4.3), 24.0),
        (91, scene.frame_end, (-0.2, -2.4, 4.7), (0.0, -2.0, 4.6), (0.2, 0.9, 4.4), (0.2, 0.9, 4.4), 24.0),
    ])
    return scene


def build_treehouse_shot_4_climax(fps=30):
    """
    Shot 4 (26.0s – 35.0s / 270 Frames):
    Explosion & Water Clutch Jump!
    Creeper explodes in a flash of particle sparks, blasting wooden deck planks.
    Steve and Alex leap off the treehouse in an epic dive into the water pool!
    """
    scene = reset_scene(duration_sec=9.0, fps=fps)
    setup_lighting(
        scene,
        sun_color=(1.0, 0.85, 0.70),
        sun_energy=5.5,
        sun_angle=(-25, 5, -40),
        sky_color=(0.14, 0.50, 0.90, 1.0),
        horizon_color=(0.65, 0.80, 1.0, 1.0),
        sky_strength=1.35,
        point_lights=[
            ((1.0, 1.0, 4.5), (1.0, 0.95, 0.8), 450.0),
            ((0.5, -1.0, 1.5), (0.2, 0.8, 1.0), 300.0),
        ]
    )
    build_sky_clouds_and_sun(scene, scene.frame_end)
    build_treehouse_environment(scene)

    steve = build_humanoid_character("Steve", str(SKINS_DIR / "steve.png"), location=(0.3, 0.8, 3.5), rotation=(0, 0, math.radians(30)))
    alex = build_humanoid_character("Alex", str(SKINS_DIR / "alex.png"), location=(-0.4, 0.8, 3.5), rotation=(0, 0, math.radians(30)))

    # Sprint to edge
    steve["root"].location = (0.3, 0.8, 3.5)
    steve["root"].keyframe_insert('location', frame=1)
    steve["root"].location = (0.4, 0.0, 3.5)
    steve["root"].keyframe_insert('location', frame=35)

    alex["root"].location = (-0.4, 0.8, 3.5)
    alex["root"].keyframe_insert('location', frame=1)
    alex["root"].location = (0.0, 0.0, 3.5)
    alex["root"].keyframe_insert('location', frame=35)

    # Leap toward water pool (mid-air apex at f=70)
    steve["root"].location = (0.5, -0.5, 4.3)
    steve["root"].rotation_euler = (math.radians(-65), 0, math.radians(30))
    steve["root"].keyframe_insert('location', frame=70)
    steve["root"].keyframe_insert('rotation_euler', frame=70)

    # Splashdown into water pool at (0.5, -1.2, 0.4)
    steve["root"].location = (0.5, -1.2, 0.4)
    steve["root"].rotation_euler = (math.radians(-15), 0, math.radians(20))
    steve["root"].keyframe_insert('location', frame=125)
    steve["root"].keyframe_insert('rotation_euler', frame=125)

    alex["root"].location = (0.0, -0.5, 4.1)
    alex["root"].rotation_euler = (math.radians(-60), 0, math.radians(30))
    alex["root"].keyframe_insert('location', frame=75)
    alex["root"].keyframe_insert('rotation_euler', frame=75)

    alex["root"].location = (0.0, -1.2, 0.4)
    alex["root"].rotation_euler = (math.radians(-10), 0, math.radians(20))
    alex["root"].keyframe_insert('location', frame=135)
    alex["root"].keyframe_insert('rotation_euler', frame=135)

    # Explosion particles (compact size so they sparkle without occluding camera)
    for i in range(12):
        chunk = create_voxel_cube(f"ExplosionChunk_{i}", size=0.15, mat=create_solid_color_material(f"mat_chunk_{i}", (0.95, 0.65, 0.15, 1.0), is_emissive=True, emission_strength=4.0))
        chunk.location = (1.0, 1.0, 4.0)
        chunk.keyframe_insert('location', frame=35)
        angle = i * (math.pi / 6.0)
        chunk.location = (1.0 + math.cos(angle) * 1.8, 1.0 + math.sin(angle) * 1.8, 4.8)
        chunk.keyframe_insert('location', frame=70)
        chunk.location = (1.0 + math.cos(angle) * 2.2, 1.0 + math.sin(angle) * 2.2, 0.4)
        chunk.keyframe_insert('location', frame=110)

    cam = create_vertical_camera(lens=24.0)
    animate_camera_cuts(cam, [
        (1, 75, (1.8, -2.8, 4.8), (1.4, -2.4, 4.2), (0.3, 0.3, 3.8), (0.3, 0.1, 3.2), 24.0),
        (76, scene.frame_end, (1.6, -3.2, 2.8), (1.2, -2.8, 2.4), (0.3, -0.8, 1.6), (0.3, -0.8, 1.2), 24.0),
    ])
    return scene


def build_treehouse_shot_5_cta(fps=30):
    """
    Shot 5 (35.0s – 45.0s / 300 Frames):
    Victory Water Clutch & Call to Action (CTA)!
    Steve & Alex emerge safely from the water pool, waving triumphantly to the camera.
    Warm sunset lighting with room for Like & Subscribe CTA buttons!
    """
    scene = reset_scene(duration_sec=10.0, fps=fps)
    setup_lighting(
        scene,
        sun_color=(1.0, 0.65, 0.35),
        sun_energy=5.8,
        sun_angle=(-20, 0, -45),
        sky_color=(0.18, 0.40, 0.85, 1.0),
        horizon_color=(0.95, 0.55, 0.25, 1.0),
        sky_strength=1.45,
        point_lights=[
            ((0.4, -1.0, 2.5), (1.0, 0.85, 0.5), 280.0),
            ((0.0, 1.0, 3.5), (0.2, 0.8, 1.0), 180.0)
        ]
    )
    build_sky_clouds_and_sun(scene, scene.frame_end)
    build_treehouse_environment(scene)

    steve = build_humanoid_character("Steve", str(SKINS_DIR / "steve.png"), location=(0.0, -1.0, 0.4), rotation=(0, 0, math.radians(10)))
    alex = build_humanoid_character("Alex", str(SKINS_DIR / "alex.png"), location=(0.8, -1.0, 0.4), rotation=(0, 0, math.radians(-10)))

    # Waving triumphantly
    for f in range(25, scene.frame_end, 20):
        wave = math.radians(25) if (f // 20) % 2 == 1 else math.radians(-15)
        steve["arm_r"].rotation_euler = (math.radians(-135) + wave, 0, math.radians(-25))
        alex["arm_l"].rotation_euler = (math.radians(-135) - wave, 0, math.radians(25))
        steve["arm_r"].keyframe_insert('rotation_euler', frame=f)
        alex["arm_l"].keyframe_insert('rotation_euler', frame=f)

    animate_lip_sync(steve["mouth"], [(20, 80), (95, 165), (180, 260)])
    animate_lip_sync(alex["mouth"], [(30, 90), (110, 180)])
    animate_eye_blinks(steve["eyelids"], scene.frame_end)
    animate_eye_blinks(alex["eyelids"], scene.frame_end)

    cam = create_vertical_camera(lens=24.0)
    animate_camera_cuts(cam, [
        (1, 100, (0.4, -3.8, 1.8), (0.4, -3.4, 1.7), (0.4, -1.0, 1.3), (0.4, -1.0, 1.3), 24.0),
        (101, 200, (0.4, -3.2, 1.7), (0.4, -2.9, 1.6), (0.4, -1.0, 1.35), (0.4, -1.0, 1.35), 24.0),
        (201, scene.frame_end, (0.4, -4.0, 2.0), (0.4, -3.6, 1.9), (0.4, -1.0, 1.4), (0.4, -1.0, 1.4), 22.0),
    ])
    return scene


# -----------------------------------------------------------------------------
# Shot Registry & Multi-Biome Render Dispatcher
# -----------------------------------------------------------------------------
BIOME_SHOT_BUILDERS = {
    "nether_portal_arena": {
        1: ("shot1_hook.mp4", build_shot_1_hook),
        2: ("shot2_tension.mp4", build_shot_2_tension),
        3: ("shot3_pause.mp4", build_shot_3_pause),
        4: ("shot4_climax.mp4", build_shot_4_climax),
        5: ("shot5_cta.mp4", build_shot_5_cta),
    },
    "oak_forest_treehouse": {
        1: ("shot1_hook.mp4", build_treehouse_shot_1_hook),
        2: ("shot2_tension.mp4", build_treehouse_shot_2_tension),
        3: ("shot3_pause.mp4", build_treehouse_shot_3_pause),
        4: ("shot4_climax.mp4", build_treehouse_shot_4_climax),
        5: ("shot5_cta.mp4", build_treehouse_shot_5_cta),
    },
}

# Legacy fallback
SHOT_BUILDERS = BIOME_SHOT_BUILDERS["nether_portal_arena"]


def resolve_biome_builders(biome_id: str) -> dict:
    """Resolves shot builder registry for a given biome with smart fuzzy fallback."""
    b_id = (biome_id or "nether_portal_arena").strip().lower()
    if b_id in BIOME_SHOT_BUILDERS:
        return BIOME_SHOT_BUILDERS[b_id]
    if any(k in b_id for k in ["tree", "forest", "oak", "wood"]):
        return BIOME_SHOT_BUILDERS["oak_forest_treehouse"]
    return BIOME_SHOT_BUILDERS["nether_portal_arena"]


def render_shot_to_mp4(shot_idx: int, output_dir: Path, temp_dir: Path, fps=30, dry_run=False, biome: str = "nether_portal_arena") -> Path:
    """
    Renders frames for the given shot index and biome, encodes them with FFmpeg into 1080x1920 MP4,
    and returns the path to the verified output video file.
    """
    builders = resolve_biome_builders(biome)
    if shot_idx not in builders:
        raise ValueError(f"Unknown shot index: {shot_idx}")
        
    shot_filename, builder_fn = builders[shot_idx]
    final_output_path = output_dir / shot_filename
    shot_frame_dir = temp_dir / f"shot_{shot_idx}"
    shot_frame_dir.mkdir(parents=True, exist_ok=True)
    output_dir.mkdir(parents=True, exist_ok=True)
    
    print(f"\n[BIOME] Building shot {shot_idx} for biome '{biome}' using {builder_fn.__name__}...")
    builder_fn(fps=fps)
    scene = bpy.context.scene
    
    if dry_run:
        scene.frame_end = min(scene.frame_start + int(1.0 * fps) - 1, scene.frame_end)
        print(f"[DRY-RUN] Rendering shot {shot_idx} ({scene.frame_start} to {scene.frame_end})")
        
    frame_pattern = str(shot_frame_dir / "frame_#####.png")
    scene.render.filepath = frame_pattern
    
    print(f"\n========================================================")
    print(f"🎬 RENDERING 3D SHOT {shot_idx}: {shot_filename} ({biome})")
    print(f"   Frames: {scene.frame_start} to {scene.frame_end} ({scene.frame_end - scene.frame_start + 1} frames)")
    print(f"   Target: {final_output_path}")
    print(f"========================================================")
    
    bpy.ops.render.render(animation=True)
    
    ffmpeg_bin = get_ffmpeg_binary()
    input_pattern = str(shot_frame_dir / "frame_%05d.png")
    
    cmd = [
        ffmpeg_bin,
        "-y",
        "-framerate", str(fps),
        "-i", input_pattern,
        "-r", "30",
        "-c:v", "libx264",
        "-pix_fmt", "yuv420p",
        "-preset", "fast",
        "-crf", "18",
        str(final_output_path)
    ]
    
    print(f"[FFMPEG] Encoding {final_output_path.name}...")
    proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if proc.returncode != 0:
        print(f"FFmpeg error: {proc.stderr}")
        raise RuntimeError(f"FFmpeg failed with exit code {proc.returncode}")
        
    print(f"✅ Successfully rendered and encoded: {final_output_path} ({final_output_path.stat().st_size:,} bytes)")
    
    shutil.rmtree(shot_frame_dir, ignore_errors=True)
    return final_output_path


def main():
    if "--" in sys.argv:
        args_list = sys.argv[sys.argv.index("--") + 1:]
    else:
        args_list = sys.argv[1:]
        
    parser = argparse.ArgumentParser(description="Headless 3D Minecraft Shot Builder for Blender")
    parser.add_argument("--shot", default="all", help="Shot to render: 1, 2, 3, 4, 5, or 'all'")
    parser.add_argument("--biome", default="nether_portal_arena", help="Biome theme: nether_portal_arena, oak_forest_treehouse")
    parser.add_argument("--output-dir", default=str(DEFAULT_OUTPUT_DIR), help="Output directory for MP4 clips")
    parser.add_argument("--temp-dir", default=str(DEFAULT_TEMP_DIR), help="Temporary frame render directory")
    parser.add_argument("--fps", type=int, default=30, help="Frames per second")
    parser.add_argument("--dry-run", action="store_true", help="Render only a fast 1-second clip per shot")
    
    args = parser.parse_args(args_list)
    output_dir = Path(args.output_dir).resolve()
    temp_dir = Path(args.temp_dir).resolve()
    
    if args.shot.lower() == "all":
        shots_to_render = [1, 2, 3, 4, 5]
    else:
        shots_to_render = [int(s.strip()) for s in args.shot.split(",") if s.strip().isdigit()]
        
    rendered_files = []
    for s_idx in shots_to_render:
        out_file = render_shot_to_mp4(s_idx, output_dir, temp_dir, fps=args.fps, dry_run=args.dry_run, biome=args.biome)
        rendered_files.append(out_file)
        
    print("\n========================================================")
    print(f"🎉 3D SHOTS PIPELINE COMPLETE: {len(rendered_files)} shot(s) generated ({args.biome}).")
    for f in rendered_files:
        print(f"  • {f.name}: {f.stat().st_size:,} bytes")
    print("========================================================\n")


if __name__ == "__main__":
    main()
