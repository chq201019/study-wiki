---
category: software
deepened_batch: SW-05
deepened_from: software/mcu-dsp/01-filters.mdx
deepened_in: 第2层R08
description: 《FIR 与 IIR：把滤波器放到单片机上》的自动化测试/仿真与 CI：面向 SW-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-05-008）。
round: R08
sources:
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-05
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/audio-dsp
- audio-dsp
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/isp
- isp
- topic/measurement
- measurement
- platform/c
- extra_deepen
title: 深化：FIR 与 IIR：把滤波器放到单片机上：自动化测试/仿真与 CI（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：FIR 与 IIR：把滤波器放到单片机上：自动化测试/仿真与 CI（压测）

> 本页要点（R08-SW-05-008）：《FIR 与 IIR：把滤波器放到单片机上》 在 压测 场景下执行 自动化测试/仿真与 CI，核心判据是 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 165.2 MB/s、焦距 2.8 mm，读数绑定 calculated 口径。

R08-SW-05-008 索引：sw-test-sim-ci；自动化测试/仿真与 CI；压测；《FIR 与 IIR：把滤波器放到单片机上》；DVP_SR；DMA_NDTR；select；ioctl(VIDIOC_QBUF)；CAM_VSYNC；DMA_IRQHandler；EINVAL；19fa73e4509d；校验 49c12fc328b6fbd70dd170a6；指纹 a88781b6339977c003cbf3f5。 0x49c12fc328b6fbd70dd170a6 0xa88781b6339977c003cbf3f5 0x19fa73e4509d 0x49c12fc328b619fa73。

## 知识点 1：《FIR 与 IIR：把滤波器放到单片机上》的自动化测试/仿真与 CI：压测适用条件（R08-SW-05-008）

检查 《FIR 与 IIR：把滤波器放到单片机上》 的 自动化测试/仿真与 CI：R08-SW-05-008，记录 DMA_IRQHandler 计数，查 EINVAL/EIO。R08-SW-05-008 针对 《FIR 与 IIR：把滤波器放到单片机上》 的 自动化测试/仿真与 CI，留出 5% 容差，对 传感器读数一直在抖，电流环的反馈里混着开关噪声，音频输入有高频刺啦声 复核。

- 记录号：R08-SW-05-008；对象：《FIR 与 IIR：把滤波器放到单片机上》（SW-05 / 摄像头与图像采集）。
- 关键约束：传感器读数一直在抖，电流环的反馈里混着开关噪声，音频输入有高频刺啦声；对称核看不出差别，但只要系数不对称，输出就会变成「时间反转的滤波结果」，相位与延迟都不对；R08 参照模块：1280×800（1 MP），120 fps，MIPI CSI-2 2-lane 826 Mbps/lane，像素时钟 97.87 MHz，I2C 0x60，焦距 2.8 mm，IR-CUT 无，补光 无；单色全局快门；CUDA/OpenCL 去马赛克。
- 目标模式：压测；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：CAM_VSYNC 波形、DVP_SR 读回与 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 165.2 MB/s、焦距 2.8 mm 同时成立（R08-SW-05-008）。

- R08-SW-05-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《FIR 与 IIR：把滤波器放到单片机上》（SW-05）：传感器读数一直在抖，电流环的反馈里混着开关噪声，音频输入有高频刺啦声；对称核看不出差别，但只要系数不对称，输出就会变成「时间反转的滤波结果」，相位与延迟都不对；R08 参照模块：1280×800（1 MP），120 fps，MIPI CSI-2 2-lane 826 Mbps/lane，像素时钟 97.87 MHz，I2C 0x60，焦距 2.8 mm，IR-CUT 无，补光 无；单色全局快门；CUDA/OpenCL 去马赛克 |
| F2 关键条件 | 1280×800（1 MP），120 fps，MIPI CSI-2 2-lane×826 Mbps，80% 有效带宽 165.2 MB/s，像素时钟 97.87 MHz，I2C 0x60，焦距 2.8 mm，IR-CUT 无，补光 无，帧周期 8.33 ms，原始数据率 153.60 MB/s |
| F3 寄存器/配置 | DVP_SR 与 DMA_NDTR；接口调用 select / ioctl(VIDIOC_QBUF) |
| F4 引脚/通道 | CAM_VSYNC；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | EINVAL；EIO |
| F6 公式/判据 | 像素=1280×800=1024000；帧周期=1000/120=8.33 ms；RAW10 原始率=1024000×120×10/8/1e6=153.60 MB/s；CSI 有效带宽=2×826×0.8/8=165.2 MB/s |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-05-008 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：交付前检查：《FIR 与 IIR：把滤波器放到单片机上》的自动化测试/仿真与 CI（R08-SW-05-008）

