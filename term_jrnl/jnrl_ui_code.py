from pathlib import Path
import json

main_tags = {}

tag_path = Path().cwd().joinpath("tags.json")

# get the input for tags
def get_tags():
    tags= []
    uput = input('the tags u want to add seperated by comma: ').rsplit(",")
    for i in uput:
        tags.append(i.strip().lower())
    return tags

# initial code that pulls the json file
if tag_path in Path().cwd().iterdir():
    tags_in_file = []
    with open('tags.json','r') as f:
        tags_in_file = json.load(f)
    print(f'printing file {tags_in_file}')
else:
    print("initiating tagging system"); 
    itags = json.dumps(get_tags(), indent=4)
    with open("tags.json", "w") as tfile:
        tfile.write(itags)
    print(f'wrote {itags} to {tag_path}')

# iter file and tag them
def taging():
    for item in Path().cwd().iterdir():
        if item.suffix == ".md":
            print('.')
# calling the functions
taging()
