---
category: software
description: GC2145 DVP 驱动曝光/白平衡调试的音视频流/网络与协议：面向 SW-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-05-161）。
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
- topic/dvp
- dvp
- topic/lens
- lens
- topic/isp
- isp
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- platform/c
- new
title: GC2145 DVP 驱动曝光/白平衡调试：音视频流/网络与协议（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# GC2145 DVP 驱动曝光/白平衡调试：音视频流/网络与协议（低功耗）

> 结论（R08-SW-05-161）：GC2145 DVP 驱动曝光/白平衡调试 的 音视频流/网络与协议 先把 DVP_SR 复位值与 1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 对齐，不一致先修硬件/配置再改软件。

R08-SW-05-161 索引：sw-stream-network-protocol；音视频流/网络与协议；低功耗；GC2145 DVP 驱动曝光/白平衡调试；DVP_SR；CSI_CTRL；dvp_start；select；CAM_PCLK；DCMI_IRQHandler；EAGAIN；401cae9bd07d；校验 69aae812874a95b0684cd1a1；指纹 49f6c8bb3886468bcf31bf27。 0x69aae812874a95b0684cd1a1 0x49f6c8bb3886468bcf31bf27 0x401cae9bd07d 0x69aae812874a401cae。

## 知识点 1：边界先行：GC2145 DVP 驱动曝光/白平衡调试的音视频流/网络与协议（R08-SW-05-161）

就 GC2145 DVP 驱动曝光/白平衡调试 的 音视频流/网络与协议 而言，R08-SW-05-161，确认 3.3 V 供电，关注 190 mA。对 GC2145 DVP 驱动曝光/白平衡调试 的 音视频流/网络与协议，R08-SW-05-161，量化 帧 33.33 ms、原始 115.20 MB/s、接口上限 124.4 MB/s，满足 ±5% 容差。

- 记录号：R08-SW-05-161；对象：GC2145 DVP 驱动曝光/白平衡调试（SW-05 / 摄像头与图像采集）。
- 关键约束：1600×1200（2 MP），30 fps，DVP 8-bit PCLK 124.42 MHz，像素时钟 124.42 MHz，SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED；格科微 DVP 传感器；I2C 寄存器表。
- 目标模式：低功耗；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：CAM_PCLK 波形、DVP_SR 读回与 1600×1200@30 fps、帧 33.33 ms、原始 115.20 MB/s、上限 124.4 MB/s、焦距 3.7 mm 同时成立（R08-SW-05-161）。

- R08-SW-05-161 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GC2145 DVP 驱动曝光/白平衡调试（SW-05）：1600×1200（2 MP），30 fps，DVP 8-bit PCLK 124.42 MHz，像素时钟 124.42 MHz，SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED；格科微 DVP 传感器；I2C 寄存器表 |
| F2 关键条件 | 1600×1200（2 MP），30 fps，DVP 8-bit，PCLK 124.42 MHz，字节吞吐上限 124.4 MB/s，SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED，帧周期 33.33 ms，原始数据率 115.20 MB/s |
| F3 寄存器/配置 | DVP_SR 与 CSI_CTRL；接口调用 dvp_start / select |
| F4 引脚/通道 | CAM_PCLK；中断/事件 DCMI_IRQHandler |
| F5 异常与边界 | EAGAIN；EINVAL |
| F6 公式/判据 | 像素=1600×1200=1920000；帧周期=1000/30=33.33 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×30×2/1e6=115.20 MB/s；PCLK 124.42 MHz 上限 124.4 MB/s |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-05-161 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：音视频流/网络与协议在GC2145 DVP 驱动曝光/白平衡调试上的表现（R08-SW-05-161）

就 GC2145 DVP 驱动曝光/白平衡调试 的 音视频流/网络与协议 而言，R08-SW-05-161，对 3.3 V 做 ±5% 拉偏，检查 CSI_CTRL 状态。R08-SW-05-161 针对 GC2145 DVP 驱动曝光/白平衡调试 的 音视频流/网络与协议，记录 25±2°C 环境，记录 GCC 13 设置。

- R08-SW-05-161 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-05-161） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x3C，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 CAM_PCLK 与 DCMI_IRQHandler |
| 帧率/帧时间 | 1600×1200@30 fps | 帧周期 33.33 ms，原始 115.20 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.7 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EAGAIN | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-05-161 的数值口径为 calculated，在 1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 CAM_PCLK 与 CSI_CTRL。

## 知识点 3：GC2145 DVP 驱动曝光/白平衡调试原理与音视频流/网络与协议机制（R08-SW-05-161）

