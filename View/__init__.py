"""
View Package - รวม View classes ทั้งหมดสำหรับระบบติดตามคำสัญญา

แต่ละ View รับผิดชอบการแสดงผลในส่วนที่เกี่ยวข้อง:
- BaseView: คลาสพื้นฐาน
- MenuView: เมนูหลัก
- AuthView: ระบบ login
- PromiseView: แสดงคำสัญญา
- PoliticianView: แสดงนักการเมือง
- CampaignView: แสดงแคมเปญการเลือกตั้ง
"""
from View.base_view import BaseView
from View.menu_view import MenuView
from View.auth_view import AuthView
from View.promise_view import PromiseView
from View.politician_view import PoliticianView
from View.campaign_view import CampaignView

__all__ = [
    'BaseView',
    'MenuView', 
    'AuthView',
    'PromiseView',
    'PoliticianView',
    'CampaignView'
]
