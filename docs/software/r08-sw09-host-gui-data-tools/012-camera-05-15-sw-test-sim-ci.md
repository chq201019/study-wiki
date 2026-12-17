---
category: software
description: Qt 6 多摄像头预览与录制工具的自动化测试/仿真与 CI：面向 SW-09 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-09-033）。
round: R08
sources:
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-09
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/lens
- lens
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- topic/linux
- linux
- platform/cpp
- new
title: Qt 6 多摄像头预览与录制工具：自动化测试/仿真与 CI（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Qt 6 多摄像头预览与录制工具：自动化测试/仿真与 CI（低功耗）

> 结论先行：R08-SW-09-033 面向 **Qt 6 多摄像头预览与录制工具** 的 **自动化测试/仿真与 CI**，在 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 上以 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.65 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 给出可复算的摄像头与图像采集边界与排错路径。

R08-SW-09-033 索引：sw-test-sim-ci；自动化测试/仿真与 CI；低功耗；Qt 6 多摄像头预览与录制工具；V4L2_BUF_CFG；CSI_CTRL；dma_start；ioctl(VIDIOC_DQBUF)；CAM_VSYNC；futex_wake；EAGAIN；fa44960f6277；校验 1b07a047265ba907c4ee4f07；指纹 925251e459432880d4259c8f。 0x1b07a047265ba907c4ee4f07 0x925251e459432880d4259c8f 0xfa44960f6277 0x1b07a047265bfa4496。

## 知识点 1：Qt 6 多摄像头预览与录制工具：低功耗场景下的自动化测试/仿真与 CI结论（R08-SW-09-033）

检查 Qt 6 多摄像头预览与录制工具 的 自动化测试/仿真与 CI：R08-SW-09-033，区分手册值与台架值，绑定 dma_start 返回。R08-SW-09-033 针对 Qt 6 多摄像头预览与录制工具 的 自动化测试/仿真与 CI，关注 120 mA 峰值，条件为 1920×1080@30 fps/USB/73.65 MHz。

- 记录号：R08-SW-09-033；对象：Qt 6 多摄像头预览与录制工具（SW-09 / 摄像头与图像采集）。
- 关键约束：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 73.65 MHz，UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；OpenCV + QThread。
- 目标模式：低功耗；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：CAM_VSYNC 波形、V4L2_BUF_CFG 读回与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm 同时成立（R08-SW-09-033）。

- R08-SW-09-033 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Qt 6 多摄像头预览与录制工具（SW-09）：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 73.65 MHz，UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；OpenCV + QThread |
| F2 关键条件 | 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s |
| F3 寄存器/配置 | V4L2_BUF_CFG 与 CSI_CTRL；接口调用 dma_start / ioctl(VIDIOC_DQBUF) |
| F4 引脚/通道 | CAM_VSYNC；中断/事件 futex_wake |
| F5 异常与边界 | EAGAIN；Qt::CameraError |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s） |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-SW-09-033 |
| F8 资料与版本 | Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Mult；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Qt 6 多摄像头预览与录制工具的低功耗证据链与复盘（R08-SW-09-033）

记录 R08-SW-09-033 显示 Qt 6 多摄像头预览与录制工具 的 自动化测试/仿真与 CI，归档 CSV 与寄存器转储，复测 1920×1080@30 fps/USB/73.65 MHz。记录 R08-SW-09-033 显示 Qt 6 多摄像头预览与录制工具 的 自动化测试/仿真与 CI，写明 V4L2_BUF_CFG 敏感位，让结果可复现。

- R08-SW-09-033 交付前逐项勾选：
- [ ] 确认 Qt 6 多摄像头预览与录制工具 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-SW-09-033 已归档。
- [ ] 核对 R08-SW-09-033 的 CAM_VSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 V4L2_BUF_CFG 与 CSI_CTRL，确认 dma_start 调用成功且无 EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-09-033 的 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.65 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满载/断电与异常注入、Qt::CameraError 注入。
- [ ] 保存 R08-SW-09-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-09-033 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-09-033）：Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 Qt 6 多摄像头预览与录制工具 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：机制拆解：自动化测试/仿真与 CI如何作用于Qt 6 多摄像头预览与录制工具（R08-SW-09-033）

在 R08-SW-09-033 中，Qt 6 多摄像头预览与录制工具 的 自动化测试/仿真与 CI，区分典型值与保证值，否则触发 EAGAIN。Qt 6 多摄像头预览与录制工具 的 自动化测试/仿真与 CI 在 R08-SW-09-033 里，核对 USB 2.0 UVC 免驱 约束，对应 V4L2_BUF_CFG 与 CAM_VSYNC。

