import rclpy
from rclpy.node import Node
from my_interface_pkg.srv import AddThreeInts

class AddThreeIntsNode(Node):
    def __init__(self):
        super().__init__("add_three_ints_server_node")
        self.server_ = self.create_service(AddThreeInts, 'add_three_ints', self.add_callback)
        self.get_logger().info("Server has been started")

    def add_callback(self, request, response):         
        response.result = request.c + request.d + request.e
        self.get_logger().info(f'Request: c={request.c}, d={request.d}, e={request.e}, result={response.result}')
        return response  
        

def main(args=None):
    rclpy.init(args = args)
    node = AddThreeIntsNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()