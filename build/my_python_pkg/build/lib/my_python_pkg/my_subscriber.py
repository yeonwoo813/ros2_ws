import rclpy 
from rclpy.node import Node
from turtlesim.msg import Pose 

class MySubscriber(Node):
    def __init__(self):
        super().__init__('my_subscriber') #노드 이름 설정
        self.subscription = self.create_subscription(   #어떤 데이터를 어디서 가져올지
            Pose,             #메시지 타입
            '/turtle1/pose',  #토픽 이름
            self.callback,    #콜백 함수
            10                #큐 사이즈
        )
        
    def callback(self, msg):  #topic에서 메시지가 들어올 때마다 호출
        print("X: ", msg.x, ", Y: ", msg.y)
        
def main():
    rclpy.init()   #system 초기화
    
    turtlesim_subscriber = MySubscriber()  #노드 객체 생성
    rclpy.spin(turtlesim_subscriber)  #무한루프
    
    turtlesim_subscriber.destroy_node()  #노드 종료
    rclpy.shutdown()                     #system 종료
    
if __name__ == '__main__':
    main()