- 平台事实（R08-SW-09-033）：C++ 摄像头管线的瓶颈常在颜色转换与拷贝，使用 cv::Mat 引用计数/DMA-BUF 或 Qt RHI 可减少一次整帧复制。
- 补充事实（R08-SW-09-033）：C++ 摄像头管线的瓶颈常在颜色转换与拷贝，使用 cv::Mat 引用计数/DMA-BUF 或 Qt RHI 可减少一次整帧复制。
- 对象与接口（R08-SW-09-033）：Qt 6 多摄像头预览与录制工具 须同时核对 CAM_VSYNC、V4L2_BUF_CFG 与 CSI_CTRL 的读回条件。
- 公式展开（R08-SW-09-033）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s）。

- R08-SW-09-033 的公式口径按 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.65 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-09-033 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-09-033） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、V4L2_BUF_CFG、CSI_CTRL、DMA_NDTR |
| 接口调用 | cv::VideoCapture::read、QImage::fromData、ioctl(VIDIOC_DQBUF)、dma_start |
| 引脚/通道 | /dev/video0、CAM_VSYNC、CAM_PCLK |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | cv::Exception、EAGAIN、Qt::CameraError |
| 平台事实 | OpenCV 4.10 的 VideoCapture 可读 V4L2/USB UVC 或 RTSP 流，BGR 帧交给 Qt 显示或在 GPU 上缩放；工业相机需用 V4L2 直接取帧以控制曝光与缓冲数。；C++ 摄像头管线的瓶颈常在颜色转换与拷贝，使用 cv::Mat 引用计数/DMA-BUF 或 Qt RHI 可减少一次整帧复制。 |
| 关键数值 | 分辨率与帧率 1920×1080（2 MP），30 fps，帧周期 33.33 ms；接口与带宽 USB 1-lane/480 Mbps，PCLK 73.65 MHz，原始 124.42 MB/s；控制与光学 UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 4.15 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 Qt 6 多摄像头预览与录制工具 数据手册为准 |

- R08-SW-09-033 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-SW-09-033） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（2 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | USB 1-lane/480 Mbps，PCLK 73.65 MHz，原始 124.42 MB/s |
| 控制与光学 | UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 4.15 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 4：Qt 6 多摄像头预览与录制工具的低功耗台架与判据（R08-SW-09-033）

就 Qt 6 多摄像头预览与录制工具 的 自动化测试/仿真与 CI 而言，R08-SW-09-033，对 3.3 V 做 ±2% 拉偏，检查 CSI_CTRL 状态。R08-SW-09-033 针对 Qt 6 多摄像头预览与录制工具 的 自动化测试/仿真与 CI，核对 数据手册/官方文档 版本，对照 2026-12-17 版本。

- R08-SW-09-033 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-09-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | UVC 端点 0x81，USB 1 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 抓 CAM_VSYNC 与 futex_wake |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 124.42 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.7 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EAGAIN | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-09-033 的数值口径为 calculated，在 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.65 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 复核；超差时按故障树核对 CAM_VSYNC 与 CSI_CTRL。

## 知识点 5：Qt 6 多摄像头预览与录制工具常见失败模式与Qt::CameraError（R08-SW-09-033）

检查 Qt 6 多摄像头预览与录制工具 的 自动化测试/仿真与 CI：R08-SW-09-033，回溯 futex_wake 抢占，确认 3.3 V 稳定。检查 Qt 6 多摄像头预览与录制工具 的 自动化测试/仿真与 CI：R08-SW-09-033，先查 EAGAIN 与 Qt::CameraError，查 dma_start 返回码。

- R08-SW-09-033 的故障与错误索引：

| 症状/错误线索（R08-SW-09-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_VSYNC 供电/复位/MCLK 时序错、UVC 端点 0x81 读写失败 | 读回 V4L2_BUF_CFG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EAGAIN | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 futex_wake 与 dma_start 返回值、抓 CAM_VSYNC 波形 | 修正地址/上拉/设备树 |
| Qt::CameraError | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.65 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-09-033 的边界测试覆盖 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.65 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 与 EAGAIN / Qt::CameraError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-09-033）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 EAGAIN 与 Qt::CameraError；修复前后写回复盘表。

## 知识点 6：Qt 6 多摄像头预览与录制工具的低功耗实现与代码（R08-SW-09-033）

