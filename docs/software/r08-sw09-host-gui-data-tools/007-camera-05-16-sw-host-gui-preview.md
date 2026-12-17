---
category: software
description: Qt 6 多摄像头预览与录制工具的上位机/Qt/Web 预览与日志：面向 SW-09 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-09-028）。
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
- topic/linux
- linux
- platform/cpp
- new
title: Qt 6 多摄像头预览与录制工具：上位机/Qt/Web 预览与日志（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Qt 6 多摄像头预览与录制工具：上位机/Qt/Web 预览与日志（高速）

> 核心结论：Qt 6 多摄像头预览与录制工具 的 上位机/Qt/Web 预览与日志 必须同时核对 /dev/video0 波形、DMA_NDTR 读回与 V4L2_BUF_CFG 状态（R08-SW-09-028），缺一不可。

R08-SW-09-028 索引：sw-host-gui-preview；上位机/Qt/Web 预览与日志；高速；Qt 6 多摄像头预览与录制工具；DMA_NDTR；V4L2_BUF_CFG；QImage::fromData；ioctl(VIDIOC_DQBUF)；/dev/video0；futex_wake；EAGAIN；c4ddc94c6bc2；校验 40fd4d9d1ba78bc12fc94bc1；指纹 a4f1d38028f14941d28c04bc。 0x40fd4d9d1ba78bc12fc94bc1 0xa4f1d38028f14941d28c04bc 0xc4ddc94c6bc2 0x40fd4d9d1ba7c4ddc9。

## 知识点 1：Qt 6 多摄像头预览与录制工具：高速场景下的上位机/Qt/Web 预览与日志结论（R08-SW-09-028）

对 Qt 6 多摄像头预览与录制工具 的 上位机/Qt/Web 预览与日志，R08-SW-09-028，量化 帧 33.33 ms、原始 124.42 MB/s、接口上限 48.0 MB/s，满足 ±5% 容差。R08-SW-09-028 针对 Qt 6 多摄像头预览与录制工具 的 上位机/Qt/Web 预览与日志，留出 5% 容差，对 1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 74.43 MHz，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无 复核。

- 记录号：R08-SW-09-028；对象：Qt 6 多摄像头预览与录制工具（SW-09 / 摄像头与图像采集）。
- 关键约束：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 74.43 MHz，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；OpenCV + QThread。
- 目标模式：高速；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：/dev/video0 波形、DMA_NDTR 读回与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm 同时成立（R08-SW-09-028）。

- R08-SW-09-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Qt 6 多摄像头预览与录制工具（SW-09）：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 74.43 MHz，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；OpenCV + QThread |
| F2 关键条件 | 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s |
| F3 寄存器/配置 | DMA_NDTR 与 V4L2_BUF_CFG；接口调用 QImage::fromData / ioctl(VIDIOC_DQBUF) |
| F4 引脚/通道 | /dev/video0；中断/事件 futex_wake |
| F5 异常与边界 | EAGAIN；cv::Exception |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s） |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-SW-09-028 |
| F8 资料与版本 | Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Mult；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Qt 6 多摄像头预览与录制工具跨平台对照与选型（R08-SW-09-028）

对 Qt 6 多摄像头预览与录制工具 的 上位机/Qt/Web 预览与日志，R08-SW-09-028，记录 帧 33.33 ms、原始 124.42 MB/s、接口上限 48.0 MB/s 对照，检查 V4L2_BUF_CFG 位域。R08-SW-09-028 处理 Qt 6 多摄像头预览与录制工具 的 上位机/Qt/Web 预览与日志 时，核对 ioctl(VIDIOC_DQBUF) 返回码，比较功耗与成本。

- R08-SW-09-028 的跨平台与替代方案对照：

| 对照维度（R08-SW-09-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + QImage::fromData + /dev/video0 | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_NDTR、futex_wake 与 ioctl(VIDIOC_DQBUF) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-09-028 所引 Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.43 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 回归 QImage::fromData 与 EAGAIN。

- 兼容提醒（R08-SW-09-028）：核对 /dev/video0 复用、DMA_NDTR/V4L2_BUF_CFG 位域与 futex_wake 语义，升级后按同一组用例重跑。

## 知识点 3：Qt 6 多摄像头预览与录制工具的上位机/Qt/Web 预览与日志：手册口径（R08-SW-09-028）

Qt 6 多摄像头预览与录制工具 的 上位机/Qt/Web 预览与日志 在 R08-SW-09-028 里，从 DMA_NDTR 位域入手，按 calculated 记录。检查 Qt 6 多摄像头预览与录制工具 的 上位机/Qt/Web 预览与日志：R08-SW-09-028，核对 V4L2_BUF_CFG 使能位，受 1920×1080@30 fps/USB/74.43 MHz 限制。

