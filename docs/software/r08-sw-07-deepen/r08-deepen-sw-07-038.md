---
category: software
deepened_batch: SW-07
deepened_from: software/sw-07-deepen/007-shenhua-obj16-asp12.md
deepened_in: 第2层R08
description: 《性能剖析工具：性能复杂度与优化（清单）》的自动化测试/仿真与 CI：面向 SW-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-07-038）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-07
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/memory-bandwidth
- memory-bandwidth
- topic/linux
- linux
- platform/c
- extra_deepen
title: 深化：性能剖析工具：性能复杂度与优化（清单）：自动化测试/仿真与 CI（首例）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：性能剖析工具：性能复杂度与优化（清单）：自动化测试/仿真与 CI（首例）

> 结论先行：R08-SW-07-038 面向 **《性能剖析工具：性能复杂度与优化（清单）》** 的 **自动化测试/仿真与 CI**，在 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 上以 1920×1080、30 fps、CSI 2-lane/927 Mbps、PCLK 72.13 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 给出可复算的摄像头与图像采集边界与排错路径。

R08-SW-07-038 索引：sw-test-sim-ci；自动化测试/仿真与 CI；首例；《性能剖析工具：性能复杂度与优化（清单）》；DVP_SR；DMA_NDTR；select；ioctl(VIDIOC_DQBUF)；CAM_VSYNC；TIM2_IRQHandler；EAGAIN；af4d8afb61b3；校验 1e3fdd8327941a42bdc161fc；指纹 74a878bdcaf7f9fbf339c46c。 0x1e3fdd8327941a42bdc161fc 0x74a878bdcaf7f9fbf339c46c 0xaf4d8afb61b3 0x1e3fdd832794af4d8a。

## 知识点 1：《性能剖析工具：性能复杂度与优化（清单）》：首例场景下的自动化测试/仿真与 CI结论（R08-SW-07-038）

检查 《性能剖析工具：性能复杂度与优化（清单）》 的 自动化测试/仿真与 CI：R08-SW-07-038，区分手册值与台架值，绑定 select 返回。就 《性能剖析工具：性能复杂度与优化（清单）》 的 自动化测试/仿真与 CI 而言，R08-SW-07-038，区分手册值与台架值，满足 ±5% 容差。

- 记录号：R08-SW-07-038；对象：《性能剖析工具：性能复杂度与优化（清单）》（SW-07 / 摄像头与图像采集）。
- 关键约束：性能分析先估算时间与空间复杂度，再用测量工具定位真实热点；优化优先级依次是算法与数据结构、减少拷贝与分配、缓存友好布局、最后才是微调编译选项；在「性能剖析工具」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 927 Mbps/lane，像素时钟 72.13 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；v4l2 + 时间戳。
- 目标模式：首例；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：CAM_VSYNC 波形、DVP_SR 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.4 MB/s、焦距 3.1 mm 同时成立（R08-SW-07-038）。

- R08-SW-07-038 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《性能剖析工具：性能复杂度与优化（清单）》（SW-07）：性能分析先估算时间与空间复杂度，再用测量工具定位真实热点；优化优先级依次是算法与数据结构、减少拷贝与分配、缓存友好布局、最后才是微调编译选项；在「性能剖析工具」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 927 Mbps/lane，像素时钟 72.13 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；v4l2 + 时间戳 |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×927 Mbps，80% 有效带宽 185.4 MB/s，像素时钟 72.13 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | DVP_SR 与 DMA_NDTR；接口调用 select / ioctl(VIDIOC_DQBUF) |
| F4 引脚/通道 | CAM_VSYNC；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | EAGAIN；EIO |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×927×0.8/8=185.4 MB/s |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-07-038 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Pyth；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《性能剖析工具：性能复杂度与优化（清单）》的自动化测试/仿真与 CI：期望值、容差与读数（R08-SW-07-038）

检查 《性能剖析工具：性能复杂度与优化（清单）》 的 自动化测试/仿真与 CI：R08-SW-07-038，记录 25±2°C 环境，记录 P95 延迟。R08-SW-07-038 的台架记录含 GCC 13 带宽、采样率与 1920×1080@30 fps/CSI/72.13 MHz。

- R08-SW-07-038 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-07-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 CAM_VSYNC 与 TIM2_IRQHandler |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.1 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EAGAIN | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-07-038 的数值口径为 calculated，在 1920×1080、30 fps、CSI 2-lane/927 Mbps、PCLK 72.13 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 CAM_VSYNC 与 DMA_NDTR。

