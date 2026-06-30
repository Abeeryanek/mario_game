from game_files.custom_actions import post_action, Action
NOSE = 0
LEFT_WRIST = 15
RIGHT_WRIST = 16

def custom_input_loop(markerList):
    ##ToDO: Implementieren Sie die Steuerung von Mario. Als Input erhält diese Funktion die markerList.
    ## Es gibt 33 verschiedene Marker, die das System tracken kann. Eine Übersicht aller Marker und
    ## ihre entsprechende IDs können Sie in der Aufgabenstellung in Moodle einsehen.
    ## Die X und Y Koordinate erhalten Sie mittels der entsprechenden ID.
    ## Die Koordinaten der Nase erhalten Sie zum Beispiel mit der ID 0:
    ## Basierend auf den Bewegungen Ihrer Körperteile bzw. der Koordinaten der Marker soll nun Mario gesteuert werden.
    ## Sie müssen also die Bewegungen bzw die Veränderung der Marker Koordinaten auf die entsprechenden
    ## Befehle an Mario mappen. Mario soll nach links und rechts laufen sowie springen können. Schießen ist optional.
    ## Mario kann über die folgenden Befehle gesteuert werden:
    ## post_action(Action.LEFT) --> Nach Links Laufen
    ## post_action(Action.LEFT_STOP) --> Nicht mehr nach Links Laufen
    ## post_action(Action.RIGHT) --> Nach Rechts Laufen
    ## post_action(Action.RIGHT_STOP) --> Nicht mehr nach Rechts Laufen
    ## post_action(Action.JUMP) --> Springen
    ## post_action(Action.JUMP_STOP) --> Nicht mehr Springen
    ## post_action(Action.JUMP) --> Springen
    ## post_action(Action.JUMP_STOP) --> Nicht mehr Springen
    ## post_action(Action.SHOOT) --> Schießen
    ## post_action(Action.SHOOT_STOP) --> Nicht mehr Schießen

    # REPLACE WITH ACTUAL IMPLEMENTATION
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