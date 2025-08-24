from document_wrapper import DocumentWrapper
from page_buffer_item import PageBufferItem
class PageBuffer(ABC):
    def __init__(self, doc:DocumentWrapper):
        self.doc = doc
        # self.buffer:Dict[int, PageBufferItem] = {}

    # def request_pages(self, page_numbers:List[int]) -> Dict[int, PageBufferItem]:
        # return 
        # return {
            # page_idx: PageBufferItem(
                # pix_item = self.doc.getBufferItem(page_idx)
            # )
            # for page_idx in page_numbers
        # }
    @classmethod
    def add_pages(self, pages_idxes, to_return=True):
        pass

    @classmethod
    @property
    def page_idxes(self):
        pass

    def refresh_page(self, page_idx):
        if page_idx in self.page_idxes:
            self.doc.updateBufferItems([page_idx]) # FIXME
            # pix = self.doc[page_number].get_pixmap(alpha=False)
            # img = QImage(pix.samples, pix.width, pix.height, pix.stride, QImage.Format.Format_RGB888)
            # qpix = QPixmap.fromImage(img)
            # qpixItem = self.doc.getQPixItem(page_number)
            # self.buffer[page_number].setPixmap(qpix)


class LazyPageBuffer(PageBuffer):
    def __init__(self, doc):
        super().__init__(doc)
        self.buffer = {}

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
