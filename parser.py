import csv
from bs4 import BeautifulSoup
from pathlib import Path
from subprocess import run as run_command

SUPERSCRIPT = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")
PARAMS_DATA = "C:/Users/yaros/Desktop/Armament Scaling for Daybreak/raw_files/EquipParamWeapon.csv"
LANGUAGES = {"english": "engus", "japanese": "jpnjp", "korean": "korkr", "pt_br": "porbr"}
FILE = "C:/Users/yaros/Desktop/Armament Scaling for Daybreak/raw_files"
OUTPUT = "C:/Users/yaros/Desktop/Armament Scaling for Daybreak/raw_files"
FILES_TO_EDIT = ["WeaponName_dlc01.fmg", "WeaponName.fmg"]
WITCHYBND_FOLDER = Path("C:/Users/yaros/Desktop/erNR/WitchyBND-v3.0.0.0-win-x64")
WITCHYBND_EXE = WITCHYBND_FOLDER / "WitchyBND.exe"


def ntlc(number: str) -> str:
    c_number = int(number)
    if c_number <= 14:
        res = "E"
    elif c_number <= 29:
        res = "D"
    elif c_number <= 44:
        res = "C"
    elif c_number <= 59:
        res = "B"
    elif c_number <= 72:
        res = "A"
    else:
        res = "S"
    return res + f"{number}".translate(SUPERSCRIPT)


def parse(csv_data, file, output):
    run_command(f'"{WITCHYBND_EXE}" -p "{Path(file) / "item_dlc01.msgbnd.dcx"}"', shell=True, check=True)
    working_dir = Path(file) / "item_dlc01-msgbnd-dcx"
    for item_file in FILES_TO_EDIT:
        run_command(f'"{WITCHYBND_EXE}" -p "{working_dir / item_file}"', shell=True, check=True)
        with open(working_dir / f"{item_file}.xml", "r", encoding="utf-8") as f:
            xml_data = f.read()
        parsed_xml_data = BeautifulSoup(xml_data, 'xml')
        csv_by_id = {row["ID"]: row for row in csv_data}
        for tag in parsed_xml_data.find_all("text"):
            tag_id = tag["id"]
            try:
                current_armament = csv_by_id[tag_id]
            except KeyError:
                continue
            if tag.string is not None:
                if 30000000 <= int(tag_id) <= 32750000 or 6250000 <= int(tag_id) <= 6260000 or int(tag_id) == 30510000 or int(tag_id) == 21550000:
                    tag.string = tag.string + f"\n[M] {ntlc(current_armament["magGuardCutRate"])}|[F] {ntlc(current_armament["fireGuardCutRate"])}|[L] {ntlc(current_armament["thunGuardCutRate"])}|[H] {ntlc(current_armament["darkGuardCutRate"])}"
                else:
                    tag.string = tag.string + f"\n[STR] {ntlc(current_armament["correctStrength"])}|[DEX] {ntlc(current_armament["correctAgility"])}|[INT] {ntlc(current_armament["correctMagic"])}|[FTH] {ntlc(current_armament["correctFaith"])}|[ARC] {ntlc(current_armament["correctLuck"])}"
        with open(output / f"{item_file}.xml", "w", encoding="utf-8") as f:
            f.write(str(parsed_xml_data))
        run_command(f'"{WITCHYBND_EXE}" -p "{working_dir / f"{item_file}.xml"}"', shell=True, check=True)


if __name__ == "__main__":
    with open(PARAMS_DATA, 'r', encoding="utf-8") as csvfile:
        csv_data = list(csv.DictReader(csvfile))

    for language in LANGUAGES:
        parse(csv_data=csv_data, file=Path(FILE) / f"{language}", output=Path(OUTPUT) / f"{language}")
