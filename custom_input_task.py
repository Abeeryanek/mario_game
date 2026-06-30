from game_files.custom_actions import post_action, Action
NOSE = 0
LEFT_WRIST = 15
RIGHT_WRIST = 16

def custom_input_loop(markerList):
    if markerList is None:
            return 
    lm = markerList.landmark

    
    nose = lm[0]
    left_wrist = lm[15]
    right_wrist = lm[16]

    mirrored_x = 1 - nose.x
    if mirrored_x < 0.44:
        post_action(Action.LEFT)
        post_action(Action.RIGHT_STOP)
    elif mirrored_x > 0.55:
        post_action(Action.RIGHT)
        post_action(Action.LEFT_STOP)
    else:
        post_action(Action.LEFT_STOP)
        post_action(Action.RIGHT_STOP)

    # JUMP: if either wrist higher than nose
    if left_wrist.y < nose.y or right_wrist.y < nose.y:
        post_action(Action.JUMP)
    else:
        post_action(Action.JUMP_STOP)