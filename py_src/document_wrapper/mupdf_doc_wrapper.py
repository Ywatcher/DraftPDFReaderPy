from abc import ABC
from typing import Dict, Union, List, Tuple
from typedef import FitzDoc_
import os
from os import PathLike

from page_buffer_item import PageBufferItem
from page_component import PageComponentItem, getPgComponentItemsFrmFitz

from PyQt6.QtWidgets import QGraphicsPixmapItem
from PyQt6.QtGui import QPixmap, QImage
import fitz
# FIXME
from PyQt6.QtCore import QFileSystemWatcher


from .document_wrapper import DocumentWrapper


class FitzDocumentWrapper(DocumentWrapper):
    def __init__(self, doc: FitzDoc_, metadata=None, structure_tree=None, has_components=False):
        """
        doc: fitz document 
        metadata
        structure_tree
        has_components: bool, whether getting components in each page
        """
        super().__init__()
        self.doc = doc 
        self.metadata = metadata
        self.structure_tree = structure_tree
        self.has_components = has_components
    
    @property
    def pageCount(self) -> int: 
        return self.doc.page_count

    def getPageWH(self, page_idx:int) -> Tuple[float,float]:
        rect = self.doc[page_idx].rect
        return rect.width, rect.height

    def getPixItem(self, page_idx:int) -> PageBufferItem:
        pix = self.doc[page_idx].get_pixmap(alpha=False)
        img = QImage(pix.samples, pix.width, pix.height, pix.stride, QImage.Format.Format_RGB888)
        qpix = QPixmap.fromImage(img)
        item = PageBufferItem(qpix, self.getComponentItems(page_idx),page_idx)
        return item

    def getComponentItems(self, page_idx:int) -> PageComponentItem:
        # For single page
        # FIXME
        page = self.doc[page_idx]
        components = getPgComponentItemsFrmFitz(page)
        return components

    def getPixItems(self, page_idxes:List[int]) -> Dict[int, PageBufferItem]:
        # TODO: better implementation
        return {
                page_idx: self.getPixItem(page_idx)
                for page_idx in page_idxes
            }

    def updatePageItems(self, page_items:List[PageBufferItem]):
        for item in page_items:
            page_idx = item.page_idx
            print(page_idx)
            pix = self.doc[page_idx].get_pixmap(alpha=False)
            img = QImage(pix.samples, pix.width, pix.height, pix.stride, QImage.Format.Format_RGB888)
            qpix = QPixmap.fromImage(img)
            item.setPixmap(qpix)
            # item.update() # FIXME

    def saveFile(self, path):
        self.doc.save(path)
        