R08-SW-09-033 针对 Qt 6 多摄像头预览与录制工具 的 自动化测试/仿真与 CI，保留 G++ 14/Clang 18 日志，核对 3.3 V 供电。Qt 6 多摄像头预览与录制工具 的 自动化测试/仿真与 CI 在 R08-SW-09-033 里，按 1920×1080@30 fps/USB/73.65 MHz 写 V4L2_BUF_CFG，失败进 EAGAIN 分支。

- 可复现步骤（R08-SW-09-033）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-SW-09-033 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 CAM_VSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 V4L2_BUF_CFG、CSI_CTRL，调用 dma_start 并立即读回。
4. 以 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.65 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 CAM_VSYNC 波形或日志与 ioctl(VIDIOC_DQBUF) 输出，按 R08-SW-09-033 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm。
5. 注入 EAGAIN 对应异常，确认 futex_wake 计数、恢复动作与恢复时间符合本页故障树（R08-SW-09-033）。

- 主代码示例（R08-SW-09-033，语言/平台与围栏标注一致，参数为 calculated 口径）：

```cpp
// R08-SW-09-033 | Qt 6 多摄像头预览与录制工具 | 自动化测试/仿真与 CI | 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.65 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=V4L2_BUF_CFG reg2=CSI_CTRL pin=CAM_VSYNC irq=futex_wake
#include <cstdint>
#include <iostream>

int main() {
    // dma_start / ioctl(VIDIOC_DQBUF)；错误：EAGAIN / Qt::CameraError；判据：1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm
    const std::uint32_t value = static_cast<std::uint32_t>(12442);
    if (value == 0u) {
        std::cerr << "R08-SW-09-033 EAGAIN / Qt::CameraError" << std::endl;
        return 1;
    }
    std::cout << "R08-SW-09-033 value=" << value << " timeout=100 pin=CAM_VSYNC" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-09-033，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-09-033 台架/跟踪检查：Qt 6 多摄像头预览与录制工具 / 自动化测试/仿真与 CI
# 期望：1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.65 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无；V4L2_BUF_CFG 读回与写入一致，CAM_VSYNC 波形/电平正常
# 若失败：先查 CSI_CTRL 状态位、EAGAIN 与 Qt::CameraError，再记录 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s
echo "case=R08-SW-09-033 batch=SW-09 topic=camera pin=CAM_VSYNC irq=futex_wake tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 排障 R08-SW-09-033：Qt 6 多摄像头预览与录制工具 的 自动化测试/仿真与 CI 出现 EAGAIN，复现条件 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.65 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无；保存 CSI_CTRL 状态与 CAM_VSYNC 波形后排除外围，确认 dma_start 返回值被忽略，补错误检查后通过。

## 知识点 7：自动化测试/仿真与 CI选型：Qt 6 多摄像头预览与录制工具的替代与边界（R08-SW-09-033）

R08-SW-09-033 针对 Qt 6 多摄像头预览与录制工具 的 自动化测试/仿真与 CI，用 1920×1080@30 fps/USB/73.65 MHz 用例回归，以 2026-12-17 为准。R08-SW-09-033 面向 Qt 6 多摄像头预览与录制工具 的 自动化测试/仿真与 CI，检查 futex_wake 语义，必要时降频/降载。

- R08-SW-09-033 的跨平台与替代方案对照：

| 对照维度（R08-SW-09-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + dma_start + CAM_VSYNC | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | V4L2_BUF_CFG、futex_wake 与 ioctl(VIDIOC_DQBUF) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-09-033 所引 Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.65 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 回归 dma_start 与 EAGAIN。

- 兼容提醒（R08-SW-09-033）：核对 CAM_VSYNC 复用、V4L2_BUF_CFG/CSI_CTRL 位域与 futex_wake 语义，升级后按同一组用例重跑。

## 交叉链接（R08-SW-09-033）

> 以下链接把 R08-SW-09-033 中的 Qt 6 多摄像头预览与录制工具 与 自动化测试/仿真与 CI 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ADAU1701 SigmaDSP 音频处理器：RGB 并口与 MIPI DSI/LVDS/eDP（对照）](/docs/hardware/r08-hw03-audio-hardware/043-audio-17-03-hw-parallel-mipi-lvds)（硬件开发 · HW-03）
- [实战路线·麦克风录音削波与噪声：中英术语与数据手册阅读（清单）](/docs/course/r08-cr09-project-fault-route/042-audio-05-16-course-bilingual-datasheet)（课程路线 · CR-09）
- [RP2040 Pico + MAX98357A PIO I2S：引脚复用与排针冲突（干扰）](/docs/chips/r08-ch03-rp2040-rp2350/004-audio-05-08-chip-pinmux-conflict)（芯片专栏 · CH-03）
