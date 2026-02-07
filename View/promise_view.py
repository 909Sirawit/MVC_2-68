"""
PromiseView - View สำหรับแสดงข้อมูลคำสัญญา

คลาสนี้รับผิดชอบการแสดงรายการคำสัญญา, รายละเอียดคำสัญญา 
และรับ input สำหรับการอัปเดตความคืบหน้า
"""
from View.base_view import BaseView


class PromiseView(BaseView):
    """
    View สำหรับจัดการการแสดงผลคำสัญญา
    
    สืบทอดจาก BaseView เพื่อใช้งาน methods พื้นฐาน
    
    Methods:
        show_promise_list(promises): แสดงรายการคำสัญญาทั้งหมด
        show_promise_details(data): แสดงรายละเอียดคำสัญญาพร้อมประวัติอัปเดต
        get_update_input(): รับ input สำหรับเพิ่มความคืบหน้า
    """
    
    def show_promise_list(self, promises):
        """
        แสดงรายการคำสัญญาทั้งหมดในรูปแบบตาราง
        
        Args:
            promises: list ของ dict คำสัญญาทั้งหมด
            
        Returns:
            str: ID ที่ผู้ใช้เลือก หรือ string ว่างถ้ากด Enter
        """
        self.show_header("รายการคำสัญญาทั้งหมด")
        print(f"{'ID':<5} {'วันที่':<12} {'สถานะ':<15} {'นักการเมือง':<20} {'คำสัญญา'}")
        print("-" * 80)
        for p in promises:
            print(f"{p['id']:<5} {p['date']:<12} {p['status']:<15} {p['politician_name']:<20} {p['detail']}")
        print("-" * 80)
        return input("\nพิมพ์ ID เพื่อดูรายละเอียด หรือกด Enter เพื่อย้อนกลับ: ")
    
    def show_promise_details(self, data):
        """
        แสดงรายละเอียดคำสัญญาพร้อมประวัติความคืบหน้า
        
        Args:
            data: dict ประกอบด้วย
                - promise: ข้อมูลคำสัญญา
                - politician: ข้อมูลนักการเมือง
                - updates: รายการอัปเดตทั้งหมด
        """
        self.clear_screen()
        p = data['promise']
        pol = data['politician']
        
        self.show_header(f"รายละเอียดคำสัญญา: {p['id']}")
        print(f"คำสัญญา: {p['detail']}")
        print(f"ผู้สัญญา: {pol['name']} ({pol['party']})")
        print(f"วันที่ประกาศ: {p['date']}")
        print(f"สถานะปัจจุบัน: {p['status']}")
        
        print("\n--- ประวัติความคืบหน้า (Updates) ---")
        if not data['updates']:
            print("ยังไม่มีการอัปเดต")
        else:
            for u in data['updates']:
                print(f"[{u['date']}] : {u['detail']}")
        print("-" * 50)
    
    def get_update_input(self):
        """
        รับ input สำหรับเพิ่มความคืบหน้าของคำสัญญา
        
        Returns:
            str: รายละเอียดความคืบหน้า หรือ 'cancel' ถ้าต้องการยกเลิก
        """
        print("\n[เพิ่มความคืบหน้า]")
        return input("ระบุรายละเอียดความคืบหน้า (หรือพิมพ์ 'cancel' เพื่อยกเลิก): ")