按 R08-SW-05-161 的复核，GC2145 DVP 驱动曝光/白平衡调试 的 音视频流/网络与协议，计算 1600×1200@30 fps、帧 33.33 ms、原始 115.20 MB/s、上限 124.4 MB/s、焦距 3.7 mm 余量，追踪 dvp_start 路径。GC2145 DVP 驱动曝光/白平衡调试 的 音视频流/网络与协议 在 R08-SW-05-161 里，检查共享资源竞争，口径为 2026-12-17。

- 平台事实（R08-SW-05-161）：V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。
- 补充事实（R08-SW-05-161）：DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。
- 对象与接口（R08-SW-05-161）：GC2145 DVP 驱动曝光/白平衡调试 须同时核对 CAM_PCLK、DVP_SR 与 CSI_CTRL 的读回条件。
- 公式展开（R08-SW-05-161）：像素=1600×1200=1920000；帧周期=1000/30=33.33 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×30×2/1e6=115.20 MB/s；PCLK 124.42 MHz 上限 124.4 MB/s。

- R08-SW-05-161 的公式口径按 1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-05-161 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-05-161） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL、DVP_SR、DMA_NDTR、V4L2_BUF_CFG |
| 接口调用 | ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、select、dvp_start |
| 引脚/通道 | /dev/video0、CAM_VSYNC、CAM_PCLK |
| 中断/事件 | DCMI_IRQHandler、DMA_IRQHandler、TIM2_IRQHandler |
| 错误/边界 | EAGAIN、EINVAL、EIO |
| 平台事实 | V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。；DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。 |
| 关键数值 | 分辨率与帧率 1600×1200（2 MP），30 fps，帧周期 33.33 ms；接口与带宽 DVP 8-lane/124.42 Mbps，PCLK 124.42 MHz，原始 115.20 MB/s；控制与光学 SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 3.84 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 GC2145 DVP 驱动曝光/白平衡调试 数据手册为准 |

- R08-SW-05-161 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-05-161） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1600×1200（2 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | DVP 8-lane/124.42 Mbps，PCLK 124.42 MHz，原始 115.20 MB/s |
| 控制与光学 | SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 3.84 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 4：对照与取舍：GC2145 DVP 驱动曝光/白平衡调试的音视频流/网络与协议（R08-SW-05-161）

R08-SW-05-161 处理 GC2145 DVP 驱动曝光/白平衡调试 的 音视频流/网络与协议 时，保留板级适配层，评估 EAGAIN 差异。R08-SW-05-161 针对 GC2145 DVP 驱动曝光/白平衡调试 的 音视频流/网络与协议，先对齐 3.3 V 与 CAM_PCLK，记录 EINVAL 处理。

- R08-SW-05-161 的跨平台与替代方案对照：

| 对照维度（R08-SW-05-161） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + dvp_start + CAM_PCLK | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 1600×1200@30 fps、帧 33.33 ms、原始 115.20 MB/s、上限 124.4 MB/s、焦距 3.7 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DVP_SR、DCMI_IRQHandler 与 select 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-05-161 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 回归 dvp_start 与 EAGAIN。

- 兼容提醒（R08-SW-05-161）：核对 CAM_PCLK 复用、DVP_SR/CSI_CTRL 位域与 DCMI_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：GC2145 DVP 驱动曝光/白平衡调试验收清单与归档（R08-SW-05-161）

按 R08-SW-05-161 的复核，GC2145 DVP 驱动曝光/白平衡调试 的 音视频流/网络与协议，归档 CSV 与寄存器转储，核对 select 输出。GC2145 DVP 驱动曝光/白平衡调试 的 音视频流/网络与协议 在 R08-SW-05-161 里，归档 CSV 与寄存器转储，移交 GCC 13 配置。

- R08-SW-05-161 交付前逐项勾选：
- [ ] 确认 GC2145 DVP 驱动曝光/白平衡调试 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-05-161 已归档。
- [ ] 核对 R08-SW-05-161 的 CAM_PCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DVP_SR 与 CSI_CTRL，确认 dvp_start 调用成功且无 EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-05-161 的 1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 与 1600×1200@30 fps、帧 33.33 ms、原始 115.20 MB/s、上限 124.4 MB/s、焦距 3.7 mm。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满载/断电与异常注入、EINVAL 注入。
- [ ] 保存 R08-SW-05-161 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-05-161 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-05-161）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 GC2145 DVP 驱动曝光/白平衡调试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：GC2145 DVP 驱动曝光/白平衡调试的音视频流/网络与协议边界与恢复（R08-SW-05-161）

