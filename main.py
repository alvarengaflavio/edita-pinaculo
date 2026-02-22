# -*- coding: utf-8 -*-
"""
Created on Tue Nov 18 20:05:33 2025

@author: Flávio
"""

import os, base64, json, sys
from PySide6 import QtCore, QtGui, QtUiTools
from PySide6.QtWidgets import QApplication, QDialog, QTableWidgetItem, QFileDialog
from PySide6.QtCore import QFile, Qt  

try:
    scripts_path = os.path.dirname(os.path.realpath(__file__))
except:
    scripts_path = r"/home/flavio/.var/app/com.valvesoftware.Steam/.local/share/Steam/steamapps/common/SlayTheSpire/saves/edite-o-pinaculo"

saves_path= r"/home/flavio/.var/app/com.valvesoftware.Steam/.local/share/Steam/steamapps/common/SlayTheSpire/saves/"
sys.path.append(scripts_path)

scripts_path + "/ui/ux.ui"
ironclad_cards = ["Anger", "Armaments", "Barricade", "Bash", "Battle Trance", "Berserk", "Blood for Blood", "Bloodletting", "Bludgeon", "Body Slam", "Brutality", "Burning Pact", "Carnage", "Clash", "Cleave", "Clothesline", "Combust", "Corruption", "Dark Embrace", "Defend", "Demon Form", "Disarm", "Double Tap", "Dropkick", "Dual Wield", "Entrench", "Evolve", "Exhume", "Feed", "Feel No Pain", "Fiend Fire", "Fire Breathing", "Flame Barrier", "Flex", "Ghostly Armor", "Havoc", "Headbutt", "Heavy Blade", "Hemokinesis", "Immolate", "Impervious", "Infernal Blade", "Inflame", "Intimidate", "Iron Wave", "Juggernaut", "Limit Break", "Metallicize", "Offering", "Perfected Strike", "Pommel Strike", "Power Through", "Pummel", "Rage", "Rampage", "Reaper", "Reckless Charge", "Rupture", "Searing Blow", "Second Wind", "Seeing Red", "Sentinel", "Sever Soul", "Shockwave", "Shrug It Off", "Spot Weakness", "Strike", "Sword Boomerang", "Thunderclap", "True Grit", "Twin Strike", "Uppercut", "Warcry", "Whirlwind", "Wild Strike"]
silent_cards = ["A Thousand Cuts", "Accuracy", "Acrobatics", "Adrenaline", "After Image", "All Out Attack", "Backflip", "Backstab", "Bane", "Blade Dance", "Blur", "Bouncing Flask", "Bullet Time", "Burst", "Calculated Gamble", "Caltrops", "Catalyst", "Choke", "Cloak And Dagger", "Concentrate", "Corpse Explosion", "Crippling Poison", "Dagger Spray", "Dagger Throw", "Dash", "Deadly Poison", "Defend", "Deflect", "Die Die Die", "Distraction", "Dodge and Roll", "Doppelganger", "Endless Agony", "Envenom", "Escape Plan", "Eviscerate", "Expertise", "Finisher", "Flechettes", "Flying Knee", "Footwork", "Glass Knife", "Grand Finale", "Heel Hook", "Infinite Blades", "Leg Sweep", "Malaise", "Masterful Stab", "Neutralize", "Nightmare", "Noxious Fumes", "Outmaneuver", "Phantasmal Killer", "Piercing Wail", "Poisoned Stab", "Predator", "Prepared", "Quick Slash", "Reflex", "Riddle With Holes", "Setup", "Skewer", "Slice", "Storm of Steel", "Strike", "Sucker Punch", "Survivor", "Tactician", "Terror", "Tools of the Trade", "Underhanded Strike", "Unload", "Well-Laid Plans", "Wraith Form"]
colorless_cards = ["Apotheosis", "Bandage Up", "Bite", "Blind", "Dark Shackles", "Deep Breath", "Dramatic Entrance", "Enlightenment", "Finesse", "Flash of Steel", "Good Instincts", "J.A.X.", "Jack Of All Trades", "Madness", "Master of Strategy", "Mind Blast", "Panacea", "Panache", "Purity", "Sadistic Nature", "Secret Technique", "Secret Weapon", "Shiv", "Swift Strike", "Thinking Ahead", "Transmutation", "Trip", "Clumsy", "Decay", "Doubt", "Injury", "Necronomicurse", "Normality", "Pain", "Parasite", "Regret", "Writhe", "Burn", "Dazed", "Wound"]

