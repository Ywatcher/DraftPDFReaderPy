from abc import ABC
from typing import Union,List,Dict,Optional
from document_wrapper import DocumentWrapper
from page_buffer_item import PageBufferItem
class PageBuffer(ABC):
    def __init__(self, doc:DocumentWrapper):
        self.doc = doc
        # self.scene = None

    # @classmethod
    # def init_scene(self, scene:Optional[QGraphicsScene] = None) -> QGraphicsScene:
        # pass

    @classmethod
    def add_pages(self, pages_idxes, to_return=True):
        pass

    @classmethod
    @property
    def page_idxes(self):
        pass

    def refresh_page(self, page_idx):
        if page_idx in self.page_idxes:
            self.doc.updatePageItems([self.buffer[page_idx]]) # FIXME

class LazyPageBuffer(PageBuffer):
    def __init__(self, doc:DocumentWrapper):
        # TODO: add all pages to scenes
        super().__init__(doc)
        self.buffer = {}
        # self.scene = None

    # def init_scene(self, scene=None) -> QGraphicsScene:
        # if self.scene is None: 
            # if scene is None: 
                # scene = QGraphicsScene()
                # self.scene = scene
        # else:
            # return self.scene


    @property
    def page_idxes(self):
        return self.buffer.keys()
        
    def return_pages(
        self, page_idxes, to_return=True
    ) -> Dict[int, PageBufferItem]:
        # get pages from doc wrapper which are not in buffer
        pages_not_in_buffer = [
            page_idx
            for page_idx in page_idxes
            if page_idx not in self.buffer
        ]
        self.buffer.update(self.doc.getPixItems(pages_not_in_buffer))
        if to_return:
            return {
                page_idx: self.buffer[page_idx]
                for page_idx in page_idxes
            }
