init -1 python:
    CHAR_ZOOMS = {
        "melissa_baby": 1.65,
        "marshall_baby": 1.65,
        "melissa": 2.25,
        "marshall": 2.36,
        "sirea": 2.25,
        "jack": 2.25,
        "me": 2.25,
        "me_angry": 2.95,
        "murad": 2.18,
        "ahmad": 2.25,
        "dost": 3.25,
        "khwahar": 2.40,
        "khwahar2": 2.40,
        "khwahar_bride": 2.48,
        "mom": 2.40,
        "dad": 2.85,
        "dad_cry": 2.85,
        "dad_shocked": 2.85,
        "madar": 3.60,
        "madar_normal": 3.60,
        "madar_happy": 3.60,
        "madar_sad": 3.60,
        "madar_shocked": 3.60,
        "madar_burkha": 3.60,
        "pedar": 2.85,
        "pedar_sad": 2.85,
        "teacher": 2.85,
        "ostad": 2.72,
        "doctor": 2.08,
        "angel": 2.50,
    }

    CHAR_YOFFSETS = {
        "melissa_baby": 0,
        "marshall_baby": 0,
        "melissa": 0,
        "marshall": 0,
        "sirea": 0,
        "jack": 0,
        "me": 0,
        "me_angry": 0,
        "murad": 0,
        "ahmad": 0,
        "dost": 0,
        "khwahar": 0,
        "khwahar2": 0,
        "khwahar_bride": 0,
        "mom": 0,
        "dad": 40,
        "dad_cry": 40,
        "dad_shocked": 40,
        "madar": 24,
        "madar_normal": 24,
        "madar_happy": 24,
        "madar_sad": 24,
        "madar_shocked": 24,
        "madar_burkha": 24,
        "pedar": 36,
        "pedar_sad": 36,
        "teacher": 20,
        "ostad": 20,
        "doctor": 0,
        "angel": 0,
    }

    def _lookup_char_value(mapping, path, default):
        base = path.lower().rsplit("/", 1)[-1].rsplit(".", 1)[0]
        if base in mapping:
            return mapping[base]
        prefix = base.split("_", 1)[0]
        if prefix in mapping:
            return mapping[prefix]
        return default

    def vn_sprite(path, zoom=1.0, crop=None):
        final_zoom = _lookup_char_value(CHAR_ZOOMS, path, zoom)
        y_off = _lookup_char_value(CHAR_YOFFSETS, path, 0)
        d = path
        if crop is not None:
            d = Transform(d, crop=crop)
        return Transform(d, zoom=final_zoom, yoffset=y_off)

    def vn_bg(path):
        return Transform(path, xysize=(1920, 1080), fit="cover")

transform stage_left:
    xpos 0.20 xanchor 0.5 yanchor 1.0 ypos 1.0

transform stage_center_left:
    xpos 0.34 xanchor 0.5 yanchor 1.0 ypos 1.0

transform stage_center:
    xpos 0.50 xanchor 0.5 yanchor 1.0 ypos 1.0

transform stage_center_right:
    xpos 0.66 xanchor 0.5 yanchor 1.0 ypos 1.0

transform stage_right:
    xpos 0.80 xanchor 0.5 yanchor 1.0 ypos 1.0

transform grad_pos_1:
    xpos 0.14 xanchor 0.5 yanchor 1.0 ypos 1.0

transform grad_pos_2:
    xpos 0.38 xanchor 0.5 yanchor 1.0 ypos 1.0

transform grad_pos_3:
    xpos 0.62 xanchor 0.5 yanchor 1.0 ypos 1.0

transform grad_pos_4:
    xpos 0.86 xanchor 0.5 yanchor 1.0 ypos 1.0

transform enter_from_left(end_x=0.20):
    xpos -0.20 xanchor 0.5 yanchor 1.0 ypos 1.0 alpha 0.0
    parallel:
        easeout_cubic 0.5 xpos end_x
    parallel:
        easeout 0.3 alpha 1.0

transform enter_from_right(end_x=0.80):
    xpos 1.20 xanchor 0.5 yanchor 1.0 ypos 1.0 alpha 0.0
    parallel:
        easeout_cubic 0.5 xpos end_x
    parallel:
        easeout 0.3 alpha 1.0

transform exit_to_left(start_x=0.20):
    xpos start_x xanchor 0.5 yanchor 1.0 ypos 1.0
    parallel:
        easein_cubic 0.45 xpos -0.20
    parallel:
        easein 0.35 alpha 0.0

transform exit_to_right(start_x=0.80):
    xpos start_x xanchor 0.5 yanchor 1.0 ypos 1.0
    parallel:
        easein_cubic 0.45 xpos 1.20
    parallel:
        easein 0.35 alpha 0.0

transform gentle_hop:
    easeout 0.10 yoffset -14
    easein 0.12 yoffset 0

transform angel_float:
    xalign 0.50 yanchor 1.0 ypos 0.92
    block:
        ease 2.0 yoffset -14
        ease 2.0 yoffset 4
        repeat