start_relics = ["Burning Blood","Ring of the Snake"]
common_relics = ["Anchor","Ancient Tea Set","Art of War","Bag of Marbles","Bag of Preparation","Blood Vial","Bronze Scales","Dream Catcher","Happy Flower","Juzu Bracelet","Lantern","Oddly Smooth Stone","Omamori","Orichalcum","Pen Nib","Prayer Wheel","Regal Pillow","Singing Bowl","Snecko Skull","Strawberry","Tiny Chest","Vajra","War Paint","Whetstone"]
uncommon_relics = ["Blue Candle","Bottled Flame","Bottled Lightning","Bottled Tornado","Centennial Puzzle","Darkstone Periapt","Frozen Egg 2","Gremlin Horn","Kunai","Letter Opener","Matryoshka","Meat on the Bone","Mercury Hourglass","Molten Egg 2","Mummified Hand","Ninja Scroll","Ornamental Fan","Pantograph","Paper Krane","Paper Phrog","Pear","Runic Dodecahedron","Self-Forming Clay","Shuriken","Smiling Mask","The Courier","Toolbox","Tough Bandages","Toxic Egg 2"]
rare_relics = ["Bird-Faced Urn","Calipers","Champion Belt","Charon's Ashes","Dead Branch","Du-Vu Doll","Frozen Eye","Gambling Chip","Ginger","Girya","Ice Cream","Magic Flower","Mango","Old Coin","Peace Pipe","Red Skull","Shovel","Sundial","Thread and Needle","Tingsha","Torii","Unceasing Top"]
boss_relics = ["Astrolabe","Black Blood","Black Star","Calling Bell","Cursed Key","Ectoplasm","Eternal Feather","Lizard Tail","Mark of Pain","Orrery","Pandora's Box","Philosopher's Stone","Question Card","Runic Cube","Runic Dome","Runic Pyramid","Snecko Eye","Sozu","The Specimen","Tiny House","Velvet Choker","White Beast Statue"]
event_relics = ["Bloody Idol","Enchiridion","Golden Idol","Necronomicon","NeowsBlessing","Nilry's Codex","Nloth's Gift","Odd Mushroom","Red Mask","Spirit Poop"]
shop_relics = ["Cauldron","Lee's Waffle","Medical Kit","Membership Card","Strange Spoon","Toy Ornithopter"]

silent_relics = ["Snecko Skull", "Ninja Scroll", "Paper Krane", "Tough Bandages", "Tingsha", "The Specimen"]
ironclad_relics = ["Paper Phrog", "Self-Forming Clay", "Champion Belt", "Charon's Ashes", "Magic Flower", "Red Skull", "Black Blood", "Mark of Pain", "Runic Cube"]

all_relics = common_relics + uncommon_relics + rare_relics + boss_relics + event_relics + shop_relics

common_color = '#9b9b9b'
uncommon_color = '#80e1e7'
rare_color = '#fdbe46'
event_color = '#c079cb'
shop_color = '#6ab77d'
boss_color = '#d32b27'

def loadUiWidget(uifilename, parent=None):
    loader = QtUiTools.QUiLoader()
    uifile = QFile(uifilename)
    uifile.open(QFile.ReadOnly)
    ui = loader.load(uifile, parent)
    uifile.close()
    return ui

