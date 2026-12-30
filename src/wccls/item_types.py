from dataclasses import dataclass
from datetime import date
from enum import Enum


class ParseError(Exception):
	pass


StatusType = Enum('StatusType', [])


def _AddStatusType(name):
	global StatusType  # noqa: PLW0603
	names = [x.name for x in StatusType]  # ty: ignore[missing-union-attribute]
	names.append(name)
	StatusType = Enum('StatusType', names)


FormatType = Enum('Format', ['DownloadableAudiobook', 'eBook', 'Book', 'DVD', 'BluRay', 'GraphicNovel', 'Object3D'])


@dataclass
class Item:
	"""Base class for all items"""

	title: str
	isDigital: bool
	format: FormatType

	@property
	def status(self) -> StatusType:
		return StatusType[self.__class__.__name__]

	@classmethod
	def __init_subclass__(cls, *args, **kwargs):
		_AddStatusType(cls.__name__)


@dataclass
class Checkout(Item):
	"""Checked out item"""

	dueDate: date
	renewals: int

	@property
	def renewable(self):
		return not self.isDigital and self.renewals > 0


@dataclass
class HoldPaused(Item):
	"""Paused hold"""

	reactivationDate: date | None


@dataclass
class HoldReady(Item):
	"""Being held at the library"""

	expiryDate: date


@dataclass
class HoldInTransit(Item):
	"""Shipping to the library"""


@dataclass
class HoldNotReady(Item):
	"""In the queue"""

	activationDate: date
	queuePosition: int
	copies: int
