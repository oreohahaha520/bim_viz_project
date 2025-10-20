#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile, ReliabilityPolicy, DurabilityPolicy, HistoryPolicy
from visualization_msgs.msg import Marker
from builtin_interfaces.msg import Duration
from nav_msgs.msg import Odometry

class BimAndRobotMarkers(Node):
    def __init__(self):
        super().__init__('bim_and_robot_markers')

        # ---------- Params ----------
        self.declare_parameter('frame_id', 'map')
        self.declare_parameter('mesh_resource', 'package://bim_viz/meshes/building.stl')
        self.declare_parameter('building_scale', 0.01)
        self.declare_parameter('building_offset_xyz', [0.0, 0.0, -1.0])
        self.declare_parameter('robot_scale', 0.0005)
        self.declare_parameter('robot_color_rgba', [1.0, 0.1, 0.1, 1.0])  # red
        self.declare_parameter('building_color_rgba', [0.6, 0.6, 0.6, 1.0])  # flat grey
        self.declare_parameter('odom_topic', '/odom')
        self.declare_parameter('publish_rate_hz', 10.0)

        self.frame_id    = self.get_parameter('frame_id').value
        self.mesh        = self.get_parameter('mesh_resource').value
        self.b_scale     = float(self.get_parameter('building_scale').value)
        self.b_off       = [float(x) for x in self.get_parameter('building_offset_xyz').value]
        self.r_scale     = float(self.get_parameter('robot_scale').value)
        rc               = [float(x) for x in self.get_parameter('robot_color_rgba').value]
        bc               = [float(x) for x in self.get_parameter('building_color_rgba').value]
        self.robot_rgba  = rc  # [r,g,b,a]
        self.build_rgba  = bc
        self.odom_topic  = self.get_parameter('odom_topic').value
        rate_hz          = float(self.get_parameter('publish_rate_hz').value)

        # ---------- Publishers ----------
        # Building: transient local (latched) so it stays without republishing
        latched_qos = QoSProfile(
            depth=1,
            reliability=ReliabilityPolicy.RELIABLE,
            durability=DurabilityPolicy.TRANSIENT_LOCAL,
            history=HistoryPolicy.KEEP_LAST
        )
        self.build_pub = self.create_publisher(Marker, 'building_marker', latched_qos)

        # Robot: normal reliable QoS, publishes at rate or when /odom updates
        robot_qos = QoSProfile(
            depth=10,
            reliability=ReliabilityPolicy.RELIABLE,
            durability=DurabilityPolicy.VOLATILE
        )
        self.robot_pub = self.create_publisher(Marker, 'robot_marker', robot_qos)

        # ---------- Odometry subscription ----------
        # Best-effort is common for odom, but reliable is also fine; keep it simple:
        self.create_subscription(Odometry, self.odom_topic, self._on_odom, 10)
        self.robot_pose = [0.0, 0.0, 0.0]  # x,y,z
        self.robot_yaw  = 0.0              # (unused here; mesh faces no special dir)

        # Publish building once; robot on a timer
        self._publish_building_once()
        self.timer = self.create_timer(1.0 / max(rate_hz, 1.0), self._publish_robot)

        self.get_logger().info(f'Building STL: {self.mesh}  scale={self.b_scale}  offset={self.b_off}')
        self.get_logger().info(f'Robot uses same STL: scale={self.r_scale}, color={self.robot_rgba}')
        self.get_logger().info(f'Listening to odom: {self.odom_topic}')

    # ---------- Helpers ----------
    def _mesh_marker(self, mid: int, sx: float, sy: float, sz: float,
                     px: float, py: float, pz: float,
                     rgba, ns: str) -> Marker:
        m = Marker()
        m.header.frame_id = self.frame_id
        m.header.stamp    = self.get_clock().now().to_msg()
        m.ns              = ns
        m.id              = mid
        m.type            = Marker.MESH_RESOURCE
        m.action          = Marker.ADD
        m.mesh_resource   = self.mesh
        # keep lighting looking matte by avoiding embedded materials
        m.mesh_use_embedded_materials = False

        m.pose.orientation.w = 1.0
        m.pose.position.x = px
        m.pose.position.y = py
        m.pose.position.z = pz

        m.scale.x = sx
        m.scale.y = sy
        m.scale.z = sz

        m.color.r, m.color.g, m.color.b, m.color.a = rgba[0], rgba[1], rgba[2], rgba[3]
        # lifetime = 0: persists; we republish robot periodically
        m.lifetime = Duration()
        return m

    def _publish_building_once(self):
        bx, by, bz = self.b_off
        building = self._mesh_marker(
            mid=1,
            sx=self.b_scale, sy=self.b_scale, sz=self.b_scale,
            px=bx, py=by, pz=bz,
            rgba=self.build_rgba,
            ns='bim_building'
        )
        self.build_pub.publish(building)

    def _publish_robot(self):
        x, y, z = self.robot_pose
        robot = self._mesh_marker(
            mid=2,
            sx=self.r_scale, sy=self.r_scale, sz=self.r_scale,
            px=x, py=y, pz=z,
            rgba=self.robot_rgba,
            ns='bim_robot'
        )
        self.robot_pub.publish(robot)

    def _on_odom(self, msg: Odometry):
        self.robot_pose[0] = float(msg.pose.pose.position.x)
        self.robot_pose[1] = float(msg.pose.pose.position.y)
        self.robot_pose[2] = float(msg.pose.pose.position.z)
        # If you want to use orientation/yaw later, grab msg.pose.pose.orientation here.

def main():
    rclpy.init()
    n = BimAndRobotMarkers()
    rclpy.spin(n)
    n.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
