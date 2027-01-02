transform stage_left:
    xpos 0.20
    xanchor 0.5
    yanchor 1.0
    ypos 0.85

transform stage_center_left:
    xpos 0.34
    xanchor 0.5
    yanchor 1.0
    ypos 0.85

transform stage_center:
    xpos 0.50
    xanchor 0.5
    yanchor 1.0
    ypos 0.85

transform stage_center_right:
    xpos 0.66
    xanchor 0.5
    yanchor 1.0
    ypos 0.85

transform stage_right:
    xpos 0.80
    xanchor 0.5
    yanchor 1.0
    ypos 0.85

transform grad_pos_1:
    xpos 0.14
    xanchor 0.5
    yanchor 1.0
    ypos 0.85

transform grad_pos_2:
    xpos 0.38
    xanchor 0.5
    yanchor 1.0
    ypos 0.85

transform grad_pos_3:
    xpos 0.62
    xanchor 0.5
    yanchor 1.0
    ypos 0.85

transform grad_pos_4:
    xpos 0.86
    xanchor 0.5
    yanchor 1.0
    ypos 0.85

transform enter_from_left(target_x=0.20):
    xpos -0.20
    xanchor 0.5
    yanchor 1.0
    ypos 0.85
    alpha 0.0
    parallel:
        easeout_cubic 0.55 xpos target_x
    parallel:
        easeout 0.35 alpha 1.0

transform enter_from_right(target_x=0.80):
    xpos 1.20
    xanchor 0.5
    yanchor 1.0
    ypos 0.85
    alpha 0.0
    parallel:
        easeout_cubic 0.55 xpos target_x
    parallel:
        easeout 0.35 alpha 1.0

transform exit_to_left(start_x=0.20):
    xpos start_x
    xanchor 0.5
    yanchor 1.0
    ypos 0.85
    parallel:
        easein_cubic 0.45 xpos -0.20
    parallel:
        easein 0.35 alpha 0.0

transform exit_to_right(start_x=0.80):
    xpos start_x
    xanchor 0.5
    yanchor 1.0
    ypos 0.85
    parallel:
        easein_cubic 0.45 xpos 1.20
    parallel:
        easein 0.35 alpha 0.0

transform gentle_hop:
    easeout 0.10 yoffset -18
    easein 0.12 yoffset 0

transform angel_float:
    xalign 0.50
    yanchor 1.0
    ypos 0.82
    block:
        ease 2.0 yoffset -16
        ease 2.0 yoffset 6
        repeat

transform soft_show:
    alpha 0.0
    easeout 0.22 alpha 1.0

init python:
    def vn_sprite(path, zoom_val, crop=None):
        if crop is not None:
            return Transform(path, crop=crop, zoom=zoom_val)
        return Transform(path, zoom=zoom_val)

    def vn_bg(path):
        return Transform(path, xysize=(1920, 1080), fit="cover")
