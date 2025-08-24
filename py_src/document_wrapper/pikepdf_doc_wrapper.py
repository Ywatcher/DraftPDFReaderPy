from abc import ABC
from typing import Dict, Union, List, Tuple
from pymupdf import Document as FitzDoc_
from pikepdf._core import Pdf as PikeDoc_
from os import PathLike
import io

from page_buffer_item import PageBufferItem
from page_component import PageComponentItem, getPgComponentItemsFrmFitz

from PyQt6.QtWidgets import QGraphicsPixmapItem
from PyQt6.QtGui import QPixmap, QImage
import fitz
from PyQt6.QtCore import QFileSystemWatcher
import os

from .document_wrapper import DocumentWrapper
class PikePdfDocumentWrapper(DocumentWrapper):
    def __init__(self, doc: PikeDoc_):
        super().__init__()
        self.doc = doc
        pass

    def getFitzPages(self, page_idxes:List[int]) -> List[FitzPage_]:
        # FIXME: to dict
        page_bytebuffer = io.BytesIO()
        with PikeDoc_.new() as f: 
            for page_idx in page_idxes:
                f.pages.append(self.doc.pages[page_idx]) 
            f.save(page_bytebuffer)
        page_bytebuffer.seek(0)
        fitz_doc = fitz.open("pdf", page_bytebuffer.read())
        return [page for page in fitz_doc]


    def getPixItem(self, page_idx:int) -> PageBufferItem:
        # TODO: start with multipages
        fitz_page = self.getFitzPages([page_idx]) # TODO: to dict 
        qpix = fitz_page.get_pixmap(alpha=False)
        # TODO: get components
        components = getPgComponentItemsFrmFitz(fitz_page)
        item = PageBufferItem(qpix, components, page_idx)
        return item

    def getPixItems(self, *args):
        pass

    


