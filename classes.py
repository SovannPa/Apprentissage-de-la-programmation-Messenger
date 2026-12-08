class User:
    def __init__(self, id: int, name: str) -> None:
        self.id = id
        self.name = name

    def __repr__(self) -> str:
        return f'User(id={self.id}, name={self.name})'

    def to_dict(self) -> dict:
        return {'id': self.id, 'name': self.name}

    @classmethod
    def from_dict(cls, user_as_dict: dict) -> 'User':
        return cls(user_as_dict['id'], user_as_dict['name'])

class Channel:
    def __init__(self, id: int, name: str, member_ids: list[int]) -> None:
        self.id = id
        self.name = name
        self.member_ids = member_ids

    def __repr__(self) -> str:
        return f'Channel(id={self.id}, name={self.name}, member_ids={self.member_ids})'

    def to_dict(self) -> dict:
        return {'id': self.id, 'name': self.name, 'member_ids': self.member_ids}

    @classmethod
    def from_dict(cls, channel_as_dict: dict) -> 'Channel':
        return cls(channel_as_dict['id'], channel_as_dict['name'], channel_as_dict['member_ids'])

from datetime import datetime


class Message:
    def __init__(self, id: int, reception_date: datetime, sender_id: int, channel_id: int, content: str) -> None:
        self.id = id
        self.reception_date = reception_date
        self.sender_id = sender_id
        self.channel_id = channel_id
        self.content = content

    def __repr__(self) -> str:
        return (f'Message(id={self.id}, reception_date={self.reception_date}, '
                f'sender_id={self.sender_id}, channel_id={self.channel_id}, content={self.content})')

    def to_dict(self) -> dict:
        # Les clefs restent celles du storage.json existant
        return {
            'id': self.id,
            'reception_date': self.reception_date.isoformat(timespec='seconds'),
            'sender_id': self.sender_id,
            'channel': self.channel_id,
            'content': self.content,
        }

    @classmethod
    def from_dict(cls, message_as_dict: dict) -> 'Message':
        return cls(
            message_as_dict['id'],
            datetime.fromisoformat(message_as_dict['reception_date']),
            message_as_dict['sender_id'],
            message_as_dict['channel'],
            message_as_dict['content'],
        )