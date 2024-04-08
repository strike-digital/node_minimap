from bpy.types import AddonPreferences, Context, UILayout


class MinimapAddonPreferences(AddonPreferences):
    bl_idname = __package__.split(".")[0]
    layout: UILayout


def get_prefs(context: Context) -> MinimapAddonPreferences:
    return context.preferences.addons[__package__.split(".")[0]].preferences
