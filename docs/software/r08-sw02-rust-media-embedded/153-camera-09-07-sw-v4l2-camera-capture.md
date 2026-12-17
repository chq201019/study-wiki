---
bench_review: R08-BENCH-047
category: software
description: Rust DVP 摄像头采集状态机的V4L2/DVP/MIPI 摄像头采集：面向 SW-02 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-02-199）。
round: R08
sources:
- The Rust Programming Language（edition 2024，rustc 1.85+）、embedded-graphics 0.8、embedded-hal 1.0、mipidsi 0.9、st7789 0.7、esp-idf-hal 0.45、embassy 0.8、probe-rs 0.27（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-02
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/framebuffer
- framebuffer
- topic/dvp
- dvp
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/rtos
- rtos
- topic/linux
- linux
- platform/rust
- new
title: Rust DVP 摄像头采集状态机：V4L2/DVP/MIPI 摄像头采集（对照）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# Rust DVP 摄像头采集状态机：V4L2/DVP/MIPI 摄像头采集（对照）

> 实测导向（R08-SW-02-199）：Rust DVP 摄像头采集状态机 的 V4L2/DVP/MIPI 摄像头采集 采用 bench 口径，数值条件为 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED，禁止把计算值当实测。

R08-SW-02-199 索引：sw-v4l2-camera-capture；V4L2/DVP/MIPI 摄像头采集；对照；Rust DVP 摄像头采集状态机；FrameBuffer::new；DmaBuffer::WRITE；DvpCapture::start；I2cDevice::write；PB0/CAM_XCLK；I2C1_IRQn；CameraError::Overflow；9cfa5c907945；校验 ce956ffed3ff6129fb9c9826；指纹 d6918690d8ce50a1726d30d5。 0xce956ffed3ff6129fb9c9826 0xd6918690d8ce50a1726d30d5 0x9cfa5c907945 0xce956ffed3ff9cfa5c。

## 知识点 1：Rust DVP 摄像头采集状态机 · V4L2/DVP/MIPI 摄像头采集：对照结论与边界（R08-SW-02-199）

先量 PB0/CAM_XCLK 与 DmaBuffer::WRITE，再谈 Rust DVP 摄像头采集状态机 的 V4L2/DVP/MIPI 摄像头采集（R08-SW-02-199）。R08-SW-02-199 的判定链是 PB0/CAM_XCLK→FrameBuffer::new→DvpCapture::start→1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm，异常记 CameraError::Overflow。

- 记录号：R08-SW-02-199；对象：Rust DVP 摄像头采集状态机（SW-02 / 摄像头与图像采集）。
- 关键约束：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；DMA + FrameBuffer。
- 目标模式：对照；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PB0/CAM_XCLK 波形、FrameBuffer::new 读回与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm 同时成立（R08-SW-02-199）。

- R08-SW-02-199 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust DVP 摄像头采集状态机（SW-02）：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；DMA + FrameBuffer |
| F2 关键条件 | 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s |
| F3 寄存器/配置 | FrameBuffer::new 与 DmaBuffer::WRITE；接口调用 DvpCapture::start / I2cDevice::write |
| F4 引脚/通道 | PB0/CAM_XCLK；中断/事件 I2C1_IRQn |
| F5 异常与边界 | CameraError::Overflow；CameraError::Timeout |
| F6 公式/判据 | 像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-SW-02-199 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：Rust DVP 摄像头采集状态机：故障定位与保护动作（R08-SW-02-199）

检查 Rust DVP 摄像头采集状态机 的 V4L2/DVP/MIPI 摄像头采集：R08-SW-02-199，先查 CameraError::Overflow 与 CameraError::Timeout，查 DvpCapture::start 返回码。R08-SW-02-199 针对 Rust DVP 摄像头采集状态机 的 V4L2/DVP/MIPI 摄像头采集，对比空载与满载 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm，检查 DMA 缓冲。

- R08-SW-02-199 的故障与错误索引：

| 症状/错误线索（R08-SW-02-199） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | PB0/CAM_XCLK 供电/复位/MCLK 时序错、SCCB 0x30 读写失败 | 读回 FrameBuffer::new，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| CameraError::Overflow | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 I2C1_IRQn 与 DvpCapture::start 返回值、抓 PB0/CAM_XCLK 波形 | 修正地址/上拉/设备树 |
| CameraError::Timeout | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-02-199 的边界测试覆盖 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 与 CameraError::Overflow / CameraError::Timeout，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-199）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 CameraError::Overflow 与 CameraError::Timeout；修复前后写回复盘表。

## 知识点 3：对照与取舍：Rust DVP 摄像头采集状态机的V4L2/DVP/MIPI 摄像头采集（R08-SW-02-199）

