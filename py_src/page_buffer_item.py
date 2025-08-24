from abc import ABC
from PyQt6.QtWidgets import QApplication, QGraphicsScene, QGraphicsView, QGraphicsPixmapItem
from PyQt6.QtGui import QPixmap
from typing import Union,Dict,List


from page_component import PageComponentItem, getPgComponentItemsFrmFitz
class PageBufferItem(QGraphicsPixmapItem):
    def __init__(self, qpix:QPixmap, components:List[PageComponentItem], page_idx:int):
        # FIXME: if id can get then change components to dict 
        super().__init__(qpix)
        self.components = components
        self.page_idx = page_idx

    @staticmethod
    def frmFitzPage(fitz_page:"FitzPage_", page_idx) -> "PageBufferItem":
        from pymupdf import Page as FitzPage_
        from PyQt6.QtGui import QPixmap, QImage
        pix = fitz_page.get_pixmap(alpha=False)
        img = QImage(pix.samples, pix.width, pix.height, pix.stride, QImage.Format.Format_RGB888)
        qpix = QPixmap.fromImage(img)
        # TODO: get components
        components = getPgComponentItemsFrmFitz(fitz_page)
        item = PageBufferItem(qpix, components, page_idx)
        return item


# class PlumberPageBufferItem(PageBufferItem):
    # def __init__(self, pix_item, additional_info):
        # super().__init__(pix_item, additional_info)
        # # TODO

    # def has_plumber(self):
        # return "plumber" in self.additional_info.keys()

    # @property
    # def plumber(self):
        # if "plumber" not in self.additional_info or \
                # self.additional_info[plumber] is None:
            # self.get_plumber()
        # return self.additional_info["plumber"]

    # def get_plumber(self):
        # pass
    # def free_plumber(self):
        # if "plumber" in self.additional_info.keys():
            # self.additional_info["plumber"].close(((())))

# class PlumberBu
# class PageBufferItem(QGraphicsPixmapItem):
    # def __init__(self, pix_item:QGraphicsPixmapItem, additional_info=None):
        # self.pix_item = pix_item
        # if additional_info is None:
            # additional_info = {}
        # self.additional_info = additional_info

    # def setPixmap(self, qpix:QPixmap):
        # self.pix_item.setPixmap(qpix)

    # def add_to_scene(self, scene):
        # pass #TODO 

    # def update(self):
        # pass
