import os
import json
import re
from pathlib import Path

'''
Files were moved. Any reference to 'techs' or 'Technology' is now actually a Scripted Effect.
'''

dirPath = Path(__file__).parents[2]
jsonPath = dirPath / '_python' / 'bog_tech'
techPath = dirPath / 'land overhaul bog' / 'common' / 'scripted_effects'

techNames = [
    'infantry',
    'motorized',
    'mechanized',
    'cavalry',
    'militia',
    'irregulars',
    'penal',
    'mountaineer',
    'paratrooper',
    'marine',
    'marine_commando',
    'ranger',
    'mountaineers_mechanized',
    'amphibious_mechanized',
    'rangers_mechanized',
    'bicycle',
    'camelry',
    'light_tank',
    'medium_tank',
    'heavy_tank',
    'modern_tank',
    'armored_car',
    'artillery',
    'motorized_artillery',
    'rocket_artillery',
    'motorized_rocket_artillery',
    'truck_rocket_artillery',
    'light_spg',
    'medium_spg',
    'heavy_spg',
    'modern_spg',
    'anti_tank',
    'motorized_anti_tank',
    'light_tank_destroyer',
    'medium_tank_destroyer',
    'heavy_tank_destroyer',
    'modern_tank_destroyer',
    'anti_air',
    'motorized_anti_air',
    'light_spaa',
    'medium_spaa',
    'heavy_spaa',
    'modern_spaa',
    'amphibious_light_tank',
    'amphibious_medium_tank',
    'amphibious_heavy_tank'
]

techId = {
    'infantry': '01',
    'motorized': '02',
    'mechanized': '03',
    'cavalry': '04',
    'militia': '05',
    'irregulars': '06',
    'penal': '07',
    'mountaineer': '10',
    'paratrooper': '11',
    'marine': '12',
    'marine_commando': '13',
    'ranger': '14',
    'mountaineers_mechanized': '20',
    'amphibious_mechanized': '22',
    'rangers_mechanized': '24',
    'bicycle': '25',
    'camelry': '26',
    'light_tank': '40',
    'medium_tank': '42',
    'heavy_tank': '44',
    'modern_tank': '46',
    'armored_car': '47',
    'artillery': '50',
    'motorized_artillery': '51',
    'rocket_artillery': '52',
    'motorized_rocket_artillery': '53',
    'truck_rocket_artillery': '54',
    'light_spg': '60',
    'medium_spg': '62',
    'heavy_spg': '64',
    'modern_spg': '66',
    'anti_tank': '70',
    'motorized_anti_tank': '71',
    'light_tank_destroyer': '74',
    'medium_tank_destroyer': '75',
    'heavy_tank_destroyer': '76',
    'modern_tank_destroyer': '77',
    'anti_air': '80',
    'motorized_anti_air': '81',
    'light_spaa': '84',
    'medium_spaa': '85',
    'heavy_spaa': '86',
    'modern_spaa': '87',
    'amphibious_light_tank': '90',
    'amphibious_medium_tank': '92',
    'amphibious_heavy_tank': '94'
}

techUnitName = {
    'infantry': 'infantry',
    'motorized': 'motorized',
    'mechanized': 'mechanized',
    'cavalry': 'cavalry',
    'militia': 'militia',
    'irregulars': 'irregular_infantry',
    'penal': 'penal_battalion',
    'mountaineer': 'mountaineers',
    'paratrooper': 'paratrooper',
    'marine': 'marine',
    'marine_commando': 'marine_commando',
    'ranger': 'ranger_battalion',
    'mountaineers_mechanized': 'mountaineers_mechanized',
    'amphibious_mechanized': 'amphibious_mechanized',
    'rangers_mechanized': 'rangers_mechanized',
    'bicycle': 'bicycle_battalion',
    'camelry': 'camelry',
    'light_tank': 'light_armor',
    'medium_tank': 'medium_armor',
    'heavy_tank': 'heavy_armor',
    'modern_tank': 'modern_armor',
    'armored_car': 'armored_car',
    'artillery': 'artillery_brigade',
    'motorized_artillery': 'mot_artillery_brigade',
    'rocket_artillery': 'rocket_artillery_brigade',
    'motorized_rocket_artillery': 'mot_rocket_artillery_brigade',
    'truck_rocket_artillery': 'motorized_rocket_brigade',
    'light_spg': 'light_sp_artillery_brigade',
    'medium_spg': 'medium_sp_artillery_brigade',
    'heavy_spg': 'heavy_sp_artillery_brigade',
    'modern_spg': 'modern_sp_artillery_brigade',
    'anti_tank': 'anti_tank_brigade',
    'motorized_anti_tank': 'mot_anti_tank_brigade',
    'light_tank_destroyer': 'light_tank_destroyer_brigade',
    'medium_tank_destroyer': 'medium_tank_destroyer_brigade',
    'heavy_tank_destroyer': 'heavy_tank_destroyer_brigade',
    'modern_tank_destroyer': 'modern_tank_destroyer_brigade',
    'anti_air': 'anti_air_brigade',
    'motorized_anti_air': 'mot_anti_air_brigade',
    'light_spaa': 'light_sp_anti_air_brigade',
    'medium_spaa': 'medium_sp_anti_air_brigade',
    'heavy_spaa': 'heavy_sp_anti_air_brigade',
    'modern_spaa': 'modern_sp_anti_air_brigade',
    'amphibious_light_tank': 'amphibious_light_armor',
    'amphibious_medium_tank': 'amphibious_medium_armor',
    'amphibious_heavy_tank': 'amphibious_heavy_armor'
}

