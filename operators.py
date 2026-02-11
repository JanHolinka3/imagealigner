'''
Operators for Survey Image Aligner
'''

import bpy
import mathutils
from mathutils import Vector, Matrix
import math


class SURVEY_OT_align_image(bpy.types.Operator):
    """Align image plane based on two points on image and two points in 3D space"""
    bl_idname = "survey.align_image"
    bl_label = "Align Image Plane"
    bl_options = {'REGISTER', 'UNDO'}
    
    @classmethod
    def poll(cls, context):
        scene = context.scene
        return (scene.survey_align_image_point_1 and
                scene.survey_align_image_point_2 and
                scene.survey_align_space_point_1 and
                scene.survey_align_space_point_2 and
                scene.survey_align_image_plane)
    
    def execute(self, context):
        scene = context.scene
        
        img_point_1 = scene.survey_align_image_point_1
        img_point_2 = scene.survey_align_image_point_2
        space_point_1 = scene.survey_align_space_point_1
        space_point_2 = scene.survey_align_space_point_2
        image_plane = scene.survey_align_image_plane
        
        # 4 body v globálním prostoru
        img_pos_1 = Vector((img_point_1.matrix_world.translation.x, img_point_1.matrix_world.translation.y, 0))
        img_pos_2 = Vector((img_point_2.matrix_world.translation.x, img_point_2.matrix_world.translation.y, 0))
        space_pos_1 = Vector((space_point_1.matrix_world.translation.x, space_point_1.matrix_world.translation.y, 0))
        space_pos_2 = Vector((space_point_2.matrix_world.translation.x, space_point_2.matrix_world.translation.y, 0))           
        
        img_vec = img_pos_2 - img_pos_1
        space_vec = space_pos_2 - space_pos_1
        
        if space_vec.length < 0.0001:
            self.report({'ERROR'}, "Space points are too close together")
            return {'CANCELLED'}
        if img_vec.length < 0.0001:
            self.report({'ERROR'}, "Image points are too close together")
            return {'CANCELLED'}
        
        # T(p) = space_pos_1 + scale * R(p - img_pos_1)  … otočit, naškálovat kolem img_pos_1, posunout
        scale_factor = space_vec.length / img_vec.length
        space_angle = math.atan2(space_vec.y, space_vec.x)
        img_angle = math.atan2(img_vec.y, img_vec.x)
        rotation_angle = space_angle - img_angle
        
        R = Matrix.Rotation(rotation_angle, 3, 'Z')
        # T(p) = R @ (scale * (p - img_pos_1)) + space_pos_1 = scale * R @ p + (space_pos_1 - scale * R @ img_pos_1)
        t = space_pos_1 - scale_factor * (R @ img_pos_1)
        
        # 4x4 transform: T_matrix @ p = R @ (scale * p) + t
        S = Matrix.Identity(4)
        S[0][0], S[1][1] = scale_factor, scale_factor
        T_mat = Matrix.Translation(t) @ R.to_4x4() @ S
        
        # Aplikovat na image plane: nová matrix = T @ současná matrix
        image_plane.matrix_world = T_mat @ image_plane.matrix_world
        
        self.report({'INFO'}, f"Image plane aligned. Scale: {scale_factor:.4f}, Rotation: {math.degrees(rotation_angle):.2f}°")
        
        return {'FINISHED'}
