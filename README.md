# Armament Scaling and Information
This repo contains 2 scripts:  
- parser.py - parses the info about armament from a desired EquipParamWeapon.csv, then creates raw WeaponName_dlc01.fmg.xml and WeaponName.fmg.xml using item_dlc01.msgbnd.dcx
- raw_files_formatting.py - formattes the raw files into 6 versions (numbers, long, short and etc)

## Constants in scripts
### parser.py
- PARAMS_DATA is responsible for a path to the EquipParamWeapon.csv, that u can get it using smithbox
- LANGUAGES - the key is responsible for a folder name of translated version, and value of it coresponds to the in game name of translation
- FILE - path to the item_dlc01.msgbnd.dcx
- OUTPUT - output folder
- WITCHYBND_FOLDER - the path to the WitchyBND folder
### raw_files_formatting.py
- BASE_DIR - directory to with all formatted files will be saved to
- RAW_DIR - path to the raw files
- WITCHYBND_FOLDER - the path to the WitchyBND folder

## Requirments 
- [WitchyBND](https://github.com/ividyon/WitchyBND)
- Python 3.12
- [beautifulsoup4](https://pypi.org/project/beautifulsoup4/)
- [Smithbox](https://github.com/vawser/Smithbox)

## Mod Page on NexusMods
https://www.nexusmods.com/eldenringnightreign/mods/947