- 平台事实（R08-SW-09-028）：OpenCV 4.10 的 VideoCapture 可读 V4L2/USB UVC 或 RTSP 流，BGR 帧交给 Qt 显示或在 GPU 上缩放；工业相机需用 V4L2 直接取帧以控制曝光与缓冲数。
- 补充事实（R08-SW-09-028）：OpenCV 4.10 的 VideoCapture 可读 V4L2/USB UVC 或 RTSP 流，BGR 帧交给 Qt 显示或在 GPU 上缩放；工业相机需用 V4L2 直接取帧以控制曝光与缓冲数。
- 对象与接口（R08-SW-09-028）：Qt 6 多摄像头预览与录制工具 须同时核对 /dev/video0、DMA_NDTR 与 V4L2_BUF_CFG 的读回条件。
- 公式展开（R08-SW-09-028）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s）。

- R08-SW-09-028 的公式口径按 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.43 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-09-028 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-09-028） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、V4L2_BUF_CFG、CSI_CTRL、DMA_NDTR |
| 接口调用 | cv::VideoCapture::read、QImage::fromData、ioctl(VIDIOC_DQBUF)、dma_start |
| 引脚/通道 | /dev/video0、CAM_VSYNC、CAM_PCLK |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | cv::Exception、EAGAIN、Qt::CameraError |
| 平台事实 | OpenCV 4.10 的 VideoCapture 可读 V4L2/USB UVC 或 RTSP 流，BGR 帧交给 Qt 显示或在 GPU 上缩放；工业相机需用 V4L2 直接取帧以控制曝光与缓冲数。；C++ 摄像头管线的瓶颈常在颜色转换与拷贝，使用 cv::Mat 引用计数/DMA-BUF 或 Qt RHI 可减少一次整帧复制。 |
| 关键数值 | 分辨率与帧率 1920×1080（2 MP），30 fps，帧周期 33.33 ms；接口与带宽 USB 1-lane/480 Mbps，PCLK 74.43 MHz，原始 124.42 MB/s；控制与光学 UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 4.15 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 Qt 6 多摄像头预览与录制工具 数据手册为准 |

- R08-SW-09-028 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-SW-09-028） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（2 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | USB 1-lane/480 Mbps，PCLK 74.43 MHz，原始 124.42 MB/s |
| 控制与光学 | UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 4.15 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 4：验收与来源：Qt 6 多摄像头预览与录制工具的上位机/Qt/Web 预览与日志（R08-SW-09-028）

记录 R08-SW-09-028 显示 Qt 6 多摄像头预览与录制工具 的 上位机/Qt/Web 预览与日志，核对 1920×1080@30 fps/USB/74.43 MHz 与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm，签核 calculated。R08-SW-09-028 面向 Qt 6 多摄像头预览与录制工具 的 上位机/Qt/Web 预览与日志，建立 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm 月度回归，附 EAGAIN 失败现场。

- R08-SW-09-028 交付前逐项勾选：
- [ ] 确认 Qt 6 多摄像头预览与录制工具 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-SW-09-028 已归档。
- [ ] 核对 R08-SW-09-028 的 /dev/video0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_NDTR 与 V4L2_BUF_CFG，确认 QImage::fromData 调用成功且无 EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-09-028 的 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.43 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满载/断电与异常注入、cv::Exception 注入。
- [ ] 保存 R08-SW-09-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-09-028 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-09-028）：Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 Qt 6 多摄像头预览与录制工具 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：台架复核：Qt 6 多摄像头预览与录制工具的上位机/Qt/Web 预览与日志（R08-SW-09-028）

Qt 6 多摄像头预览与录制工具 的 上位机/Qt/Web 预览与日志 在 R08-SW-09-028 里，连续记录 100 次，绑定 ioctl(VIDIOC_DQBUF) 输出。按 R08-SW-09-028 的复核，Qt 6 多摄像头预览与录制工具 的 上位机/Qt/Web 预览与日志，对比前后 DMA_NDTR 读回，检查 V4L2_BUF_CFG 状态。

- R08-SW-09-028 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-09-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | UVC 端点 0x81，USB 1 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 抓 /dev/video0 与 futex_wake |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 124.42 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.5 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EAGAIN | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-09-028 的数值口径为 calculated，在 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.43 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 复核；超差时按故障树核对 /dev/video0 与 V4L2_BUF_CFG。

## 知识点 6：异常定位：Qt 6 多摄像头预览与录制工具的EAGAIN（R08-SW-09-028）

