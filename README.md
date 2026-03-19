기존의 내용을 바탕으로 가독성을 높이고, 프로젝트의 흐름이 한눈에 들어오도록 정리해 보았습니다. 기술 문서의 느낌을 살려 구조화했으며, 사용자가 바로 따라 할 수 있는 가이드를 강조했습니다.

---

# ROS2 Communication Study

이 저장소는 **ROS2 (Robot Operating System 2)**의 핵심 통신 메커니즘을 학습하기 위한 실습 공간입니다. 노드 간 데이터 교환의 기본이 되는 토픽, 서비스, 액션의 구현 방식을 단계별로 포함하고 있습니다.



## 프로젝트 구조

| 패키지명 | 설명 | 주요 내용 |
| :--- | :--- | :--- |
| **`my_interface_pkg`** | 커스텀 인터페이스 정의 | `.msg`, `.srv`, `.action` 파일 정의 및 관리 |
| **`service_pkg`** | 서비스 통신 실습 | 동기적 요청-응답(Request-Response) 패턴 구현 |
| **`my_turtle_pkg`** | 터틀 시뮬레이터 응용 | turtlesim을 이용한 노드 제어 실습 (진행 중) |

---

## 설치 및 빌드 (Installation & Build)

실행 전, 사용 중인 ROS2 배포판(예: Humble)이 설치되어 있어야 합니다.

1. **환경 로드 및 워크스페이스 이동**
   ```bash
   source /opt/ros/humble/setup.bash
   cd ~/path/to/your_ws
   ```

2. **의존성 설치**
   ```bash
   rosdep update
   rosdep install --from-paths src --ignore-src -r -y
   ```

3. **빌드 및 환경 설정**
   ```bash
   colcon build --symlink-install
   source install/setup.bash
   ```

---

## 실행 예제 (Usage)

### 1. 토픽 통신 (Topic)
데이터를 연속적으로 송수신하는 비동기 단방향 통신입니다.
```bash
# 터미널 1: 메시지 발행 (Publisher)
ros2 run my_interface_pkg talker

# 터미널 2: 메시지 구독 (Subscriber)
ros2 run my_interface_pkg listener
```

### 2. 서비스 통신 (Service)
특정 요청에 대해 응답을 받는 동기/비동기 쌍방향 통신입니다.
```bash
# 터미널 1: 서비스 서버 실행
ros2 run service_pkg service_server

# 터미널 2: 서비스 클라이언트 요청
ros2 run service_pkg service_client
```

---

## 학습 로드맵 (Learning Path)

현재 실습 내용 외에도 아래 개념들을 순차적으로 학습하는 것을 목표로 합니다.

* **Core Concepts**: 노드(Node) 생명주기 및 Executor 이해
* **Custom Interface**: 복합 데이터 구조를 위한 커스텀 메시지 설계
* **Launch System**: 여러 노드의 동기 실행 및 파라미터 주입
* **TF2 (Transform)**: 로봇 좌표계 간의 위치/자세 변환 관리
* **Simulation**: RViz2를 통한 데이터 시각화 및 Gazebo 물리 시뮬레이션 연동
* **Debugging**: `rqt_graph`, `ros2 topic echo`, `ros2 doctor`를 활용한 분석

---

## 참고 자료
* [ROS2 Humble 공식 문서](https://docs.ros.org/en/humble/)
* [ROS2 커뮤니티 (Answers)](https://answers.ros.org/)


* **License**: MIT License

---