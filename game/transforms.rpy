init -1 python:
    ADULT_HEIGHT = 640
    TEEN_HEIGHT = 560
    CHILD_HEIGHT = 500
    BABY_HEIGHT = 340

    ADULT_NAMES = {
        "mom",
        "dad",
        "madar",
        "pedar",
        "teacher",
        "ostad",
        "khwahar2",
        "angel",
        "doctor",
    }

    def _is_adult_sprite(path):
        base = path.lower().rsplit("/", 1)[-1].rsplit(".", 1)[0]
        if base == "khwahar2" or base.startswith("khwahar2_"):
            return True
        for name in ADULT_NAMES:
            if name == "khwahar2":
                continue
            if base == name or base.startswith(name + "_"):
                return True
        return False

    def _target_height_for(path):
        low = path.lower()
        if "baby" in low:
            return BABY_HEIGHT
        if _is_adult_sprite(path):
            return ADULT_HEIGHT
        if "khwahar" in low:
            return TEEN_HEIGHT
        return CHILD_HEIGHT

    def vn_sprite(path, zoom=1.0, crop=None):
        target_h = _target_height_for(path)
        low = path.lower()
        dad_boost = 1.22 if ("dad" in low or "pedar" in low) else 1.0

        if not renpy.loadable(path):
            d = Transform(path)
            if crop is not None:
                d = Transform(d, crop=crop)
            return Transform(d, zoom=zoom * dad_boost)

        try:
            surf = renpy.display.im.load_surface(path)
            w, h = surf.get_size()

            if crop is not None:
                x0, y0, cw, ch = crop
                x0 = max(0, min(x0, w))
                y0 = max(0, min(y0, h))
                cw = max(1, min(cw, w - x0))
                ch = max(1, min(ch, h - y0))
                sub = surf.subsurface((x0, y0, cw, ch))
                try:
                    rect = sub.get_bounding_rect(15)
                except TypeError:
                    rect = sub.get_bounding_rect()
                ref_h = rect.h if rect.h > 0 else ch
                base_scale = (float(target_h) / float(ref_h)) * dad_boost
                cropped = Transform(path, crop=(x0, y0, cw, ch))
                return Transform(cropped, zoom=base_scale)

            try:
                rect = surf.get_bounding_rect(15)
            except TypeError:
                rect = surf.get_bounding_rect()
            ref_h = rect.h if rect.h > 0 else h
            base_scale = (float(target_h) / float(ref_h)) * dad_boost
            return Transform(path, zoom=base_scale)
        except Exception:
            d = Transform(path)
            if crop is not None:
                d = Transform(d, crop=crop)
            return Transform(d, zoom=zoom * dad_boost)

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