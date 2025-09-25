bl_info = {
    "name": "Select Meshes by UV Map Count",
    "author": "eClair",
    "version": (0, 1, 0),
    "blender": (4, 5, 0),
    "location": "View3D > Select > Select Meshes by UV Map Count",
    "description": "Select mesh objects based on their number of UV maps",
    "category": "Object",
}

import bpy

class OBJECT_OT_select_by_uv_count(bpy.types.Operator):
    """Select mesh objects based on UV map count"""
    bl_idname = "object.select_by_uv_count"
    bl_label = "Select Meshes by UV Map Count"
    bl_options = {'REGISTER', 'UNDO'}
    
    uv_threshold: bpy.props.IntProperty(
        name="UV Map Threshold",
        description="Select meshes with this many UV maps or fewer",
        default=1,
        min=0,
        max=8
    )
    
    def invoke(self, context, event):
        return context.window_manager.invoke_props_dialog(self)
    
    def draw(self, context):
        layout = self.layout
        layout.prop(self, "uv_threshold")
    
    def execute(self, context):
        selected_objects = []
        skipped_linked = []
        skipped_nonmesh = []
        
        # Deselect all objects first
        bpy.ops.object.select_all(action='DESELECT')
        
        # Check all objects in the scene
        for obj in bpy.data.objects:
            if obj.type != 'MESH':
                skipped_nonmesh.append(obj.name)
                continue
            
            uv_count = len(obj.data.uv_layers)
            
            if uv_count <= self.uv_threshold:
                # Skip linked/library-override objects
                if getattr(obj, "library", None) is not None or getattr(obj, "override_library", None) is not None:
                    skipped_linked.append(obj.name)
                    continue
                
                # Select the object
                obj.select_set(True)
                selected_objects.append((obj.name, uv_count))
        
        # Console output
        print("\n" + "="*70)
        print(f"Select Meshes by UV Map Count")
        print(f"Threshold: <= {self.uv_threshold} UV map(s)")
        print("="*70)
        print(f"Selected {len(selected_objects)} mesh object(s):")
        
        for obj_name, uv_count in selected_objects:
            print(f"  • {obj_name} (UV maps: {uv_count})")
        
        if skipped_linked:
            print(f"\nSkipped {len(skipped_linked)} linked/library-override object(s):")
            for name in skipped_linked:
                print(f"  • {name}")
        
        if skipped_nonmesh:
            print(f"\nSkipped {len(skipped_nonmesh)} non-mesh object(s)")
        
        print("="*70 + "\n")
        
        # Report to user
        self.report({'INFO'}, f"Selected {len(selected_objects)} mesh(es) with <= {self.uv_threshold} UV map(s)")
        return {'FINISHED'}

def menu_func(self, context):
    self.layout.operator(OBJECT_OT_select_by_uv_count.bl_idname)

def register():
    bpy.utils.register_class(OBJECT_OT_select_by_uv_count)
    bpy.types.VIEW3D_MT_select_object.append(menu_func)

def unregister():
    bpy.utils.unregister_class(OBJECT_OT_select_by_uv_count)
    bpy.types.VIEW3D_MT_select_object.remove(menu_func)

if __name__ == "__main__":
    register()