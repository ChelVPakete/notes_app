from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (QApplication, 
QWidget, QHBoxLayout, QVBoxLayout, QLineEdit,
QTextEdit, QPushButton, QLabel, QListWidget, QInputDialog)
import json

app = QApplication([])

mw = QWidget()
mw.setWindowTitle('Умные заметки')

Main_line = QHBoxLayout()
line_1 = QVBoxLayout()
line_2 = QVBoxLayout()
notes_list = QListWidget()
notes_label = QLabel('Список заметок')
create_note = QPushButton('Создать заметку')
del_note = QPushButton('Удалить заметку')
save_note = QPushButton('Сохранить заметку')
tags_label = QLabel('Список тегов')
tags_list = QListWidget()
enter_tag = QLineEdit()
enter_tag.setPlaceholderText('Введите тег...')
pin_tag = QPushButton('Добавить к заметке')
unpin_tag = QPushButton('Открепить от заметки')
find_by_tag = QPushButton('Искать заметки по тегу')
text = QTextEdit()
line_1.addWidget(text)
line_2.addWidget(notes_label)
line_2.addWidget(notes_list)
line_3 = QHBoxLayout()
line_4 = QHBoxLayout()
line_3.addWidget(create_note)
line_3.addWidget(del_note)
line_4.addWidget(save_note)
line_2.addLayout(line_3)
line_2.addLayout(line_4)
line_2.addWidget(tags_label)
line_2.addWidget(tags_list)
line_2.addWidget(enter_tag)
line_5 = QHBoxLayout()
line_6 = QHBoxLayout()
line_5.addWidget(pin_tag)
line_5.addWidget(unpin_tag)
line_6.addWidget(find_by_tag)
line_2.addLayout(line_5)
line_2.addLayout(line_6)
Main_line.addLayout(line_1)
Main_line.addLayout(line_2)
mw.setLayout(Main_line)


def show_note():
    name = notes_list.selectedItems()[0].text()
    text.setText(notes[name]['текст'])
    tags_list.clear()
    tags_list.addItems(notes[name]['теги'])

def add_note():
    note_name, ok = QInputDialog.getText(
        mw, 'Добавить заметку', 'Название заметки'
    )
    if ok and note_name != '':
        notes[note_name] = {'текст' : '', 'теги' : []}
        notes_list.addItem(note_name)

def save():
    if notes_list.selectedItems():
        name = notes_list.selectedItems()[0].text()
        notes[name]['текст'] = text.toPlainText()
        with open('notes.data.json','w', encoding= 'utf-8') as file:
            json.dump(notes, file, ensure_ascii=False)
    else:
        print('Заметка не выбрана!')

def delete():
    if notes_list.selectedItems():
        name = notes_list.selectedItems()[0].text()
        del notes[name]
        notes_list.clear()
        tags_list.clear()
        text.clear()
        notes_list.addItems(notes)
        with open('notes.data.json','w', encoding= 'utf-8') as file:
            json.dump(notes, file, ensure_ascii=False)
    else:
        print('Заметка не выбрана!')

def add_tag():
    if notes_list.selectedItems():
        name = notes_list.selectedItems()[0].text()
        tag = enter_tag.text()
        if not tag in notes[name]['теги']:
            notes[name]['теги'].append(tag)
            tags_list.addItem(tag)
            enter_tag.clear()
        with open('notes.data.json','w', encoding= 'utf-8') as file:
            json.dump(notes, file, ensure_ascii=False)
    else:
        print('Заметка для добавления тега не выбрана!')

def del_tag():
    if notes_list.selectedItems():
        name = notes_list.selectedItems()[0].text()
        if tags_list.selectedItems():
            tag = tags_list.selectedItems()[0].text()
            notes[name]['теги'].remove(tag)
            tags_list.clear()
            tags_list.addItems(notes[name]['теги'])
            with open('notes.data.json','w', encoding= 'utf-8') as file:
                json.dump(notes, file, ensure_ascii=False)
    else:
        print('Заметка для удаления тега не выбрана!')

def search_tag():
    tag = enter_tag.text()
    if find_by_tag.text() == 'Искать заметки по тегу':
        filtered_note = dict()
        for note in notes:
            if tag in notes[note]['теги']:
                filtered_note[note] = notes[note]
        find_by_tag.setText('Сбросить поиск')
        notes_list.clear()
        tags_list.clear()
        notes_list.addItems(filtered_note)
    elif find_by_tag.text() == 'Сбросить поиск':
        notes_list.clear()
        enter_tag.clear()
        tags_list.clear()
        notes_list.addItems(notes)    
        find_by_tag.setText('Искать заметки по тегу')

find_by_tag.clicked.connect(search_tag)
pin_tag.clicked.connect(add_tag)
unpin_tag.clicked.connect(del_tag)
notes_list.itemClicked.connect(show_note)
create_note.clicked.connect(add_note)
save_note.clicked.connect(save)
del_note.clicked.connect(delete)
with open('notes.data.json','r', encoding= 'utf-8') as file:
    notes = json.load(file)
notes_list.addItems(notes)

mw.show()
app.exec_()