class MainWindow(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.ui = loadUiWidget(scripts_path + "/ui/ux.ui")
        print(scripts_path + "/ui/ux.ui")
        self.ui.cards.setColumnWidth(0,200)
        self.ui.cards.setColumnWidth(1,75)
        self.ui.cards.setColumnWidth(2,50)
        
        self.ui.relics.setColumnWidth(0,225)
        self.ui.relics.setColumnWidth(1,50)
        self.ui.relics.setColumnWidth(2,50)
        
        self.ui.cards.cellChanged.connect(self.updateCardCount)
        self.ui.relics.cellChanged.connect(self.updateRelicCount)
        self.ui.relicFilter.currentTextChanged.connect(self.filterRelics)

        self.ui.cards.cellClicked.connect(self.deleteCard)        
        self.ui.load.clicked.connect(self.loadFile)        
        self.ui.save.clicked.connect(self.saveFile)        
        self.ui.addCard.clicked.connect(self.addCard)
        self.ui.lightning.setText("")
        self.ui.flame.setText("")
        self.ui.tornado.setText("")        
 
    def addCard(self):
        add = self.ui.cardList.currentText()
        
        count = self.ui.cards.rowCount()
        self.ui.cards.insertRow(count)
        cardItem = QTableWidgetItem(add)
        upgradeItem = QTableWidgetItem('1')
        deleteItem = QTableWidgetItem("X")

        self.ui.cards.setItem(count,0,cardItem)       
        self.ui.cards.setItem(count,1,upgradeItem)       
        self.ui.cards.setItem(count,2,deleteItem)  
    
    def deleteCard(self):
        if self.ui.cards.selectedItems()[0].column() == 2:
            r = self.ui.cards.selectedItems()[0].row()
            self.ui.cards.removeRow(r)

    def clearTable(self):
        while self.ui.cards.rowCount() != 0:
            self.ui.cards.removeRow(0)
        while self.ui.relics.rowCount() != 0:
            self.ui.relics.removeRow(0)

    def xorWithKey(self, data, key):
        # Converte a chave para bytes se for string
        if isinstance(key, str):
            key = key.encode('utf-8')
        
        # Converte data para bytes se for string
        if isinstance(data, str):
            data = data.encode('utf-8')
        
        # Faz o XOR byte a byte
        result = bytearray()
        for i, byte in enumerate(data):
            result.append(byte ^ key[i % len(key)])
        
        return result.decode('utf-8', errors='ignore')

    def loadFile(self):
        print("loadFile chamado")
        self.uri = QFileDialog.getOpenFileName(self.ui, "Select Directory", saves_path)
        print(f"Arquivo selecionado: {self.uri[0]}")
        
        if not self.uri[0]:  # Usuário cancelou
            return
                    
        self.ui.filePath.setText(self.uri[0])
        
        try:
            with open(self.uri[0], "r") as f:
                self.save = f.read().strip()  # Remove espaços em branco
            print("Arquivo lido com sucesso")

            # Corrige padding do Base64 se necessário
            padding = len(self.save) % 4
            if padding != 0:
                self.save += '=' * (4 - padding)
                print(f"Padding corrigido: adicionados {4-padding} caracteres '='")

            try:
                self.save = base64.b64decode(self.save)
                print("Base64 decodificado com sucesso")
            except Exception as e:
                print(f"Erro no Base64: {e}")
                # Tenta decodificar sem Base64 (talvez já esteja decodificado)
                try:
                    self.save = self.save.encode('utf-8')
                    print("Usando dados diretamente (sem Base64)")
                except Exception as e2:
                    print(f"Erro alternativo: {e2}")
                    return

            save_string = self.xorWithKey(self.save, 'key')
            self.json_save = json.loads(save_string)
            print(f"JSON carregado. Chaves: {list(self.json_save.keys())[:5]}...")

            # Processa as garrafas (bottled) - SOMENTE se a relíquia existir
            save_relics = self.json_save.get('relics', [])
            for k in ['bottled_lightning', 'bottled_flame', 'bottled_tornado']:
                relic_name = "Bottled " + k.split('_')[1].title()
                if relic_name in save_relics and k in self.json_save:
                    getattr(self.ui, k.split('_')[1]).setText(self.json_save[k])
                    print(f"{k}: {self.json_save[k]}")
                else:
                    # Limpa o campo se o jogador não tem a relíquia
                    getattr(self.ui, k.split('_')[1]).setText("")

            self.clearTable()
            self.ui.gold.setText(str(self.json_save.get('gold', 0)))        
            self.ui.mana.setText(str(self.json_save.get('red', 0)))        
            self.ui.health.setText(str(self.json_save.get('current_health', 0)))
            self.ui.max_health.setText(str(self.json_save.get('max_health', 0)))

            # Determina a classe do personagem
            relics = self.json_save.get('relics', [])
            if "Burning Blood" in relics or "Black Blood" in relics:
                self.character_class = 'ironclad'
                cards = ironclad_cards + colorless_cards
                self.opposite_class_relic = silent_relics
                print("Classe: Ironclad")
            elif "Ring of the Snake" in relics:
                self.character_class = 'silent'        
                cards = silent_cards + colorless_cards
                self.opposite_class_relic = ironclad_relics
                print("Classe: Silent")
            else:
                print("Classe não identificada, usando Ironclad como padrão")
                self.character_class = 'ironclad'
                cards = ironclad_cards + colorless_cards
                self.opposite_class_relic = silent_relics

            # Limpa e preenche a lista de cards
            self.ui.cardList.clear()
            for card in cards:
                self.ui.cardList.addItem(card)

            # Preenche a tabela de cards
            save_cards = self.json_save.get('cards', [])
            print(f"Carregando {len(save_cards)} cards")
            for idx, card in enumerate(save_cards):
                self.ui.cards.insertRow(idx)
                cardItem = QTableWidgetItem(card['id'])
                upgradeItem = QTableWidgetItem(str(card.get('upgrades', 0)))
                deleteItem = QTableWidgetItem("X")
                
                self.ui.cards.setItem(idx, 0, cardItem)       
                self.ui.cards.setItem(idx, 1, upgradeItem)       
                self.ui.cards.setItem(idx, 2, deleteItem)

            # Preenche a tabela de relíquias
            save_relics = self.json_save.get('relics', [])
            relic_counters = self.json_save.get('relic_counters', [])
            self.updateCardCount()
            self.updateRelicCount()
        
            print(f"Carregando {len(save_relics)} relíquias")
            
            for idx, relic in enumerate(all_relics):
                self.ui.relics.insertRow(idx)
                chkBoxItem = QTableWidgetItem("")
                counterItem = QTableWidgetItem("")
                
                if relic in save_relics:
                    chkBoxItem.setCheckState(QtCore.Qt.Checked)
                    ridx = save_relics.index(relic)
                    relic_counter = relic_counters[ridx] if ridx < len(relic_counters) else -1
                    counterItem.setText(str(relic_counter))
                    print(f"Relíquia ativa: {relic}")
                else:
                    chkBoxItem.setCheckState(QtCore.Qt.Unchecked)
                    counterItem.setText("-1")
            
                # Desabilita relíquias da classe oposta
                if self.character_class == 'ironclad' and relic in silent_relics:
                    chkBoxItem.setFlags(chkBoxItem.flags() & ~QtCore.Qt.ItemIsEnabled)
                if self.character_class == 'silent' and relic in ironclad_relics:
                    chkBoxItem.setFlags(chkBoxItem.flags() & ~QtCore.Qt.ItemIsEnabled)
                    
                relicItem = QTableWidgetItem(relic)
                # Configura cores
                if relic in common_relics:
                    relicItem.setBackground(QtGui.QColor(common_color))
                elif relic in uncommon_relics:
                    relicItem.setBackground(QtGui.QColor(uncommon_color))
                elif relic in rare_relics:
                    relicItem.setBackground(QtGui.QColor(rare_color))
                elif relic in event_relics:
                    relicItem.setBackground(QtGui.QColor(event_color))
                elif relic in shop_relics:
                    relicItem.setBackground(QtGui.QColor(shop_color))        
                elif relic in boss_relics:
                    relicItem.setBackground(QtGui.QColor(boss_color))        
                    
                self.ui.relics.setItem(idx, 0, relicItem)       
                self.ui.relics.setItem(idx, 1, chkBoxItem)  
                self.ui.relics.setItem(idx, 2, counterItem)
                
            print("Interface atualizada com sucesso!")
            
            # Atualize o status
            self.ui.statusLabel.setText(f"Loaded: {os.path.basename(self.uri[0])}")

        except Exception as e:
            print(f"Erro geral ao carregar arquivo: {e}")
            import traceback
            traceback.print_exc()
            
    def updateCardCount(self):
        count = self.ui.cards.rowCount()
        self.ui.cardCountLabel.setText(f"Total Cards: {count}")
    
    def updateRelicCount(self):
        owned = 0
        total = self.ui.relics.rowCount()
        for row in range(total):
            item = self.ui.relics.item(row, 1)
            if item and item.checkState() == QtCore.Qt.Checked:
                owned += 1
        self.ui.relicCountLabel.setText(f"Owned: {owned}/{total}")
        
    def filterRelics(self, filter_text):
        for row in range(self.ui.relics.rowCount()):
            relic_item = self.ui.relics.item(row, 0)
            if relic_item:
                relic_name = relic_item.text()
                show = False
                
                if filter_text == "All Relics":
                    show = True
                elif filter_text == "Common" and relic_name in common_relics:
                    show = True
                elif filter_text == "Uncommon" and relic_name in uncommon_relics:
                    show = True
                elif filter_text == "Rare" and relic_name in rare_relics:
                    show = True
                elif filter_text == "Boss" and relic_name in boss_relics:
                    show = True
                elif filter_text == "Starting" and relic_name in start_relics:
                    show = True
                elif filter_text == "Shop" and relic_name in shop_relics:
                    show = True
                elif filter_text == "Event" and relic_name in event_relics:
                    show = True
                
                self.ui.relics.setRowHidden(row, not show)
        
    def saveFile(self):
        count = self.ui.cards.rowCount()
        cards = []
        for x in range(0, count):
            card = self.ui.cards.item(x,0).text()
            upgrade = self.ui.cards.item(x,1).text()
            data = {u'id': card, u'upgrades': int(upgrade)}
            cards.append(data)
        
        self.json_save['cards'] = cards
        self.json_save['red'] = self.ui.mana.text()
        self.json_save['gold'] = self.ui.gold.text()
        self.json_save['current_health'] = self.ui.health.text()
        
        
        for r in range(0, self.ui.relics.rowCount()):
            chkBoxItem = self.ui.relics.item(r, 1)
            relic = self.ui.relics.item(r,0).text()
            relic_counter = int(self.ui.relics.item(r,2).text())
            if chkBoxItem.checkState() == QtCore.Qt.CheckState.Checked:
                # add to relics
                if relic not in self.json_save['relics']:
                    self.json_save['relics'].append(relic)
                    self.json_save['relic_counters'].append(relic_counter)
                
                # remove from relics in play
                ridx = all_relics.index(relic)            
                if 24 > ridx >= 0:
                    if relic in self.json_save['common_relics']:
                        self.json_save['common_relics'].remove(relic)
                elif 53 > ridx >= 24:
                    if relic in self.json_save['uncommon_relics']:
                        self.json_save['uncommon_relics'].remove(relic)            
                elif 75 > ridx >= 53:
                    if relic in self.json_save['rare_relics']:
                        self.json_save['rare_relics'].remove(relic)
                elif 97 > ridx >= 75:
                    print('boss', relic, ridx)
                elif 107 > ridx >= 97:
                    if relic in self.json_save['boss_relics']:
                        self.json_save['boss_relics'].remove(relic)              
                elif 113 > ridx >= 107:
                    if relic in self.json_save['shop_relics']:
                        self.json_save['shop_relics'].remove(relic)    
            elif chkBoxItem.checkState() == QtCore.Qt.CheckState.Unchecked:
                # remove from relics
                if relic in self.json_save['relics']:
                    rcidx = self.json_save['relics'].index(relic)
                    self.json_save['relics'].remove(relic)
                    del self.json_save['relic_counters'][rcidx]
                
                # add to relics in play? 
                ridx = all_relics.index(relic)            
                if 24 > ridx >= 0:
                    if relic not in self.json_save['common_relics']:
                        self.json_save['common_relics'].append(relic)
                elif 53 > ridx >= 24:
                    if relic not in self.json_save['uncommon_relics']:
                        self.json_save['uncommon_relics'].append(relic)            
                elif 75 > ridx >= 53:
                    if relic not in self.json_save['rare_relics']:
                        self.json_save['rare_relics'].append(relic)
                elif 97 > ridx >= 75:
                    pass
                elif 107 > ridx >= 97:
                    if relic not in self.json_save['boss_relics']:
                        self.json_save['boss_relics'].append(relic)              
                elif 113 > ridx >= 107:
                    if relic not in self.json_save['shop_relics']:
                        self.json_save['shop_relics'].append(relic)    
                if relic in self.opposite_class_relic:
                    try:
                        self.json_save['common_relics'].remove(relic)
                    except:
                        pass
                    try:
                        self.json_save['uncommon_relics'].remove(relic)
                    except: 
                        pass
                    try:
                        self.json_save['rare_relics'].remove(relic)
                    except:
                        pass
                    try:
                        self.json_save['boss_relics'].remove(relic)
                    except:
                        pass
            if relic == "Bottled Flame":
                print(self.ui.flame.text())
                self.json_save['bottled_flame'] = self.ui.flame.text()
            if relic == "Bottled Lightning":
                self.json_save['bottled_lightning'] = self.ui.lightning.text()
            if relic == "Bottled Tornado":
                self.json_save['bottled_tornado'] = self.ui.tornado.text()                    

            save_string = json.dumps(self.json_save)
            save_string = self.xorWithKey(save_string, 'key')
            encrypted = base64.b64encode(save_string.encode()).decode()
            with open(self.uri[0], 'w') as f:
                f.write(encrypted)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    window = MainWindow()
    window.ui.show()
    
    sys.exit(app.exec())