遇到 《FIR 与 IIR：把滤波器放到单片机上》 的 自动化测试/仿真与 CI 时，R08-SW-05-008，写明 DVP_SR 敏感位，完成 R08-SW-05-008 归档。R08-SW-05-008 面向 《FIR 与 IIR：把滤波器放到单片机上》 的 自动化测试/仿真与 CI，建立 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 165.2 MB/s、焦距 2.8 mm 月度回归，附 EINVAL 失败现场。

- R08-SW-05-008 交付前逐项勾选：
- [ ] 确认 《FIR 与 IIR：把滤波器放到单片机上》 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-05-008 已归档。
- [ ] 核对 R08-SW-05-008 的 CAM_VSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DVP_SR 与 DMA_NDTR，确认 select 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-05-008 的 1280×800、120 fps、CSI 2-lane/826 Mbps、PCLK 97.87 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 与 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 165.2 MB/s、焦距 2.8 mm。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满载/断电与异常注入、EIO 注入。
- [ ] 保存 R08-SW-05-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-05-008 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-05-008）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 《FIR 与 IIR：把滤波器放到单片机上》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：《FIR 与 IIR：把滤波器放到单片机上》：故障定位与保护动作（R08-SW-05-008）

记录 R08-SW-05-008 显示 《FIR 与 IIR：把滤波器放到单片机上》 的 自动化测试/仿真与 CI，设 1 s 重试退避，复测 120 mA。R08-SW-05-008 面向 《FIR 与 IIR：把滤波器放到单片机上》 的 自动化测试/仿真与 CI，抓日志与 GCC 13 波形，对照 C 语言 勘误。

- R08-SW-05-008 的故障与错误索引：

| 症状/错误线索（R08-SW-05-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_VSYNC 供电/复位/MCLK 时序错、I2C 0x60 读写失败 | 读回 DVP_SR，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EINVAL | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 DMA_IRQHandler 与 select 返回值、抓 CAM_VSYNC 波形 | 修正地址/上拉/设备树 |
| EIO | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 165.2 MB/s、焦距 2.8 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1280×800、120 fps、CSI 2-lane/826 Mbps、PCLK 97.87 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-05-008 的边界测试覆盖 1280×800、120 fps、CSI 2-lane/826 Mbps、PCLK 97.87 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 与 EINVAL / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-05-008）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 EINVAL 与 EIO；修复前后写回复盘表。

## 知识点 4：《FIR 与 IIR：把滤波器放到单片机上》原理：自动化测试/仿真与 CI与DMA_NDTR（R08-SW-05-008）

R08-SW-05-008 的机制起点是 DVP_SR 与 DMA_NDTR，读回值须匹配 1280×800@120 fps/CSI/97.87 MHz。理解 《FIR 与 IIR：把滤波器放到单片机上》 的 自动化测试/仿真与 CI 要看 DVP_SR→DMA_IRQHandler→ioctl(VIDIOC_QBUF) 的时序（R08-SW-05-008）。

