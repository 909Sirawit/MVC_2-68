"""
PoliticianView - View สำหรับแสดงข้อมูลนักการเมือง

คลาสนี้รับผิดชอบการแสดงรายชื่อนักการเมืองและหัวข้อที่เกี่ยวข้อง
"""
from View.base_view import BaseView


class PoliticianView(BaseView):
    """
    View สำหรับจัดการการแสดงผลข้อมูลนักการเมือง
    
    สืบทอดจาก BaseView เพื่อใช้งาน methods พื้นฐาน
    
    Methods:
        show_politician_list(politicians): แสดงรายชื่อนักการเมืองทั้งหมด
    """
    
    def show_politician_list(self, politicians):
        """
        แสดงรายชื่อนักการเมืองทั้งหมด
        
        Args:
            politicians: list ของ dict ข้อมูลนักการเมือง
            
        Returns:
            str: ID ที่ผู้ใช้เลือก หรือ string ว่างถ้ากด Enter
        """
        self.show_header("รายชื่อนักการเมือง")
        for pol in politicians:
            print(f"[{pol['id']}] {pol['name']} - {pol['party']}")
        return input("\nพิมพ์ ID นักการเมืองเพื่อดูคำสัญญา หรือกด Enter เพื่อย้อนกลับ: ")
