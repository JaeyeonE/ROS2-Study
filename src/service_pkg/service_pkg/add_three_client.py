 
import rclpy
from rclpy.node import Node
from my_interface_pkg.srv import AddThreeInts

class AddIntsNode(Node):
    def __init__(self):
        super().__init__("add_three_ints_client_node")
        self.client_ = self.create_client(AddThreeInts, 'add_three_ints') ##이거 왜 add_three_ints가 아니라 add_ints지? 
        while not self.client_.wait_for_service(timeout_sec=1):
            self.get_logger().info("Waiting for server")       

        self.get_logger().info("Clinet node has been started")
        self.call_add_three_ints_service(3, 5, 8)


    def call_add_three_ints_service(self, c, d, e):
        request = AddThreeInts.Request()
        request.c = c
        request.d = d
        request.e = e
        future = self.client_.call_async(request)
        future.add_done_callback(self.response_callback)

    def response_callback(self, future):
        try:
            response = future.result()
            self.get_logger().info(f'Result: {response.result}')
        except Exception as e:
            self.get_logger().warn(f'{e}')

def main(args=None):
    rclpy.init(args = args)
    node = AddIntsNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()