fileRepo = []


class FileText():
    def __init__(self, text, fileName='', path=dirPath, currentLine=0, name=''):
        self.text = text
        self.currentLine = currentLine
        self.name = name
        self.fileName = fileName

    def convert_text_to_str(self):
        textStr = ''
        for line in self.text:
            textStr += line

        return textStr

    def find_lines(self, token):
        self.currentLine = 0
        lineIds = []
        while self.currentLine != len(self.text):
            if self.text[self.currentLine].find(token) != -1:
                lineIds.append(self.currentLine)
            self.currentLine += 1
        return lineIds

    def remove_line(self):
        self.text.pop(self.currentLine)
        
    def add_line(self, line: str):
        self.text.insert(self.currentLine, line)

    def get_partition(self, edges=True):
        parentheses = 0
        partition = []
        while True:
            line = self.remove_comment()
                    
            parentheses += line.count('{')
            parentheses -= line.count('}')

            partition.append(line)
            self.currentLine += 1
            if parentheses == 0: break

        if not edges:
            partition.pop(0)
            partition.pop()
        return FileText(partition)

    def remove_comment(self):
        line = self.text[self.currentLine]
        if line.find('#') != -1:
            line = line.split('#')[0] + '\n'
        return line
           


def load_file(fileName: str, path=None):
    lines = []
    if path:
        filePath = path / fileName
    else:
        filePath = fileName
    with open(filePath, 'r') as f:
        for line in f:
            lines.append(line)
    fileText = FileText(lines, fileName)
    return fileText

def change_file(fileName: str, path, fileText: FileText):
    targetPath = path / fileName
    if targetPath.exists():
        os.remove(targetPath)
    fileTextStr = fileText.convert_text_to_str()
    with open(targetPath, 'w') as f:
        f.write(fileTextStr)

def get_platoon_tech(platoonFile, platoonId):
    name = platoonFile.name
    techToken = f'tom_inf_bat_{name}_{platoonId}_count'
    line = platoonFile.find_lines(techToken)[0] + 1
    platoonFile.currentLine = line
    technology = platoonFile.get_partition(False)
    length = len(technology.text)
    print(f'From {name} extracted {platoonId}')
    print(f'Lines: {line+2}-{line+length+1}')
    return technology

def get_technology_lines(platoonFile, platoonId):
    name = platoonFile.name
    techToken = f'tom_inf_bat_{name}_{platoonId}_count'
    return platoonFile.find_lines(techToken)

def list_files_with_platoon(platoonId):
    files = []
    for file in fileRepo:
        if file.find_lines(f'{platoonId}_count') != []:
            files.append(file)
    return files

def convert_generic_tech(lines, newUnit, unit):
    newLines = []
    for line in lines:
        if line.find(unit + ' = {') != -1:
            newLine = line.replace(unit, newUnit)
        else:
            newLine = line
        newLines.append(newLine)
    return newLines

def convert_to_reset(unit, code):
    textObject = FileText(code)
    newCode = code.copy()
    newCodeReset = []
    lines = textObject.find_lines(unit + ' = {')

    for line in lines:
        textObject.currentLine = line
        textPartition = textObject.get_partition()

        i = 0
        for partLine in textPartition.text:
            modifier = re.search(' = [0-9]', partLine)
            modifierNeg = re.search(' = -[0-9]', partLine)
            if modifier:
                newLine = partLine.replace(' = ', ' = -')
            elif modifierNeg:
                newLine = partLine.replace(' = -', ' = ')
            else:
                newLine = partLine
            newCode[line+i] = newLine
            i += 1
    
    for wholeLine in newCode:
        wholeLine = wholeLine.replace('platoon_difference < tom_inf_bat_', 'platoon_difference > tom_inf_bat_')
        wholeLine = wholeLine.replace('platoon_difference > 0', 'platoon_difference > 1')
        wholeLine = wholeLine.replace('platoon_difference = 1', 'platoon_difference = -1')

        newCodeReset.append(wholeLine)

    return newCodeReset

def create_tech_names():
    techFileNames = dict()
    for name in techNames:
        fileId = techId[name]
        filename = f'tom_inf_battalion_{fileId}_{name}_stat_effects.txt'
        techFileNames.update({name: filename})

    return techFileNames

def get_platoon_id_json():
    with open('platoonid.json') as f:
        data = json.load(f)
        return data['id']

def load_generic_platoon_tech():
    lines = []
    with open('platoontech.json') as f:
        for line in f:
            lines.append(line)
    return lines
    
def get_all_techs():
    global fileRepo
    names = create_tech_names().values()
    files = []
    i = 0
    
    for name in names:
        files.append(load_file(name, techPath))
        files[-1].name = techNames[i]
        i += 1

    fileRepo = files