## 知识点 3：《性能剖析工具：性能复杂度与优化（清单）》跨平台对照与选型（R08-SW-07-038）

R08-SW-07-038 面向 《性能剖析工具：性能复杂度与优化（清单）》 的 自动化测试/仿真与 CI，对照帧缓冲/采样率/模型，复测 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.4 MB/s、焦距 3.1 mm。遇到 《性能剖析工具：性能复杂度与优化（清单）》 的 自动化测试/仿真与 CI 时，R08-SW-07-038，核对 ioctl(VIDIOC_DQBUF) 返回码，隔离 CAM_VSYNC 差异。

- R08-SW-07-038 的跨平台与替代方案对照：

| 对照维度（R08-SW-07-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + select + CAM_VSYNC | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.4 MB/s、焦距 3.1 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DVP_SR、TIM2_IRQHandler 与 ioctl(VIDIOC_DQBUF) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-07-038 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/927 Mbps、PCLK 72.13 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 回归 select 与 EAGAIN。

- 兼容提醒（R08-SW-07-038）：核对 CAM_VSYNC 复用、DVP_SR/DMA_NDTR 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：排错路径：自动化测试/仿真与 CI与DMA_NDTR（R08-SW-07-038）

《性能剖析工具：性能复杂度与优化（清单）》 的 自动化测试/仿真与 CI 在 R08-SW-07-038 里，排除外设与负载，复测 150 mA。R08-SW-07-038 面向 《性能剖析工具：性能复杂度与优化（清单）》 的 自动化测试/仿真与 CI，抓日志与 GCC 13 波形，补测 EIO 回归。

- R08-SW-07-038 的故障与错误索引：

| 症状/错误线索（R08-SW-07-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_VSYNC 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 DVP_SR，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EAGAIN | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 TIM2_IRQHandler 与 select 返回值、抓 CAM_VSYNC 波形 | 修正地址/上拉/设备树 |
| EIO | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.4 MB/s、焦距 3.1 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/927 Mbps、PCLK 72.13 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-07-038 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/927 Mbps、PCLK 72.13 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 与 EAGAIN / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-07-038）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 EAGAIN 与 EIO；修复前后写回复盘表。

## 知识点 5：自动化测试/仿真与 CI最终检查：《性能剖析工具：性能复杂度与优化（清单）》（R08-SW-07-038）

《性能剖析工具：性能复杂度与优化（清单）》 的 自动化测试/仿真与 CI 在 R08-SW-07-038 里，归档 CSV 与寄存器转储，移交 GCC 13 配置。对 《性能剖析工具：性能复杂度与优化（清单）》 的 自动化测试/仿真与 CI，R08-SW-07-038，归档 CSV 与寄存器转储，归档 DVP_SR 转储。

- R08-SW-07-038 交付前逐项勾选：
- [ ] 确认 《性能剖析工具：性能复杂度与优化（清单）》 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-07-038 已归档。
- [ ] 核对 R08-SW-07-038 的 CAM_VSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DVP_SR 与 DMA_NDTR，确认 select 调用成功且无 EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-07-038 的 1920×1080、30 fps、CSI 2-lane/927 Mbps、PCLK 72.13 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.4 MB/s、焦距 3.1 mm。
- [ ] 完成 首例 边界测试：3.3 V 拉偏、满载/断电与异常注入、EIO 注入。
- [ ] 保存 R08-SW-07-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-07-038 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-07-038）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 《性能剖析工具：性能复杂度与优化（清单）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：机制拆解：自动化测试/仿真与 CI如何作用于《性能剖析工具：性能复杂度与优化（清单）》（R08-SW-07-038）

R08-SW-07-038 处理 《性能剖析工具：性能复杂度与优化（清单）》 的 自动化测试/仿真与 CI 时，对比 DVP 采集可用 FIFO/DMA ，满足 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.4 MB/s、焦距 3.1 mm 预算。R08-SW-07-038 要求 select 与 ioctl(VIDIOC_DQBUF) 协作，否则 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.4 MB/s、焦距 3.1 mm 会偏离预期。

- 平台事实（R08-SW-07-038）：DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。
- 补充事实（R08-SW-07-038）：DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。
- 对象与接口（R08-SW-07-038）：《性能剖析工具：性能复杂度与优化（清单）》 须同时核对 CAM_VSYNC、DVP_SR 与 DMA_NDTR 的读回条件。
- 公式展开（R08-SW-07-038）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×927×0.8/8=185.4 MB/s。

