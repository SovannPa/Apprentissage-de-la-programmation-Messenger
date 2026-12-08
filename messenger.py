from datetime import datetime
from ast import literal_eval
import random as rd
import json

from classes import Channel, User, Message

###############################################################################----JSON----############################################################################
JSON_FILE_NAME = 'storage.json'

def load_server_data_from_file(filename: str) -> dict:
    with open(filename, encoding='utf-8') as json_file:
        data = json.load(json_file)
    return {
        'users': [User.from_dict(d) for d in data['users']],
        'channels': [Channel.from_dict(d) for d in data['channels']],
        'messages': [Message.from_dict(d) for d in data['messages']],
    }

def save_server_data_to_file(filename: str) -> None:
    data = {
        'users': [user.to_dict() for user in server_data['users']],
        'channels': [channel.to_dict() for channel in server_data['channels']],
        'messages': [message.to_dict() for message in server_data['messages']],
    }
    with open(filename, 'w', encoding='utf-8') as json_file:
        json.dump(data, json_file, ensure_ascii=False, indent=4)

server_data = load_server_data_from_file(JSON_FILE_NAME)

#######################################################################################################################################################################

def new_id(existing_ids: list[int]) -> int:
    id = rd.randint(0, 1000)
    while id in existing_ids:
        id = rd.randint(0, 1000)
    return id

def print_users(user_ids: list[int] | None = None) -> None:
    print('--------users list--------')
    for user in server_data['users']:
        if user_ids is None or user.id in user_ids:
            print('id :', user.id, ', name :', user.name)
    print('--------------------------')

def print_channels() -> None:
    print('--------channels--------')
    for channel in server_data['channels']:
        print('id :', channel.id, ', name :', channel.name)
    print('------------------------')

def users() -> None:

    print('---------option---------')
    print('print users : p')
    print('add user : a')
    print('back to the main menu : b')
    print('------------------------')

    choice = input('what do you want to do ? :')

    if choice == 'p':
        print_users()
        users()

    elif choice == 'b':
        menu()

    elif choice == 'a':
        id = new_id([user.id for user in server_data['users']])
        name = input('give a name :')
        server_data['users'].append(User(id, name))
        save_server_data_to_file(JSON_FILE_NAME)
        users()

    else:
        print('Unknown option:', choice)
        users()


def channels() -> None:

    print('---------option---------')
    print('print groups : p')
    print('add group : a')
    print('back to the main menu : b')
    print('------------------------')

    choice = input('what do you want to do ? :')

    if choice == 'p':
        print_channels()
        channels()

    elif choice == 'b':
        menu()

    elif choice == 'a':
        id = new_id([channel.id for channel in server_data['channels']])
        name = input('give a name :')
        print_users()
        member_ids = literal_eval(input('give a list of users to add (please give a list of ids) : '))
        server_data['channels'].append(Channel(id, name, member_ids))
        save_server_data_to_file(JSON_FILE_NAME)
        channels()

    else:
        print('Unknown option:', choice)
        channels()


def messages() -> None:

    print('---------option---------')
    print('print messages of a group : p')
    print('send message : s')
    print('back to the main menu : b')
    print('------------------------')

    choice = input('what do you want to do ? :')

    if choice == 'p':
        channel_ids = [channel.id for channel in server_data['channels']]
        print_channels()
        choice2 = input('give the id of the group : ')
        if not choice2.isdigit() or int(choice2) not in channel_ids:
            print('Unknown group:', choice2)
            messages()
            return
        channel_id = int(choice2)

        # id -> nom pour retrouver l'envoyeur
        names = {user.id: user.name for user in server_data['users']}

        # messages du groupe, triés par date
        group_messages = [message for message in server_data['messages'] if message.channel_id == channel_id]
        group_messages.sort(key=lambda message: message.reception_date)

        print('-----messages-----')
        if not group_messages:
            print('(no messages)')
        day = None
        for message in group_messages:
            date = message.reception_date
            if date.date() != day:
                day = date.date()
                print('------', day.strftime('%d/%m/%Y'), '------')
            sender = names.get(message.sender_id, 'Unknown')
            print(date.strftime('%H:%M:%S'), '|', sender, ':', message.content)
        print('------------------')
        messages()

    elif choice == 'b':
        menu()

    elif choice == 's':
        print_channels()
        choice2 = input('in which group ? (id) :')
        channel_ids = [channel.id for channel in server_data['channels']]
        if not choice2.isdigit() or int(choice2) not in channel_ids:
            print('Unknown group:', choice2)
            messages()
            return
        channel = next(channel for channel in server_data['channels'] if channel.id == int(choice2))
        print_users(channel.member_ids)
        sender_id = input('who are you ? (id) : ')
        content = input('type :')
        id = new_id([message.id for message in server_data['messages']])
        server_data['messages'].append(Message(id, datetime.now().replace(microsecond=0), int(sender_id), channel.id, content))
        save_server_data_to_file(JSON_FILE_NAME)
        messages()

    else:
        print('Unknown option:', choice)
        messages()


def menu() -> None:

    print('=== Messenger ===')
    print('u : users')
    print('m : messages')
    print('g : groups')
    print('x : exit')

    choice = input('Select an option between u, m, g, x :')

    if choice == 'x':
        print('Bye!')

    elif choice == 'u':
        users()

    elif choice == 'm':
        messages()

    elif choice == 'g':
        channels()

    else:
        print('Unknown option:', choice)
        menu()

menu()