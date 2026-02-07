"""
BaseView - คลาสพื้นฐานสำหรับ View ทั้งหมด

คลาสนี้เป็น parent class ที่มี methods พื้นฐานสำหรับการแสดงผล
เช่น การล้างหน้าจอ, แสดงหัวข้อ, และแสดงข้อความ
"""
import os


class BaseView:
    """
    คลาสพื้นฐานสำหรับ View ทั้งหมดในระบบ
    
    Methods:
        clear_screen(): ล้างหน้าจอ terminal
        show_header(title): แสดงหัวข้อพร้อมเส้นขอบ
        show_message(msg): แสดงข้อความแจ้งเตือน
    """
    
    def clear_screen(self):
        """ล้างหน้าจอ terminal (รองรับ Windows และ Unix)"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def show_header(self, title):
        """
        แสดงหัวข้อพร้อมเส้นขอบ
        
        Args:
            title: ข้อความหัวข้อที่ต้องการแสดง
        """
        print("\n" + "="*50)
        print(f" {title}")
        print("="*50)
    
    def show_message(self, msg):
        """
        แสดงข้อความแจ้งเตือนให้ผู้ใช้
        
        Args:
            msg: ข้อความที่ต้องการแสดง
        """
        print(f"\n>>> {msg}")