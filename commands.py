# Note, this is written in Python because I personally used viz-ikemen with Python based deep learning algorithms but theres no real reason why you couldnt use viz-ikemen with a different langauge if you wanted to. Just use a similiar list or array or vector that maps actions to the index of the action mapping in external.zss 

ACTIONS = ["None", "Triple Kung Fu Palm", "Smash Kung Fu Upper", "Kung Fu Blocking (Air/High)", "Kung Fu Blocking (Low)",
            "Light KF Upper", "Strong KF Upper", "Fast KF Upper", "Light KF Palm", "Strong KF Palm", "Fast KF Palm", 
            "Light KF Blow", "Strong KF Blow", "Fast KF Blow", "Light KF Zankou", "Strong KF Zankou", "Fast KF Zankou", 
            "Light KF Knee", "Strong KF Knee", "Fast KF Knee", "Forward Run", "Backdash", "Neutral Recovery", "Forward Recovery", 
            "Backward Recovery", "Upward Recovery", "Downward Recovery", "Light Punch", "Strong Punch", "Light Kick", "Strong Kick",
            "Crouching Light Punch", "Crouching Strong Punch", "Crouching Light Kick", "Crouching Strong Kick",
            "Forward Throw", "Back Throw", "Walk Forward", "Walk Back", "Jump", "Crouch", "Jump Forward", "Jump Back",
            "Down Forward", "Down Back", "Taunt"]  # KFMs commands, index corresponds directly to the action mapping in external.zss


