<p align="center">
  <img src="assets/hero.svg" width="100%" alt="你好，我是屿见（sheep / resheep）——在代码与电路之间，造一点会动的东西。">
</p>

<p align="center">
  <a href="https://yujian.click/"><img src="assets/buttons/blog.svg" height="48" alt="个人博客：yujian.click"></a>
  &nbsp;
  <a href="https://github.com/resheep"><img src="assets/buttons/github.svg" height="48" alt="GitHub：@resheep"></a>
  &nbsp;
  <a href="mailto:3162422258@qq.com"><img src="assets/buttons/email.svg" height="48" alt="邮箱：写信给我"></a>
</p>

## 关于我 <sub>ABOUT ME</sub>

嗨，我是 **屿见**（sheep / [@resheep](https://github.com/resheep)），一名热爱技术的学生，喜欢 ROS 和各种有趣的小项目。

我的折腾路线大致是：从 STM32 的时钟、中断和 PWM，到 ESP32-S3 上的 micro-ROS，再到 ROS 2、SLAM 与舵机云台的机械结构。一边学，一边把踩过的坑和想明白的事写进[博客](https://yujian.click/)。

## 工具箱 <sub>TOOLBOX</sub>

<p align="center">
  <img src="assets/badges/c.svg" alt="C">
  <img src="assets/badges/cpp.svg" alt="C++">
  <img src="assets/badges/python.svg" alt="Python">
  <img src="assets/badges/stm32.svg" alt="STM32">
  <img src="assets/badges/esp32-s3.svg" alt="ESP32-S3">
  <img src="assets/badges/arduino.svg" alt="Arduino">
  <img src="assets/badges/ros2.svg" alt="ROS 2">
  <img src="assets/badges/microros.svg" alt="micro-ROS">
  <img src="assets/badges/slam.svg" alt="SLAM">
  <img src="assets/badges/linux.svg" alt="Linux">
  <img src="assets/badges/git.svg" alt="Git">
  <img src="assets/badges/mechanical.svg" alt="机械设计">
</p>

## 精选项目 <sub>FEATURED PROJECT</sub>

<a href="https://github.com/resheep/microros_mecanum_base">
  <img src="assets/project-controller.svg" width="100%" alt="精选项目：ESP32-S3 机器人控制器，基于 ESP32-S3 与 micro-ROS 的四轮麦克纳姆底盘控制器。">
</a>

- **从芯片到话题**：ESP32-S3 通过两路串口分别连接四路电机驱动板与 YDLIDAR X2 雷达，发布 `/odom`、`/scan`、`/encoder_data` 等 5 路话题。
- **听 ROS 2 的指挥**：基于 micro-ROS 接入 ROS 2 Humble，订阅 `/cmd_vel` 就能控制底盘，同时保留直通调速与在线调参接口。
- **让机器敢动起来**：默认超过 500 ms 收不到新指令会自动停车，遥测故障会进入故障态；仓库里还有一份从接线、标定到 RViz2 排障的完整中文手册。

<sub>项目源码与完整文档：[resheep/microros_mecanum_base](https://github.com/resheep/microros_mecanum_base)</sub>

## 最近在写 <sub>FROM THE BLOG</sub>

- <sub>`2026.09.08` · micro-ROS</sub>  
  **[ESP32S3使用micro_ros_arduino实现ROS2通信差速底盘控制](https://yujian.click/2026/09/08/ESP32S3%E4%BD%BF%E7%94%A8micro_ros_arduino%E5%AE%9E%E7%8E%B0ROS2%E9%80%9A%E4%BF%A1%E5%B7%AE%E9%80%9F%E5%BA%95%E7%9B%98%E6%8E%A7%E5%88%B6/)**  
  从开发环境、micro-ROS Agent 配置到第一个 Publisher / Subscriber，记录把 ESP32-S3 接进 ROS 2 的过程，并附上机器人控制器的使用手册。

- <sub>`2026.05.20` · 机械设计</sub>  
  **[舵机云台机械结构设计思路](https://yujian.click/2026/05/20/%E8%88%B5%E6%9C%BA%E4%BA%91%E5%8F%B0%E6%9C%BA%E6%A2%B0%E7%BB%93%E6%9E%84%E8%AE%BE%E8%AE%A1%E6%80%9D%E8%B7%AF/)**  
  层叠式、平行连杆式、中空轴式怎么选？拆解重心平衡、轴承间隙、舵机选型与线缆管理这些真正决定手感的细节。

- <sub>`2026.03.22` · ROS 2</sub>  
  **[ROS2 节点 话题 通信与服务基础](https://yujian.click/2026/03/22/ROS2-%E8%8A%82%E7%82%B9-%E8%AF%9D%E9%A2%98-%E9%80%9A%E4%BF%A1%E5%9F%BA%E7%A1%80/)**  
  从节点、话题、服务到 Action，配着能跑的 Python 示例，把 ROS 2 的通信基础一次理清。

<p align="center">
  <a href="https://yujian.click/archives/"><b>翻翻博客的全部文章 →</b></a>
</p>

---

<p align="center">
  <sub>世海浮沉，于屿得见本真归处。</sub><br>
  <sub>愿你今天写的代码，一次编译通过。</sub>
</p>