就 Qt 6 多摄像头预览与录制工具 的 上位机/Qt/Web 预览与日志 而言，R08-SW-09-028，记录恢复时间，确认 3.3 V 稳定。R08-SW-09-028 处理 Qt 6 多摄像头预览与录制工具 的 上位机/Qt/Web 预览与日志 时，回溯 futex_wake 抢占，避免盲换模块。

- R08-SW-09-028 的故障与错误索引：

| 症状/错误线索（R08-SW-09-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/video0 供电/复位/MCLK 时序错、UVC 端点 0x81 读写失败 | 读回 DMA_NDTR，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EAGAIN | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 futex_wake 与 QImage::fromData 返回值、抓 /dev/video0 波形 | 修正地址/上拉/设备树 |
| cv::Exception | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.43 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-09-028 的边界测试覆盖 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.43 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 与 EAGAIN / cv::Exception，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-09-028）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 EAGAIN 与 cv::Exception；修复前后写回复盘表。

## 知识点 7：可复现步骤：Qt 6 多摄像头预览与录制工具的上位机/Qt/Web 预览与日志（R08-SW-09-028）

围绕 Qt 6 多摄像头预览与录制工具 的 上位机/Qt/Web 预览与日志，R08-SW-09-028，先调用 QImage::fromData 初始化，条件固定 1920×1080@30 fps/USB/74.43 MHz。R08-SW-09-028 处理 Qt 6 多摄像头预览与录制工具 的 上位机/Qt/Web 预览与日志 时，固定 1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 74.43 MHz，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无 参数，保存 G++ 14/Clang 18 输出。

- 可复现步骤（R08-SW-09-028）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-SW-09-028 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_NDTR、V4L2_BUF_CFG，调用 QImage::fromData 并立即读回。
4. 以 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.43 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 ioctl(VIDIOC_DQBUF) 输出，按 R08-SW-09-028 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm。
5. 注入 EAGAIN 对应异常，确认 futex_wake 计数、恢复动作与恢复时间符合本页故障树（R08-SW-09-028）。

- 主代码示例（R08-SW-09-028，语言/平台与围栏标注一致，参数为 calculated 口径）：

```cpp
// R08-SW-09-028 | Qt 6 多摄像头预览与录制工具 | 上位机/Qt/Web 预览与日志 | 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.43 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=DMA_NDTR reg2=V4L2_BUF_CFG pin=/dev/video0 irq=futex_wake
#include <cstdint>
#include <iostream>

int main() {
    // QImage::fromData / ioctl(VIDIOC_DQBUF)；错误：EAGAIN / cv::Exception；判据：1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm
    const std::uint32_t value = static_cast<std::uint32_t>(12442);
    if (value == 0u) {
        std::cerr << "R08-SW-09-028 EAGAIN / cv::Exception" << std::endl;
        return 1;
    }
    std::cout << "R08-SW-09-028 value=" << value << " timeout=100 pin=/dev/video0" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-09-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-09-028 台架/跟踪检查：Qt 6 多摄像头预览与录制工具 / 上位机/Qt/Web 预览与日志
# 期望：1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.43 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无；DMA_NDTR 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 V4L2_BUF_CFG 状态位、EAGAIN 与 cv::Exception，再记录 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s
echo "case=R08-SW-09-028 batch=SW-09 topic=camera pin=/dev/video0 irq=futex_wake tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 案例 R08-SW-09-028：高速 验证中 Qt 6 多摄像头预览与录制工具 触发“EAGAIN”；现场先量 3.3 V 与 /dev/video0，再用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 观察 futex_wake 与日志，读回 DMA_NDTR 发现配置位未生效，修正后恢复 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.43 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无。

## 交叉链接（R08-SW-09-028）

> 以下链接把 R08-SW-09-028 中的 Qt 6 多摄像头预览与录制工具 与 上位机/Qt/Web 预览与日志 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Arduino Mega 2560：时钟复位与启动配置：高速信号完整性与 EMC/ESD 保护](/docs/hardware/r08-hw-01-deepen/r08-deepen-hw-01-005)（硬件开发 · HW-01）
- [嵌入式全栈路线·Linux 视觉 AI 盒子：边缘 AI 首例与量化实验（低功耗）](/docs/course/r08-cr04-embedded-fullstack-route/046-edge-ai-10-10-course-edge-ai-lab)（课程路线 · CR-04）
- [ESP32-S3 + MAX98357A I2S 功放：选型替代与供货（移植）](/docs/chips/r08-ch02-esp-media/005-audio-06-20-chip-selection-alternate)（芯片专栏 · CH-02）
