'''
Properties for Survey Image Aligner
'''

import bpy


def register_properties():
    """Registruje všechny properties"""
    bpy.types.Scene.survey_align_image_point_1 = bpy.props.PointerProperty(
        type=bpy.types.Object,
        name="Image Point 1",
        description="First point on image plane (Empty object)",
        poll=lambda self, obj: obj.type == 'EMPTY'
    )
    
    bpy.types.Scene.survey_align_image_point_2 = bpy.props.PointerProperty(
        type=bpy.types.Object,
        name="Image Point 2",
        description="Second point on image plane (Empty object)",
        poll=lambda self, obj: obj.type == 'EMPTY'
    )
    
    bpy.types.Scene.survey_align_space_point_1 = bpy.props.PointerProperty(
        type=bpy.types.Object,
        name="Space Point 1",
        description="First point in 3D space (Empty object)",
        poll=lambda self, obj: obj.type == 'EMPTY'
    )
    
    bpy.types.Scene.survey_align_space_point_2 = bpy.props.PointerProperty(
        type=bpy.types.Object,
        name="Space Point 2",
        description="Second point in 3D space (Empty object)",
        poll=lambda self, obj: obj.type == 'EMPTY'
    )
    
    bpy.types.Scene.survey_align_image_plane = bpy.props.PointerProperty(
        type=bpy.types.Object,
        name="Image Plane",
        description="Image plane object to align",
        poll=lambda self, obj: obj.type in {'MESH', 'EMPTY'}
    )


def unregister_properties():
    """Odregistruje všechny properties"""
    del bpy.types.Scene.survey_align_image_point_1
    del bpy.types.Scene.survey_align_image_point_2
    del bpy.types.Scene.survey_align_space_point_1
    del bpy.types.Scene.survey_align_space_point_2
    del bpy.types.Scene.survey_align_image_plane