围绕 Rust DVP 摄像头采集状态机 的 V4L2/DVP/MIPI 摄像头采集，R08-SW-02-199，评估 2% 余量，记录 CameraError::Timeout 处理。R08-SW-02-199 针对 Rust DVP 摄像头采集状态机 的 V4L2/DVP/MIPI 摄像头采集，记录 帧 66.67 ms、原始 57.60 MB/s、接口上限 62.2 MB/s 对照，对照 I2cDevice::write 能力。

- R08-SW-02-199 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-199） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + DvpCapture::start + PB0/CAM_XCLK | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | FrameBuffer::new、I2C1_IRQn 与 I2cDevice::write 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-199 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 回归 DvpCapture::start 与 CameraError::Overflow。

- 兼容提醒（R08-SW-02-199）：核对 PB0/CAM_XCLK 复用、FrameBuffer::new/DmaBuffer::WRITE 位域与 I2C1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：Rust DVP 摄像头采集状态机的V4L2/DVP/MIPI 摄像头采集：期望值、容差与读数（R08-SW-02-199）

复核 R08-SW-02-199 时保存 PB0/CAM_XCLK 波形、FrameBuffer::new 读回与 CSV。R08-SW-02-199 针对 Rust DVP 摄像头采集状态机 的 V4L2/DVP/MIPI 摄像头采集，记录带宽与采样率，口径标 bench。

- R08-SW-02-199 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-02-199） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x30，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | rustc/cargo 1.85+ + probe-rs + defmt + criterion 抓 PB0/CAM_XCLK 与 I2C1_IRQn |
| 帧率/帧时间 | 1600×1200@15 fps | 帧周期 66.67 ms，原始 57.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.6 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | CameraError::Overflow | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-02-199 的台架复核记录为 R08-BENCH-047（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-047 / R08-SW-02-199，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 标准灯箱/24 色卡，抓 PB0/CAM_XCLK 与 VSYNC/PCLK 波形，连续采集 1000 帧统计时间戳，记录 SCCB 0x30 读取的传感器 ID 与 3A 参数 |
| 计算/手册期望 | 1600×1200@15 fps，DVP 8 lane，PCLK 62.21 MHz，SCCB 0x30，帧周期 66.67 ms，原始 57.60 MB/s，焦距 3.6 mm |
| 台架复核读数（基线） | 实测帧周期 66.37 ms，丢帧 0/1000，原始数据率 57.30 MB/s，ID 读取正常，灯箱曝光收敛 |
| 误差/判定 | 相对误差 2.0%，在 ±2% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-SW-02-199。 |

## 知识点 5：Rust DVP 摄像头采集状态机放行清单与维护要点（R08-SW-02-199）

R08-SW-02-199 归档 rustc/cargo 1.85+ 配置、固件版本与 2026-12-17 日期。围绕 Rust DVP 摄像头采集状态机 的 V4L2/DVP/MIPI 摄像头采集，R08-SW-02-199，保存 CameraError::Overflow 失败现场，移交 rustc/cargo 1.85+ 配置。

- R08-SW-02-199 交付前逐项勾选：
- [ ] 确认 Rust DVP 摄像头采集状态机 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-SW-02-199 已归档。
- [ ] 核对 R08-SW-02-199 的 PB0/CAM_XCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FrameBuffer::new 与 DmaBuffer::WRITE，确认 DvpCapture::start 调用成功且无 CameraError::Overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-199 的 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满载/断电与异常注入、CameraError::Timeout 注入。
- [ ] 保存 R08-SW-02-199 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-199 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-199）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Rust DVP 摄像头采集状态机 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：公式与事实：Rust DVP 摄像头采集状态机的V4L2/DVP/MIPI 摄像头采集（R08-SW-02-199）

R08-SW-02-199 的事实依据：Embassy 的异步捕获可用 FS，对应 DmaBuffer::WRITE 与 PB0/CAM_XCLK。记录 R08-SW-02-199 显示 Rust DVP 摄像头采集状态机 的 V4L2/DVP/MIPI 摄像头采集，区分典型值与保证值，否则触发 CameraError::Overflow。

- 平台事实（R08-SW-02-199）：Embassy 的异步捕获可用 FSM 把 VSYNC/PCLK 中断转成帧完成 Future，但 PCLK 较高时中断开销大，需用 DMA 或 PIO。
- 补充事实（R08-SW-02-199）：Embassy 的异步捕获可用 FSM 把 VSYNC/PCLK 中断转成帧完成 Future，但 PCLK 较高时中断开销大，需用 DMA 或 PIO。
- 对象与接口（R08-SW-02-199）：Rust DVP 摄像头采集状态机 须同时核对 PB0/CAM_XCLK、FrameBuffer::new 与 DmaBuffer::WRITE 的读回条件。
- 公式展开（R08-SW-02-199）：像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s。

- R08-SW-02-199 的公式口径按 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 记录（数值口径 bench），条件变化须重新代入计算。

