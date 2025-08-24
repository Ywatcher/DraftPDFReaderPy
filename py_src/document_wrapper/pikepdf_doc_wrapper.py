from abc import ABC
from typing import Dict, Union, List, Tuple
from typedef import FitzPage_, FitzDoc_, PikeDoc_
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

    @property
    def pageCount(self) -> int: 
        return len(self.doc.pages)

    def getPageWH(self, page_idx:int) -> Tuple[float,float]:
        page = self.doc.pages[page_idx]
        mediabox = page.obj['/MediaBox']
        width  = float(mediabox[2] - mediabox[0])
        height = float(mediabox[3] - mediabox[1])
        return width, height

    def getFitzPages(self, page_idxes:List[int]) -> Dict[int, FitzPage_]:
        page_bytebuffer = io.BytesIO()
        with PikeDoc_.new() as f: 
            for page_idx in page_idxes:
                f.pages.append(self.doc.pages[page_idx]) 
            f.save(page_bytebuffer)
        page_bytebuffer.seek(0)
        fitz_doc = fitz.open("pdf", page_bytebuffer.read())
        pages = [page for page in fitz_doc]
        page_dict = dict(zip(page_idxes, pages))
        return page_dict

    def getPixItem(self, page_idx:int) -> PageBufferItem:
        fitz_page = self.getFitzPages([page_idx])[page_idx] 
        item = PageBufferItem.frmFitzPage(fitz_page,page_idx)
        return item

    def getPixItems(self, page_idxes:List[int]) -> Dict[int, PageBufferItem]:
        fitz_pages = self.getFitzPages(page_idxes) 
        items = {
            page_idx: PageBufferItem.frmFitzPage(page, page_idx)
            for page_idx, page in fitz_pages.items()
        }
        return items

    def updatePageItems(self, page_items:List[PageBufferItem]):
        page_idxes = [item.page_idx for item in page_items]
        new_fitz_pages = self.getFitzPages(page_idxes)
        for item in page_items:
            page_idx = item.page_idx
            print(page_idx)
            pix = new_fitz_pages[page_idx].get_pixmap(alpha=False)
            img = QImage(pix.samples, pix.width, pix.height, pix.stride, QImage.Format.Format_RGB888)
            qpix = QPixmap.fromImage(img)
            item.setPixmap(qpix)

    def saveFile(self, path):
        self.doc.save(path)



        
        




