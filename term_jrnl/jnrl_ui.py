from pathlib import Path

main_tags = {}
tag_path=Path().cwd().joinpath("tags.json")
if tag_path in Path().cwd().iterdir():
    print('tags loaded')
else: print("initiating tagging system"); print(Path().cwd().joinpath("tags.json"))


def taging():
    for item in Path().cwd().iterdir():

        print(item)
taging()
