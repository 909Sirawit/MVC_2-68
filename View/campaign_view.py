"""
CampaignView - View สำหรับแสดงข้อมูลแคมเปญการเลือกตั้ง

คลาสนี้รับผิดชอบการแสดงรายการแคมเปญและรายละเอียดแคมเปญ
"""
from View.base_view import BaseView


class CampaignView(BaseView):
    """
    View สำหรับจัดการการแสดงผลข้อมูลแคมเปญการเลือกตั้ง
    
    สืบทอดจาก BaseView เพื่อใช้งาน methods พื้นฐาน
    
    Methods:
        show_campaign_list(campaigns): แสดงรายการแคมเปญทั้งหมด
        show_campaign_details(campaign): แสดงรายละเอียดแคมเปญ
    """
    
    def show_campaign_list(self, campaigns):
        """
        แสดงรายการแคมเปญการเลือกตั้งในรูปแบบตาราง
        
        Args:
            campaigns: list ของ dict ข้อมูลแคมเปญทั้งหมด
            
        Returns:
            str: ID ที่ผู้ใช้เลือก หรือ string ว่างถ้ากด Enter
        """
        self.show_header("รายการแคมเปญการเลือกตั้ง")
        print(f"{'ID':<6} {'ปี พ.ศ.':<10} {'เขตเลือกตั้ง'}")
        print("-" * 50)
        for c in campaigns:
            print(f"{c['id']:<6} {c['year']:<10} {c['constituency']}")
        print("-" * 50)
        return input("\nพิมพ์ ID เพื่อดูรายละเอียด หรือกด Enter เพื่อย้อนกลับ: ")
    
    def show_campaign_details(self, campaign):
        """
        แสดงรายละเอียดแคมเปญการเลือกตั้ง
        
        Args:
            campaign: dict ข้อมูลแคมเปญ
        """
        self.clear_screen()
        self.show_header(f"รายละเอียดแคมเปญ: {campaign['id']}")
        print(f"ปีการเลือกตั้ง: พ.ศ. {campaign['year']}")
        print(f"เขตเลือกตั้ง: {campaign['constituency']}")
        print("-" * 50)
