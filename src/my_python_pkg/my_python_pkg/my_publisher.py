import rclpy 
from rclpy.node import Node
from geometry_msgs.msg import Twist #Twist : 로봇에게 내리는 속도 명령

#0.5초마다 거북이에게 "X방향으로 2.0, Y방향으로 2.0의 속도로 가라"는 명령을 계속 던지는 코드

class MyPublisher(Node):
    def __init__(self):
        super().__init__('my_publisher') #노드 이름 설정
        self.publisher = self.create_publisher(   #어떤 데이터를 어디서 가져올지
            Twist,             #메시지 타입
            '/turtle1/cmd_vel',  #토픽 이름
            10                #큐 사이즈
        )
        time_period = 0.5 #메시지 발행 주기
        self.timer = self.create_timer(time_period, self.timer_callback) #타이머 설정
        
        #0.5초마다 타이머콜백 실행
    def timer_callback(self):
        msg = Twist()
        msg.linear.x = 2.0
        msg.angular.z = 2.0
        self.publisher.publish(msg)

def main(args=None):        #외부에서 인수를 받을 수 있게 준비
    rclpy.init(args=args)   #system 초기화 / 받은 인수를 ROS 2 초기화 함수에 전달
    
    my_publisher = MyPublisher()  #노드 객체 생성
    rclpy.spin(my_publisher)  #무한루프
    
    my_publisher.destroy_node()  #노드 종료
    rclpy.shutdown()             #system 종료
                                           
if __name__ == '__main__':
    main()