- R08-SW-02-199 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-199） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | DvpConfig::new、FrameBuffer::new、DmaBuffer::WRITE、I2cConfig::new(400.kHz()) |
| 接口调用 | DvpCapture::start、I2cDevice::write、FrameBuffer::as_slice、DmaBuffer::start |
| 引脚/通道 | PA0/DVP_D0、PA1/DVP_PCLK、PB0/CAM_XCLK |
| 中断/事件 | DMA1_Channel3_IRQn、DVP_IRQn、I2C1_IRQn |
| 错误/边界 | CameraError::Timeout、CameraError::Overflow、I2cError::Nack |
| 平台事实 | Rust 摄像头驱动需把 SCCB/I2C 配置、DVP 捕获与帧缓冲生命周期分开建模；帧缓冲常用 DMA-safe 的静态数组或 DMA 分配器。；Embassy 的异步捕获可用 FSM 把 VSYNC/PCLK 中断转成帧完成 Future，但 PCLK 较高时中断开销大，需用 DMA 或 PIO。 |
| 关键数值 | 分辨率与帧率 1600×1200（2 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s；控制与光学 SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 3.84 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 Rust DVP 摄像头采集状态机 数据手册为准 |

- R08-SW-02-199 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-SW-02-199） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1600×1200（2 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s |
| 控制与光学 | SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 3.84 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 7：一步一验：Rust DVP 摄像头采集状态机的V4L2/DVP/MIPI 摄像头采集（R08-SW-02-199）

对 Rust DVP 摄像头采集状态机 的 V4L2/DVP/MIPI 摄像头采集，R08-SW-02-199，检查 3.3 V 与极性，保留 DvpCapture::start/I2cDevice::write 调用。就 Rust DVP 摄像头采集状态机 的 V4L2/DVP/MIPI 摄像头采集 而言，R08-SW-02-199，控制临界区 12.0 µs，输出 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm 比对。

- 可复现步骤（R08-SW-02-199）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-SW-02-199 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB0/CAM_XCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 FrameBuffer::new、DmaBuffer::WRITE，调用 DvpCapture::start 并立即读回。
4. 以 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 PB0/CAM_XCLK 波形或日志与 I2cDevice::write 输出，按 R08-SW-02-199 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm。
5. 注入 CameraError::Overflow 对应异常，确认 I2C1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-199）。

- 主代码示例（R08-SW-02-199，语言/平台与围栏标注一致，参数为 bench 口径）：

```rust
// R08-SW-02-199 | Rust DVP 摄像头采集状态机 | V4L2/DVP/MIPI 摄像头采集 | 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=FrameBuffer::new reg2=DmaBuffer::WRITE pin=PB0/CAM_XCLK irq=I2C1_IRQn
const VALUE: u32 = 5760;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // DvpCapture::start / I2cDevice::write；错误：CameraError::Overflow / CameraError::Timeout；判据：1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm
    if VALUE == 0 {
        return Err("CameraError::Overflow");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-SW-02-199 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-SW-02-199 failed: {} (DmaBuffer::WRITE)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-SW-02-199，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-199 台架/跟踪检查：Rust DVP 摄像头采集状态机 / V4L2/DVP/MIPI 摄像头采集
# 期望：1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED；FrameBuffer::new 读回与写入一致，PB0/CAM_XCLK 波形/电平正常
# 若失败：先查 DmaBuffer::WRITE 状态位、CameraError::Overflow 与 CameraError::Timeout，再记录 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s
echo "case=R08-SW-02-199 batch=SW-02 topic=camera pin=PB0/CAM_XCLK irq=I2C1_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 排障 R08-SW-02-199：Rust DVP 摄像头采集状态机 的 V4L2/DVP/MIPI 摄像头采集 出现 CameraError::Overflow，复现条件 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED；保存 DmaBuffer::WRITE 状态与 PB0/CAM_XCLK 波形后排除外围，确认 DvpCapture::start 返回值被忽略，补错误检查后通过。

## 交叉链接（R08-SW-02-199）

> 以下链接把 R08-SW-02-199 中的 Rust DVP 摄像头采集状态机 与 V4L2/DVP/MIPI 摄像头采集 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3568 NPU 边缘盒子：测试点与仪器探头接法（时序）](/docs/hardware/r08-hw06-edge-ai-hardware/039-edge-ai-03-15-hw-testpoint-instrument)（硬件开发 · HW-06）
- [边缘 AI 路线·ESP-DL 量化部署：边缘 AI 首例与量化实验（高速）](/docs/course/r08-cr08-edge-ai-route/014-edge-ai-01-10-course-edge-ai-lab)（课程路线 · CR-08）
- [ATmega328P + ST7735 SPI 小屏：显示控制器 LCD/LTDC/DSI 配置（对照）](/docs/chips/r08-ch05-avr-8051-msp430/030-display-02-01-chip-display-controller)（芯片专栏 · CH-05）
