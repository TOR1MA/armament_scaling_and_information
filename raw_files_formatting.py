import re
import parser
import shutil
from pathlib import Path
from subprocess import run as run_command

BASE_DIR = Path("C:/Users/yaros/Desktop/Armament Scaling for Daybreak")
RAW_DIR = BASE_DIR / "raw_files"
WITCHYBND_FOLDER = Path("C:/Users/yaros/Desktop/erNR/WitchyBND-v3.0.0.0-win-x64")
WITCHYBND_EXE = WITCHYBND_FOLDER / "WitchyBND.exe"

FILES_TO_EDIT = ["WeaponName.fmg", "WeaponName_dlc01.fmg"]

NORMAL_NUMBERS = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹", "0123456789")
FIXED_DAMAGE = {"english": "Fixed Damage",
                "japanese": "Fixed Damage",
                "korean": "고정 피해량",
                "pt_br": "Dano Fixo"}
STATS_REPLACEMENT = {
    "english": (["[STR]", "STR"], ["[DEX]", "DEX"], ["[INT]", "INT"],
                ["[FTH]", "FTH"], ["[ARC]", "ARC"], ["[M]", "M"],
                ["[F]", "F"], ["[L]", "L"], ["[H]", "H"]),
    "japanese": (["[STR]", "STR"], ["[DEX]", "DEX"], ["[INT]", "INT"],
                 ["[FTH]", "FTH"], ["[ARC]", "ARC"], ["[M]", "M"],
                 ["[F]", "F"], ["[L]", "L"], ["[H]", "H"]),
    "korean": (["[STR]", "근력"], ["[DEX]", "기량"], ["[INT]", "지력"],
               ["[FTH]", "신앙"], ["[ARC]", "신비"], ["[M]", "마력"],
               ["[F]", "화염"], ["[L]", "벼락"], ["[H]", "신성"]),
    "pt_br": (["[STR]", "FOR"], ["[DEX]", "DES"], ["[INT]", "INT"],
              ["[FTH]", "FÉ"], ["[ARC]", "ARC"], ["[M]", "M"],
              ["[F]", "F"], ["[L]", "R"], ["[H]", "S"]),
}


def letters_numbers_long(file: str, language: str) -> str:
    file = file.replace("[STR] E⁰|[DEX] E⁰|[INT] E⁰|[FTH] E⁰|[ARC] E⁰", FIXED_DAMAGE[language])
    for stat in ("[STR] E⁰|", "[DEX] E⁰|", "[INT] E⁰|", "[FTH] E⁰|", "[ARC] E⁰", "[M] E⁰|", "[F] E⁰|", "[L] E⁰|", "[H] E⁰"):
        file = file.replace(stat, "")
    for stat in (STATS_REPLACEMENT[language]):
        file = file.replace(stat[0], stat[1])
    file = file.replace("|</text>", "</text>")
    return file


def letters_long(file: str, language: str) -> str:
    file = file.replace(
        "[STR] E⁰|[DEX] E⁰|[INT] E⁰|[FTH] E⁰|[ARC] E⁰",
        FIXED_DAMAGE[language]
    )
    for stat in ("[STR] E⁰|", "[DEX] E⁰|", "[INT] E⁰|",
                 "[FTH] E⁰|", "[ARC] E⁰", "[M] E⁰|",
                 "[F] E⁰|", "[L] E⁰|", "[H] E⁰"):
        file = file.replace(stat, "")

    for stat in STATS_REPLACEMENT[language]:
        file = file.replace(stat[0], stat[1])

    file = re.sub(r"[⁰¹²³⁴⁵⁶⁷⁸⁹]+", "", file)
    file = file.replace("|</text>", "</text>")
    return file


def numbers_long(file: str, language: str) -> str:
    file = file.replace(
        "[STR] E⁰|[DEX] E⁰|[INT] E⁰|[FTH] E⁰|[ARC] E⁰",
        FIXED_DAMAGE[language]
    )
    for stat in ("[STR] E⁰|", "[DEX] E⁰|", "[INT] E⁰|",
                 "[FTH] E⁰|", "[ARC] E⁰", "[M] E⁰|",
                 "[F] E⁰|", "[L] E⁰|", "[H] E⁰"):
        file = file.replace(stat, "")

    for stat in STATS_REPLACEMENT[language]:
        file = file.replace(stat[0], stat[1])

    file = re.sub(r"(STR|DEX|INT|FTH|ARC) [A-S]", r"\1 ", file)
    file = file.translate(NORMAL_NUMBERS)
    file = file.replace("|</text>", "</text>")
    return file


def letters_numbers_short(file: str, language: str) -> str:
    file = file.replace(
        "[STR] E⁰|[DEX] E⁰|[INT] E⁰|[FTH] E⁰|[ARC] E⁰",
        FIXED_DAMAGE[language]
    )
    for stat in STATS_REPLACEMENT[language]:
        file = file.replace(f"{stat[0]} ", "")

    file = file.replace("E⁰", "-")
    return file


def letters_short(file: str, language: str) -> str:
    file = file.replace(
        "[STR] E⁰|[DEX] E⁰|[INT] E⁰|[FTH] E⁰|[ARC] E⁰",
        FIXED_DAMAGE[language]
    )
    for stat in STATS_REPLACEMENT[language]:
        file = file.replace(f"{stat[0]} ", "")

    file = file.replace("E⁰", "-")
    file = re.sub(r"[⁰¹²³⁴⁵⁶⁷⁸⁹]+", "", file)
    return file


def numbers_short(file: str, language: str) -> str:
    file = file.replace(
        "[STR] E⁰|[DEX] E⁰|[INT] E⁰|[FTH] E⁰|[ARC] E⁰",
        FIXED_DAMAGE[language]
    )
    file = file.replace("E⁰", "-")
    for stat in STATS_REPLACEMENT[language]:
        file = re.sub(
            rf"{re.escape(stat[0])} [A-S]?",
            "",
            file
        )
    file = file.translate(NORMAL_NUMBERS)
    return file


FORMATS = [letters_numbers_long, letters_long, numbers_long, letters_numbers_short, letters_short,
           numbers_short]


def witchy(path: Path) -> None:
    run_command(f'"{WITCHYBND_EXE}" -p "{path}"', shell=True, check=True)


def transofrm(file: Path, formatt, output: Path, language: str) -> None:
    with open(file, "r", encoding="utf-8") as f:
        data = f.read()

    output.parent.mkdir(parents=True, exist_ok=True)

    with open(output, "w", encoding="utf-8") as f:
        f.write(formatt(data, language))
    witchy(output)


for language in parser.LANGUAGES:
    language_raw = RAW_DIR / language
    unpacked_dir = language_raw / "item_dlc01-msgbnd-dcx"
    language_folder = parser.LANGUAGES[language]

    for formatt in FORMATS:
        result_dir = BASE_DIR / language / formatt.__name__

        for item_file in FILES_TO_EDIT:
            transofrm(
                file=language_raw / f"{item_file}.xml",
                formatt=formatt,
                output=unpacked_dir / f"{item_file}.xml",
                language=language
            )

        witchy(unpacked_dir)

        msgbnd_dst = result_dir / "msg" / language_folder / "item_dlc01.msgbnd.dcx"
        msgbnd_dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(language_raw / "item_dlc01.msgbnd.dcx", msgbnd_dst)

        shutil.copytree(language_raw / "menu", result_dir / "menu", dirs_exist_ok=True)
        shutil.copytree(language_raw / "font", result_dir / "font", dirs_exist_ok=True)

        print(f"[ok] {language} / {formatt.__name__}")
