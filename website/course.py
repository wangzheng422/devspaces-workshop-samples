"""One sequence for the chapter tree, previous/next steps and language variants."""
from pathlib import Path

def steps(lab, readme):
    slots={
        '00': {1:'keycloak'},
        '07': {1:'orders'},
        '08': {1:'opencode',3:'openshell'},
    }.get(lab.name[4:6],{})
    result=[]
    for index,folder in enumerate(sorted((lab/'steps').iterdir()),1):
        if not folder.is_dir():continue
        result.append(folder/readme)
        if index in slots:
            result.append(lab.parent/'integrations'/slots[index]/readme)
    return result
