#include "rclcpp/rclcpp.hpp"       //ROS2 C++ library
#include "turtlesim/msg/pose.hpp"  //turtle-pose datatype declaration


// 1. 노드 클래스 설계 (객체 지향 방식)
class PoseSubscriber : public rclcpp::Node {    //ROS2의 Node기능 상속
public:
    PoseSubscriber() : Node("my_pose_sub_node") { //노드 이름 설정
        // 2. 구독자 생성 (토픽명: /turtle1/pose, 큐 사이즈: 10)
        sub_ = this->create_subscription<turtlesim::msg::Pose>(   //받을 <데이터타입> 선언
            "/turtle1/pose", 10, //토픽명, 큐 사이즈(데이터 대기열 수)
            std::bind(&PoseSubscriber::pose_callback, this, std::placeholders::_1));  
            // &: 함수의 위치 class::함수명, this: 현재 객체, _1: 콜백 함수의 첫 번째 인자(받는 메시지)
    }

private:
    // 3. 콜백 함수: 데이터를 받았을 때 실행할 동작
    void pose_callback(const turtlesim::msg::Pose::SharedPtr msg) const {   //토픽이 들어올때마다 실행, msg: 받은 데이터, 맨뒤 const: 함수 실행 시 다른 변수들을 건드리지 않음
        RCLCPP_INFO(this->get_logger(), "거북이 위치 -> x: %.2f, y: %.2f", msg->x, msg->y);  //받은 데이터에서 x, y값을 로그로 출력
    }   //RCLCPP_INFO : ROS2 전용 출력 도구   //msg->x : 받은 메시지에서 x값을 가져옴
    rclcpp::Subscription<turtlesim::msg::Pose>::SharedPtr sub_;  //구독자 객체를 저장하는 변수, create_subscription을 변수에 담아둠
};

int main(int argc, char **argv) {
    rclcpp::init(argc, argv);                         // ROS2 시스템 초기화
    rclcpp::spin(std::make_shared<PoseSubscriber>()); // 노드 무한반복 실행
    rclcpp::shutdown();                               // 종료 시 시스템 정리
    return 0;
}