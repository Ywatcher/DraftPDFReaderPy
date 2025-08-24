from abc import ABC
from typing import Dict, Union, List, Tuple
from os import PathLike

from page_buffer_item import PageBufferItem
from page_component import PageComponentItem, getPgComponentItemsFrmFitz


class DocumentWrapper(ABC):
    @classmethod
    @property
    def pageCount(self) -> int:
        raise NotImplementedError

    @classmethod 
    def getPixItem(self, page_idx:int) -> "QGraphicsPixmapItem":
        raise NotImplementedError

    @classmethod
    def getPixItems(self, page_idxes:List[int]) -> Dict[int, PageBufferItem]:
        raise NotImplementedError

    @classmethod
    def getPageWH(self, page_idx:int) -> Tuple[float,float]:
        raise NotImplementedError

    @classmethod
    def saveFile(self, path:Union[str,PathLike[str]]):
        raise NotImplementedError

    @classmethod 
    def addImage(self,*args):
        raise NotImplementedError