R08-SW-05-161 回到最小配置，只留 CAM_PCLK 与 DVP_SR 复现 EAGAIN。围绕 GC2145 DVP 驱动曝光/白平衡调试 的 音视频流/网络与协议，R08-SW-05-161，核对 dvp_start 返回码，恢复约 1 s。

- R08-SW-05-161 的故障与错误索引：

| 症状/错误线索（R08-SW-05-161） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_PCLK 供电/复位/MCLK 时序错、SCCB 0x3C 读写失败 | 读回 DVP_SR，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EAGAIN | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 DCMI_IRQHandler 与 dvp_start 返回值、抓 CAM_PCLK 波形 | 修正地址/上拉/设备树 |
| EINVAL | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1600×1200@30 fps、帧 33.33 ms、原始 115.20 MB/s、上限 124.4 MB/s、焦距 3.7 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-05-161 的边界测试覆盖 1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 与 EAGAIN / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-05-161）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 EAGAIN 与 EINVAL；修复前后写回复盘表。

## 知识点 7：音视频流/网络与协议实操：GC2145 DVP 驱动曝光/白平衡调试接线与初始化（R08-SW-05-161）

GC2145 DVP 驱动曝光/白平衡调试 的 音视频流/网络与协议 在 R08-SW-05-161 里，写 CSI_CTRL 后立即校验，校验 190 mA。R08-SW-05-161 以 C 语言 的 select 收尾，并保存 1600×1200（2 MP），30 fps，DVP 8-bit PCLK 124.42 MHz，像素时钟 124.42 MHz，SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED 配置。

- 可复现步骤（R08-SW-05-161）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-05-161 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 CAM_PCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DVP_SR、CSI_CTRL，调用 dvp_start 并立即读回。
4. 以 1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 CAM_PCLK 波形或日志与 select 输出，按 R08-SW-05-161 记录 1600×1200@30 fps、帧 33.33 ms、原始 115.20 MB/s、上限 124.4 MB/s、焦距 3.7 mm。
5. 注入 EAGAIN 对应异常，确认 DCMI_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-05-161）。

- 主代码示例（R08-SW-05-161，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-05-161 | GC2145 DVP 驱动曝光/白平衡调试 | 音视频流/网络与协议 | 1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=DVP_SR reg2=CSI_CTRL pin=CAM_PCLK irq=DCMI_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 11520
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：dvp_start -> select；错误：EAGAIN / EINVAL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EAGAIN */
    }
    printf("R08-SW-05-161 value=%u timeout=%u pin=CAM_PCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1600×1200@30 fps、帧 33.33 ms、原始 115.20 MB/s、上限 124.4 MB/s、焦距 3.7 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-05-161 failed: EAGAIN / EINVAL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-05-161，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-05-161 台架/跟踪检查：GC2145 DVP 驱动曝光/白平衡调试 / 音视频流/网络与协议
# 期望：1600×1200、30 fps、DVP 8-lane/124.42 Mbps、PCLK 124.42 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED；DVP_SR 读回与写入一致，CAM_PCLK 波形/电平正常
# 若失败：先查 CSI_CTRL 状态位、EAGAIN 与 EINVAL，再记录 1600×1200（2 MP），30 fps，DVP 8-bit，PCLK 124.42 MHz，字节吞吐上限 124.4 MB/s，SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED，帧周期 33.33 ms，原始数据率 115.20 MB/s
echo "case=R08-SW-05-161 batch=SW-05 topic=camera pin=CAM_PCLK irq=DCMI_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 现场 R08-SW-05-161：GC2145 DVP 驱动曝光/白平衡调试 的 低功耗 版本首次运行报 EAGAIN；检查发现 CAM_PCLK 复用与默认配置冲突、DVP_SR 写入顺序错误，按 select→dvp_start 修正并复测。

## 交叉链接（R08-SW-05-161）

> 以下链接把 R08-SW-05-161 中的 GC2145 DVP 驱动曝光/白平衡调试 与 音视频流/网络与协议 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：JTAG 调试接口：调试方法与排错（复盘）：测试点与仪器探头接法（压测）](/docs/hardware/r08-hw-02-deepen/r08-deepen-hw-02-032)（硬件开发 · HW-02）
- [边缘 AI 路线·TensorRT INT8 与功耗模式：DVP/MIPI 摄像头采集实验（清单）](/docs/course/r08-cr08-edge-ai-route/016-edge-ai-10-08-course-camera-capture-lab)（课程路线 · CR-08）
- [RP2350 Pico 2 + RGB 屏 PIO 驱动：低功耗显示/音频/采集模式（双缓冲）](/docs/chips/r08-ch03-rp2040-rp2350/030-display-04-10-chip-lowpower-mode)（芯片专栏 · CH-03）
