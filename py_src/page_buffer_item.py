from abc import ABC
from PyQt6.QtWidgets import QApplication, QGraphicsScene, QGraphicsView, QGraphicsPixmapItem
from PyQt6.QtGui import QPixmap
# class BufferItem:
    # pass 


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
from page_component import PageComponentItem
class PageBufferItem(QGraphicsPixmapItem):
    def __init__(self, qpix:QPixmap, components:List[PageComponentItem], page_idx:int):
        # FIXME: if id can be gotten then change components to dict 
        super().__init__(qpix)
        self.components = components
        self.page_idx = page_idx

    

    

# class ComponentPageBufferItem:
    # def __init__():
        # # components: a dict
        # pass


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

