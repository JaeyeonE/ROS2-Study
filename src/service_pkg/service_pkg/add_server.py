import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts

class AddTwoIntsNode(Node):
    def __init__(self):
        super().__init__("add_two_ints_server_node")
        self.server_ = self.create_service(AddTwoInts, 'add_ints', self.add_callback)
        self.get_logger().info("Server has been started")

    def add_callback(self, request, response):         
        response.sum = request.a + request.b
        self.get_logger().info(f'Request: a={request.a}, b={request.b}, sum={response.sum}')
        return response  
        

def main(args=None):
    rclpy.init(args = args)
    node = AddTwoIntsNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()