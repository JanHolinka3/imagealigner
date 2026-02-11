'''
Survey Image Aligner Addon
Created for aligning image planes based on two points on image plane and two points in 3D space
'''

bl_info = {
    "name": "Survey Image Aligner",
    "author": "Jan Holinka",
    "version": (1, 0, 0),
    "blender": (5, 0, 0),
    "location": "View3D > Sidebar > Survey",
    "description": "Align image plane based on two points on image and two points in 3D space (X,Y only)",
    "category": "Survey",
}

if "bpy" in locals():
    import importlib
    for _mod in (
        properties,
        operators,
        ui,
    ):
        importlib.reload(_mod)
else:
    from . import (
        properties,
        operators,
        ui,
    )

import bpy

blender_classes = [
    ui.VIEW3D_PT_survey_image_aligner,
    operators.SURVEY_OT_align_image,
]


def register():
    """Registruje všechny třídy a properties"""
    try:
        unregister()
    except:
        pass
    
    for blender_class in blender_classes:
        try:
            bpy.utils.register_class(blender_class)
        except ValueError:
            pass
    
    properties.register_properties()


def unregister():
    """Odregistruje všechny třídy a properties"""
    properties.unregister_properties()
    
    for blender_class in blender_classes:
        bpy.utils.unregister_class(blender_class)