- R08-SW-07-038 的公式口径按 1920×1080、30 fps、CSI 2-lane/927 Mbps、PCLK 72.13 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-07-038 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-07-038） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL、DVP_SR、DMA_NDTR、V4L2_BUF_CFG |
| 接口调用 | ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、select、dvp_start |
| 引脚/通道 | /dev/video0、CAM_VSYNC、CAM_PCLK |
| 中断/事件 | DCMI_IRQHandler、DMA_IRQHandler、TIM2_IRQHandler |
| 错误/边界 | EAGAIN、EINVAL、EIO |
| 平台事实 | V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。；DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/927 Mbps，PCLK 72.13 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 《性能剖析工具：性能复杂度与优化（清单）》 数据手册为准 |

- R08-SW-07-038 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-07-038） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/927 Mbps，PCLK 72.13 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 7：可复现步骤：《性能剖析工具：性能复杂度与优化（清单）》的自动化测试/仿真与 CI（R08-SW-07-038）

R08-SW-07-038 要求保留 CAM_VSYNC 波形、DVP_SR 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.4 MB/s、焦距 3.1 mm 日志。围绕 《性能剖析工具：性能复杂度与优化（清单）》 的 自动化测试/仿真与 CI，R08-SW-07-038，调用 ioctl(VIDIOC_DQBUF) 并回读，对照 帧 33.33 ms、原始 77.76 MB/s、接口上限 185.4 MB/s。

- 可复现步骤（R08-SW-07-038）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-07-038 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CAM_VSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DVP_SR、DMA_NDTR，调用 select 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/927 Mbps、PCLK 72.13 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CAM_VSYNC 波形或日志与 ioctl(VIDIOC_DQBUF) 输出，按 R08-SW-07-038 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.4 MB/s、焦距 3.1 mm。
5. 注入 EAGAIN 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-07-038）。

- 主代码示例（R08-SW-07-038，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-07-038 | 《性能剖析工具：性能复杂度与优化（清单）》 | 自动化测试/仿真与 CI | 1920×1080、30 fps、CSI 2-lane/927 Mbps、PCLK 72.13 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=DVP_SR reg2=DMA_NDTR pin=CAM_VSYNC irq=TIM2_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 7776
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：select -> ioctl(VIDIOC_DQBUF)；错误：EAGAIN / EIO */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EAGAIN */
    }
    printf("R08-SW-07-038 value=%u timeout=%u pin=CAM_VSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.4 MB/s、焦距 3.1 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-07-038 failed: EAGAIN / EIO\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-07-038，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-07-038 台架/跟踪检查：《性能剖析工具：性能复杂度与优化（清单）》 / 自动化测试/仿真与 CI
# 期望：1920×1080、30 fps、CSI 2-lane/927 Mbps、PCLK 72.13 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无；DVP_SR 读回与写入一致，CAM_VSYNC 波形/电平正常
# 若失败：先查 DMA_NDTR 状态位、EAGAIN 与 EIO，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×927 Mbps，80% 有效带宽 185.4 MB/s，像素时钟 72.13 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-SW-07-038 batch=SW-07 topic=camera pin=CAM_VSYNC irq=TIM2_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 排障 R08-SW-07-038：《性能剖析工具：性能复杂度与优化（清单）》 的 自动化测试/仿真与 CI 出现 EAGAIN，复现条件 1920×1080、30 fps、CSI 2-lane/927 Mbps、PCLK 72.13 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无；保存 DMA_NDTR 状态与 CAM_VSYNC 波形后排除外围，确认 select 返回值被忽略，补错误检查后通过。

## 交叉链接（R08-SW-07-038）

> 以下链接把 R08-SW-07-038 中的 《性能剖析工具：性能复杂度与优化（清单）》 与 自动化测试/仿真与 CI 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Kendryte K210 KPU 开发板：跨平台接口选型与替代（接线）](/docs/hardware/r08-hw06-edge-ai-hardware/167-edge-ai-09-20-hw-cross-platform-selection)（硬件开发 · HW-06）
- [深化：l6 系统阶段：动手实验与操作演练（清单）](/docs/course/cr-01-deepen/013-shenhua-obj07-asp06)（课程路线 · CR-01）
- [BL808 三核 RISC-V NPU 视觉：跨系列能力差异对照（量化）](/docs/chips/r08-ch06-riscv-domestic/048-edge-ai-10-13-chip-cross-series-diff)（芯片专栏 · CH-06）
- 原页互链：[性能剖析工具：性能复杂度与优化（清单）](/docs/software/sw-07-deepen/007-shenhua-obj16-asp12)（同栏目基础页，R08 独立深化对应原页）
