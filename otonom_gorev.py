#!/usr/bin/env python3
import rclpy
from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult
from geometry_msgs.msg import PoseStamped
import time

def main():
    rclpy.init()
    navigator = BasicNavigator()

    # Nav2'nin tamamen hazır ve aktif olmasını bekliyoruz
    print("Nav2 sistemine bağlanılıyor, lütfen bekleyin...")
    navigator.waitUntilNav2Active()
    print("Nav2 Aktif! Otonom Senaryo Başlatılıyor.")

    # ------ 1. HEDEF NOKTASI TANIMLAMA ------
    goal_pose1 = PoseStamped()
    goal_pose1.header.frame_id = 'map'
    goal_pose1.header.stamp = navigator.get_clock().now().to_msg()
    goal_pose1.pose.position.x = 2.55
    goal_pose1.pose.position.y = -1.58
    goal_pose1.pose.orientation.w = 1.0

    # ------ 2. HEDEF NOKTASI TANIMLAMA ------
    goal_pose2 = PoseStamped()
    goal_pose2.header.frame_id = 'map'
    goal_pose2.header.stamp = navigator.get_clock().now().to_msg()
    goal_pose2.pose.position.x = -2.28
    goal_pose2.pose.position.y = 1.67
    goal_pose2.pose.orientation.w = 1.0

    # --- 1. GÖREV: Robotu İlk Noktaya Gönderme ---
    print("\n[GÖREV 1]: Robot 1. Hedef Noktasına Doğru Harekete Geçti...")
    navigator.goToPose(goal_pose1)

    # Robot yoldayken terminale durum raporu basıyoruz
    while not navigator.isTaskComplete():
        feedback = navigator.getFeedback()
        if feedback:
            print(f"1. Hedefe kalan mesafe: {feedback.distance_remaining:.2f} metre.", end="\r")
        time.sleep(1.0)

    # Varış durumunu kontrol etme
    if navigator.getResult() == TaskResult.SUCCEEDED:
        print("\n[BAŞARI]: 1. Noktaya varıldı! Yükleme işlemi için 4 saniye bekleniyor...")
        time.sleep(4.0) # Fabrika simülasyonu bekleme süresi
        
        # --- 2. GÖREV: Robotu İkinci Noktaya (Depoya) Gönderme ---
        print("\n[GÖREV 2]: Robot 2. Noktaya (Boşaltma Alanı) Doğru Yola Çıkıyor...")
        navigator.goToPose(goal_pose2)
        
        while not navigator.isTaskComplete():
            feedback = navigator.getFeedback()
            if feedback:
                print(f"2. Hedefe kalan mesafe: {feedback.distance_remaining:.2f} metre.", end="\r")
            time.sleep(1.0)
            
        if navigator.getResult() == TaskResult.SUCCEEDED:
            print("\n[MÜJDE]: 2. Noktaya da başarıyla varıldı. Tüm endüstriyel senaryo tamamlandı!")
        else:
            print("\n[HATA]: Robot 2. noktaya giderken görev iptal edildi veya başarısız oldu!")
    else:
        print("\n[HATA]: Robot 1. noktaya giderken başarısız oldu!")

    rclpy.shutdown()

if __name__ == '__main__':
    main()
