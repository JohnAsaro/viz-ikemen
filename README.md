# viz-ikemen


 Viz Ikemen is a tool that can be used to train autonomous agents to play the game Ikemen GO entirely with visual information. Ikemen GO is an open source fighting game built in the GO programming language. Viz Ikemen uses the games "VS" mode as an enviornment to train agents to battle CPU opponents in Ikemen GO. 

This repository contains an interface for controlling the "Kung Fu Man" character in Ikemen GO with external tools (most likely Python based machine learning algorithms) with the modifications I made to the Ikemen-GO engine. 

## Setup Instructions:

1. Clone [this fork of Ikemen GO](https://github.com/JohnAsaro/Ikemen-GO) into a folder 
2. Build the game in that folder (if the provided screenpack in future versions of Ikemen-GO causes issues, note this was built with [this](https://github.com/ikemen-engine/Ikemen_GO-Elecbyte-Screenpack/tree/f5d97fcd33f452b8cfd40f8981a1c15b5478cda2) edition of the screenpack in mind.) 
3. Clone this current repository into a second folder 
4. Paste the contents of the first folder into the second. The following files from this repository must be preserved:
   - `external/script/external_interface.lua`
   - `external/script/main.lua`

## How to create a config to train a character that is not KFM:

The version of the "Kung Fu Man" character contained in this repository is modified to work with viz-ikemen, however, you are able to create a configuration to train any character supported by Ikemen GO through the following process:

1. Create a [zss](https://github.com/ikemen-engine/Ikemen-GO/wiki/ZSS) file named external.zss with an index mapped to an action the character can take, see `./kfm_env/states/external.zss` as an example
2. Create a corresponding list on the end you plan to train a model with, for example, if you are planning to train the a model with a Python based deep learning algorithm, you should have a list like the one defined in `./commands.py`
3. Navigate to `./Ikemen_GO/external/mods/external_interface.lua` and modify the action space list such that it includes exactly the amount of actions in your `external.zss`

 [Here](https://youtu.be/ZFlr3VPXS8M) is an example of a level 1 Kung Fu Man CPU fighting a version of potsmugen's Sakura after it was trained for 60000 steps with the same DQN setup and an action space limited to Neutral, Light Kick, Light Fireball, Light Dragon Punch and the 8 cardinal directions.

## How to use:

For an example of how to actually use viz-ikemen please refer to [this](https://github.com/JohnAsaro/viz-ikemen-playground) repository, it contains example Python wrappers that make use of viz-ikemen as well as a trained model. 
