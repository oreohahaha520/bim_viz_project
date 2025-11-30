#!/usr/bin/env bash
set -e

# 進到 workspace
cd /root/ros2_ws

# 先載 ROS2 基礎環境
source /opt/ros/humble/setup.bash

# 在這個 shell 裡定義 r：build + source install
r() {
  echo "[r] cd /root/ros2_ws"
  cd /root/ros2_ws

  echo "[r] source /opt/ros/humble/setup.bash"
  source /opt/ros/humble/setup.bash

  echo "[r] colcon build --packages-select autoemailserver"
  colcon build --packages-select autoemailserver

  echo "[r] source install/setup.bash"
  source install/setup.bash

  echo "[r] done. you can now: ros2 run autoemailserver auto_email_server"
}

echo "✅ autoemailserver env loaded."
echo "   在這個 shell 裡可以直接打："
echo "     r       # 重新 build + source install"
echo "     ros2 run autoemailserver auto_email_server"

# 開一個互動 bash，沿用目前這個環境（包含 r function）
exec bash
