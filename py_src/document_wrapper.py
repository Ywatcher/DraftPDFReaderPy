from abc import ABC
from typing import Dict, Union, List, Tuple
from pymupdf import Document as FitzDoc_
from pikepdf._core import Pdf as PikeDoc_
from os import PathLike

from page_buffer_item import PageBufferItem
from page_component import PageComponentItem, getPgComponentItemsFrmFitz

import sys
# import fitz  # PyMuPDF
from PyQt6.QtWidgets import (
    QApplication, QLabel, QMainWindow, QDockWidget,
    QVBoxLayout, QWidget, QHBoxLayout,QScrollArea
)
from PyQt6.QtWidgets import QApplication, QGraphicsScene, QGraphicsView, QGraphicsPixmapItem

from PyQt6.QtGui import QPixmap, QImage
from PyQt6.QtCore import Qt
# from PyQt6.QtPdf import QPdfDocument, QPdfView
import fitz
from PyQt6.QtCore import QFileSystemWatcher
import os


class DocumentWrapper(ABC):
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

class StandardDocumentWrapper(DocumentWrapper):
    def __init__(self, doc:Document, metadata=None, structure_tree=None, has_components=False):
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

    @classmethod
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
        

class PikePdfDocumentWrapper(DocumentWrapper):
    def __init__(self, doc):
        pass