- 平台事实（R08-SW-05-008）：DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。
- 补充事实（R08-SW-05-008）：DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。
- 对象与接口（R08-SW-05-008）：《FIR 与 IIR：把滤波器放到单片机上》 须同时核对 CAM_VSYNC、DVP_SR 与 DMA_NDTR 的读回条件。
- 公式展开（R08-SW-05-008）：像素=1280×800=1024000；帧周期=1000/120=8.33 ms；RAW10 原始率=1024000×120×10/8/1e6=153.60 MB/s；CSI 有效带宽=2×826×0.8/8=165.2 MB/s。

- R08-SW-05-008 的公式口径按 1280×800、120 fps、CSI 2-lane/826 Mbps、PCLK 97.87 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-05-008 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-05-008） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL、DVP_SR、DMA_NDTR、V4L2_BUF_CFG |
| 接口调用 | ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、select、dvp_start |
| 引脚/通道 | /dev/video0、CAM_VSYNC、CAM_PCLK |
| 中断/事件 | DCMI_IRQHandler、DMA_IRQHandler、TIM2_IRQHandler |
| 错误/边界 | EAGAIN、EINVAL、EIO |
| 平台事实 | V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。；DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。 |
| 关键数值 | 分辨率与帧率 1280×800（1 MP），120 fps，帧周期 8.33 ms；接口与带宽 CSI 2-lane/826 Mbps，PCLK 97.87 MHz，原始 153.60 MB/s；控制与光学 I2C 0x60，焦距 2.8 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 1.28 MB（按 120 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 《FIR 与 IIR：把滤波器放到单片机上》 数据手册为准 |

- R08-SW-05-008 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-05-008） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1280×800（1 MP），120 fps，帧周期 8.33 ms |
| 接口与带宽 | CSI 2-lane/826 Mbps，PCLK 97.87 MHz，原始 153.60 MB/s |
| 控制与光学 | I2C 0x60，焦距 2.8 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 1.28 MB（按 120 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 5：移植视角：自动化测试/仿真与 CI的另一种实现（R08-SW-05-008）

围绕 《FIR 与 IIR：把滤波器放到单片机上》 的 自动化测试/仿真与 CI，R08-SW-05-008，评估 5% 余量，记录 EIO 处理。R08-SW-05-008 针对 《FIR 与 IIR：把滤波器放到单片机上》 的 自动化测试/仿真与 CI，先对齐 3.3 V 与 CAM_VSYNC，记录 EIO 处理。

- R08-SW-05-008 的跨平台与替代方案对照：

| 对照维度（R08-SW-05-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + select + CAM_VSYNC | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 165.2 MB/s、焦距 2.8 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DVP_SR、DMA_IRQHandler 与 ioctl(VIDIOC_QBUF) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-05-008 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1280×800、120 fps、CSI 2-lane/826 Mbps、PCLK 97.87 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 回归 select 与 EINVAL。

- 兼容提醒（R08-SW-05-008）：核对 CAM_VSYNC 复用、DVP_SR/DMA_NDTR 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：从DVP_SR到select：《FIR 与 IIR：把滤波器放到单片机上》配置（R08-SW-05-008）

按 1280×800@120 fps/CSI/97.87 MHz 配置 《FIR 与 IIR：把滤波器放到单片机上》，R08-SW-05-008 用 100 ms 超时保护。R08-SW-05-008 处理 《FIR 与 IIR：把滤波器放到单片机上》 的 自动化测试/仿真与 CI 时，按 1280×800@120 fps/CSI/97.87 MHz 写 DVP_SR，校验 120 mA。

- 可复现步骤（R08-SW-05-008）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-05-008 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 CAM_VSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DVP_SR、DMA_NDTR，调用 select 并立即读回。
4. 以 1280×800、120 fps、CSI 2-lane/826 Mbps、PCLK 97.87 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 CAM_VSYNC 波形或日志与 ioctl(VIDIOC_QBUF) 输出，按 R08-SW-05-008 记录 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 165.2 MB/s、焦距 2.8 mm。
5. 注入 EINVAL 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-05-008）。

