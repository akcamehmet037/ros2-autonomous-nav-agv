#!/usr/bin/env python3
import rclpy
from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult
from geometry_msgs.msg import PoseStamped
import time
import sys

def main():
    rclpy.init()
    navigator = BasicNavigator()

    print("Nav2 sistemine bağlanılıyor, lütfen bekleyin...")
    navigator.waitUntilNav2Active()
    print("Nav2 Aktif! Dinamik Navigasyon Sistemi Hazır.\n")

    while True:
        try:
            print("-" * 50)
            print("Robotu göndermek istediğiniz koordinatları girin (Çıkış için Ctrl+C)")
            
            # Kullanıcıdan canlı X ve Y koordinat girdisi alıyoruz
            x_input = input("Hedef X koordinatı: ")
            y_input = input("Hedef Y koordinatı: ")
            
            # Sayı kontrolü
            x_val = float(x_input)
            y_val = float(y_input)
            
        except ValueError:
            print("[HATA]: Lütfen geçerli bir sayı girin (Örn: 1.45 veya -0.80)")
            continue
        except KeyboardInterrupt:
            print("\nSistemden çıkış yapılıyor. Kendine iyi bak hacı!")
            break

        # Hedef Pose mesajını oluşturma
        goal_pose = PoseStamped()
        goal_pose.header.frame_id = 'map'
        goal_pose.header.stamp = navigator.get_clock().now().to_msg()
        goal_pose.pose.position.x = x_val
        goal_pose.pose.position.y = y_val
        goal_pose.pose.orientation.w = 1.0

        print(f"\n[EMİR ALINDI]: Robot ({x_val}, {y_val}) noktasına doğru harekete geçiyor...")
        navigator.goToPose(goal_pose)

        # Rota takibi ve canlı mesafe raporu
        while not navigator.isTaskComplete():
            feedback = navigator.getFeedback()
            if feedback:
                print(f"Hedefe kalan mesafe: {feedback.distance_remaining:.2f} metre.", end="\r")
            time.sleep(1.0)

        # Sonuç kontrolü
        result = navigator.getResult()
        if result == TaskResult.SUCCEEDED:
            print(f"\n[BAŞARI]: Robot ({x_val}, {y_val}) noktasına ulaştı! Yeni emir bekleniyor...\n")
        elif result == TaskResult.CANCELED:
            print("\n[İPTAL]: Görev kullanıcı tarafından iptal edildi.\n")
        else:
            print("\n[HATA]: Robot hedefe ulaşamadı! Rota engellenmiş olabilir.\n")

    rclpy.shutdown()

if __name__ == '__main__':
    main()
