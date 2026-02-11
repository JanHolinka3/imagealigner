'''
UI Panel for Survey Image Aligner
'''

import bpy


class VIEW3D_PT_survey_image_aligner(bpy.types.Panel):
    """Panel pro Survey Image Aligner"""
    bl_label = "Survey Image Aligner"
    bl_idname = "VIEW3D_PT_survey_image_aligner"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "Survey"
    
    def draw(self, context):
        layout = self.layout
        scene = context.scene
        
        # Image Plane (první)
        box = layout.box()
        box.label(text="Image Plane", icon='IMAGE_DATA')
        box.prop(scene, "survey_align_image_plane", text="")
        
        # Body na image plane
        box = layout.box()
        box.label(text="Image Points", icon='EMPTY_AXIS')
        box.prop(scene, "survey_align_image_point_1", text="Point 1")
        box.prop(scene, "survey_align_image_point_2", text="Point 2")
        
        # Body v prostoru
        box = layout.box()
        box.label(text="Space Points", icon='OBJECT_ORIGIN')
        box.prop(scene, "survey_align_space_point_1", text="Point 1")
        box.prop(scene, "survey_align_space_point_2", text="Point 2")
        
        layout.separator()
        
        row = layout.row()
        row.scale_y = 1.5
        row.operator("survey.align_image", text="Align Image Plane", icon='ORIENTATION_GIMBAL')