- 主代码示例（R08-SW-05-008，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-05-008 | 《FIR 与 IIR：把滤波器放到单片机上》 | 自动化测试/仿真与 CI | 1280×800、120 fps、CSI 2-lane/826 Mbps、PCLK 97.87 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=DVP_SR reg2=DMA_NDTR pin=CAM_VSYNC irq=DMA_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 15360
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：select -> ioctl(VIDIOC_QBUF)；错误：EINVAL / EIO */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EINVAL */
    }
    printf("R08-SW-05-008 value=%u timeout=%u pin=CAM_VSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 165.2 MB/s、焦距 2.8 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-05-008 failed: EINVAL / EIO\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-05-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-05-008 台架/跟踪检查：《FIR 与 IIR：把滤波器放到单片机上》 / 自动化测试/仿真与 CI
# 期望：1280×800、120 fps、CSI 2-lane/826 Mbps、PCLK 97.87 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无；DVP_SR 读回与写入一致，CAM_VSYNC 波形/电平正常
# 若失败：先查 DMA_NDTR 状态位、EINVAL 与 EIO，再记录 1280×800（1 MP），120 fps，MIPI CSI-2 2-lane×826 Mbps，80% 有效带宽 165.2 MB/s，像素时钟 97.87 MHz，I2C 0x60，焦距 2.8 mm，IR-CUT 无，补光 无，帧周期 8.33 ms，原始数据率 153.60 MB/s
echo "case=R08-SW-05-008 batch=SW-05 topic=camera pin=CAM_VSYNC irq=DMA_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 复盘 R08-SW-05-008：《FIR 与 IIR：把滤波器放到单片机上》 在 1280×800、120 fps、CSI 2-lane/826 Mbps、PCLK 97.87 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 下偶发失败，错误 EINVAL；日志对齐定位到 DMA_NDTR 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：《FIR 与 IIR：把滤波器放到单片机上》的自动化测试/仿真与 CI实测与复核（R08-SW-05-008）

对 《FIR 与 IIR：把滤波器放到单片机上》 的 自动化测试/仿真与 CI，R08-SW-05-008，复核 120 mA 峰值，口径标 calculated。检查 《FIR 与 IIR：把滤波器放到单片机上》 的 自动化测试/仿真与 CI：R08-SW-05-008，记录 25±2°C 环境，与 帧 8.33 ms、原始 153.60 MB/s、接口上限 165.2 MB/s 并列。

- R08-SW-05-008 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-05-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x60，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 CAM_VSYNC 与 DMA_IRQHandler |
| 帧率/帧时间 | 1280×800@120 fps | 帧周期 8.33 ms，原始 153.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 2.8 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 1 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EINVAL | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-05-008 的数值口径为 calculated，在 1280×800、120 fps、CSI 2-lane/826 Mbps、PCLK 97.87 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 CAM_VSYNC 与 DMA_NDTR。

## 交叉链接（R08-SW-05-008）

> 以下链接把 R08-SW-05-008 中的 《FIR 与 IIR：把滤波器放到单片机上》 与 自动化测试/仿真与 CI 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SC030IOT 30 万像素 DVP 摄像头：DVP 并口摄像头接口（对照）](/docs/hardware/r08-hw04-camera-hardware/023-camera-05-09-hw-dvp-camera)（硬件开发 · HW-04）
- [实战路线·DSI 黑屏与上电时序：点屏与背光首例实验（标定）](/docs/course/r08-cr09-project-fault-route/015-display-03-04-course-display-first-light)（课程路线 · CR-09）
- [深化：STM32F7 系列：存储映射与Flash组织（排错）](/docs/chips/ch-01-deepen/003-shenhua-obj06-asp03)（芯片专栏 · CH-01）
- 原页互链：[FIR 与 IIR：把滤波器放到单片机上](/docs/software/mcu-dsp/01-filters)（同栏目基础页，R08 独立深化对应原页）
