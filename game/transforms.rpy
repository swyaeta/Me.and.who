init -1 python:
    CHAR_ZOOMS = {
        "melissa_baby": 1.65,
        "marshall_baby": 1.90,
        "melissa": 2.25,
        "melissa_shy": 2.95,
        "melissa_angry": 3.20,
        "marshall": 3.40,
        "marshall_laugh": 3.40,
        "sirea": 2.25,
        "sirea_grad": 2.25,
        "sirea_happy": 3.30,
        "sirea_sad": 3.60,
        "jack": 3.05,
        "jack_shy": 3.05,
        "me": 2.25,
        "me_burkha": 2.25,
        "me_normal": 2.25,
        "me_sad": 3.05,
        "me_shocked": 2.25,
        "me_angry": 3.05,
        "me_happy": 3.20,
        "me_shy": 3.15,
        "me_cry": 2.65,
        "murad": 2.18,
        "murad_normal": 2.18,
        "murad_laugh": 2.18,
        "ahmad": 3.50,
        "ahmad_shy": 3.50,
        "madar": 3.70,
        "madar_normal": 3.70,
        "madar_burkha": 3.05,
        "madar_happy": 3.70,
        "madar_sad": 3.70,
        "madar_shocked": 3.70,
        "dost": 3.85,
        "dost_happy": 3.85,
        "dost_shocked": 3.85,
        "pedar": 4.25,
        "pedar_sad": 2.99,
        "khwahar": 2.60,
        "khwahar_bride": 2.70,
        "khwahar_sad": 2.60,
        "khwahar_cry": 2.60,
        "khwahar_cry2": 2.60,
        "khwahar2": 3.35,
        "khwahar2_sad": 3.35,
        "khwahar2_cry": 3.35,
        "ostad": 2.72,
        "ostad_angry": 3.75,
        "ostad_awkard": 3.75,
        "mom": 2.75,
        "mom_sad": 4.15,
        "mom_happy": 4.25,
        "mom_shocked": 2.95,
        "dad": 2.85,
        "dad_sad": 2.85,
        "dad_cry": 3.85,
        "dad_shocked": 4.25,
        "teacher": 2.85,
        "teacher_angry": 3.85,
        "doctor": 2.08,
        "angel": 2.50,
    }

    CHAR_YOFFSETS = {
        "melissa_baby": 0,
        "marshall_baby": 30,
        "melissa": 0,
        "melissa_shy": 65,
        "melissa_angry": 75,
        "marshall": 125,
        "marshall_laugh": 125,
        "sirea": 235,
        "sirea_grad": 195,
        "sirea_happy": 130,
        "sirea_sad": 145,
        "jack": 75,
        "jack_shy": 75,
        "me": 0,
        "me_burkha": 0,
        "me_normal": 0,
        "me_sad": 75,
        "me_shocked": 0,
        "me_angry": 65,
        "me_happy": 80,
        "me_shy": 75,
        "me_cry": 55,
        "murad": 0,
        "murad_normal": 0,
        "murad_laugh": 0,
        "ahmad": 85,
        "ahmad_shy": 85,
        "madar": 50,
        "madar_normal": 50,
        "madar_burkha": 195,
        "madar_happy": 50,
        "madar_sad": 50,
        "madar_shocked": 50,
        "dost": 95,
        "dost_happy": 95,
        "dost_shocked": 95,
        "pedar": 95,
        "pedar_sad": 36,
        "khwahar": 0,
        "khwahar_bride": 0,
        "khwahar_sad": 0,
        "khwahar_cry": 0,
        "khwahar_cry2": 0,
        "khwahar2": 85,
        "khwahar2_sad": 85,
        "khwahar2_cry": 85,
        "ostad": 20,
        "ostad_angry": 75,
        "ostad_awkard": 75,
        "mom": 0,
        "mom_sad": 165,
        "mom_happy": 200,
        "mom_shocked": 45,
        "dad": 200,
        "dad_sad": 205,
        "dad_cry": 380,
        "dad_shocked": 195,
        "teacher": 20,
        "teacher_angry": 70,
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