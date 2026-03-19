# ROS2 Communication Study

이 프로젝트는 ROS2 (Robot Operating System 2) 통신 방식을 공부하기 위한 예제 코드와 패키지들을 포함합니다. ROS2의 기본 개념인 노드, 토픽, 서비스, 액션을 실습할 수 있습니다.

## 프로젝트 구조

- `src/my_interface_pkg/`: ROS2 인터페이스 (메시지, 서비스, 액션) 정의
- `src/my_turtle_pkg/`: 터틀 시뮬레이터를 활용한 예제 (현재 .gitignore에 포함되어 있음)
- `src/service_pkg/`: 서비스 통신 예제

## 설치 및 빌드

1. ROS2 환경 설정 (예: `source /opt/ros/humble/setup.bash`)
2. 워크스페이스로 이동: `cd /path/to/kairos_ws`
3. 의존성 설치: `rosdep install --from-paths src --ignore-src -r -y`
4. 빌드: `colcon build`
5. 환경 설정: `source install/setup.bash`

## 실행 예제

### 토픽 통신
```bash
ros2 run my_interface_pkg talker
ros2 run my_interface_pkg listener
```

### 서비스 통신
```bash
ros2 run service_pkg service_server
ros2 run service_pkg service_client
```

## 추가 공부할 것들

- **ROS2 기본 개념**: 노드(Node), 토픽(Topic), 서비스(Service), 액션(Action)
- **메시지 타입**: 표준 메시지와 커스텀 메시지 정의
- **런치 파일**: 여러 노드를 동시에 실행하는 launch 파일 작성
- **파라미터**: 노드 파라미터 설정 및 사용
- **TF (Transform)**: 좌표 변환
- **RViz와 Gazebo**: 시각화 및 시뮬레이션
- **ROS2 보안**: DDS 보안 설정
- **다중 머신 통신**: ROS2 네트워크 설정
- **실시간 성능**: 실시간 요구사항을 위한 설정
- **ROS2 패키지 관리**: 패키지 생성, 의존성 관리
- **디버깅 도구**: rqt, ros2 doctor 등

더 자세한 내용은 [ROS2 공식 문서](https://docs.ros.org/en/humble/)를 참고하세요.

## 기여

이 프로젝트는 학습 목적으로 만들어졌습니다. 개선 사항이나 추가 예제가 있으면 PR을 보내주세요.

## 라이선스

이 프로젝트는 MIT 라이선스를 따릅니다.