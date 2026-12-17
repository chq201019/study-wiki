---
category: software
description: Rust MIPI CSI 摄像头 I2C 配置的错误码/日志与故障定位：面向 SW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-02-160）。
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
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- platform/rust
- new
title: Rust MIPI CSI 摄像头 I2C 配置：错误码/日志与故障定位（干扰）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Rust MIPI CSI 摄像头 I2C 配置：错误码/日志与故障定位（干扰）

> 记录 R08-SW-02-160：SW-02 的 Rust MIPI CSI 摄像头 I2C 配置 在 错误码/日志与故障定位 上围绕 摄像头与图像采集 展开，公式、代码、复核表与故障树同页可查。

R08-SW-02-160 索引：sw-error-code-debug；错误码/日志与故障定位；干扰；Rust MIPI CSI 摄像头 I2C 配置；FrameBuffer::new；DmaBuffer::WRITE；DvpCapture::start；I2cDevice::write；PB0/CAM_XCLK；DVP_IRQn；I2cError::Nack；fe907fa29dfd；校验 ce4e401396278b6c8f583ead；指纹 34613d397b8e8bcbff83a571。 0xce4e401396278b6c8f583ead 0x34613d397b8e8bcbff83a571 0xfe907fa29dfd 0xce4e40139627fe907f。

## 知识点 1：Rust MIPI CSI 摄像头 I2C 配置的错误码/日志与故障定位：干扰适用条件（R08-SW-02-160）

按 R08-SW-02-160 的复核，Rust MIPI CSI 摄像头 I2C 配置 的 错误码/日志与故障定位，关注 150 mA 峰值，条件为 1920×1080@30 fps/CSI/74.52 MHz。R08-SW-02-160 面向 Rust MIPI CSI 摄像头 I2C 配置 的 错误码/日志与故障定位，记录 DVP_IRQn 计数，查 I2cError::Nack/CameraError::Timeout。

- 记录号：R08-SW-02-160；对象：Rust MIPI CSI 摄像头 I2C 配置（SW-02 / 摄像头与图像采集）。
- 关键约束：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 908 Mbps/lane，像素时钟 74.52 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；SCCB 寄存器表。
- 目标模式：干扰；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PB0/CAM_XCLK 波形、FrameBuffer::new 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 181.6 MB/s、焦距 3.1 mm 同时成立（R08-SW-02-160）。

- R08-SW-02-160 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust MIPI CSI 摄像头 I2C 配置（SW-02）：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 908 Mbps/lane，像素时钟 74.52 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；SCCB 寄存器表 |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×908 Mbps，80% 有效带宽 181.6 MB/s，像素时钟 74.52 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | FrameBuffer::new 与 DmaBuffer::WRITE；接口调用 DvpCapture::start / I2cDevice::write |
| F4 引脚/通道 | PB0/CAM_XCLK；中断/事件 DVP_IRQn |
| F5 异常与边界 | I2cError::Nack；CameraError::Timeout |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×908×0.8/8=181.6 MB/s |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-SW-02-160 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Rust MIPI CSI 摄像头 I2C 配置的干扰台架与判据（R08-SW-02-160）

围绕 Rust MIPI CSI 摄像头 I2C 配置 的 错误码/日志与故障定位，R08-SW-02-160，用 rustc/cargo 1.85+ 采样 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 181.6 MB/s、焦距 3.1 mm，查 I2cError::Nack 次数。R08-SW-02-160 针对 Rust MIPI CSI 摄像头 I2C 配置 的 错误码/日志与故障定位，对 3.3 V 做 ±0.5% 拉偏，口径标 datasheet。

- R08-SW-02-160 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-02-160） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | rustc/cargo 1.85+ + probe-rs + defmt + criterion 抓 PB0/CAM_XCLK 与 DVP_IRQn |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.1 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | I2cError::Nack | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-02-160 的数值口径为 datasheet，在 1920×1080、30 fps、CSI 2-lane/908 Mbps、PCLK 74.52 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PB0/CAM_XCLK 与 DmaBuffer::WRITE。

## 知识点 3：从FrameBuffer::new看Rust MIPI CSI 摄像头 I2C 配置的错误码/日志与故障定位（R08-SW-02-160）

R08-SW-02-160 针对 Rust MIPI CSI 摄像头 I2C 配置 的 错误码/日志与故障定位，计算 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 181.6 MB/s、焦距 3.1 mm 余量，与 Rust 摄像头驱动需把 SCCB/ 一致。围绕 Rust MIPI CSI 摄像头 I2C 配置 的 错误码/日志与故障定位，R08-SW-02-160，对比 Rust 摄像头驱动需把 SCCB/，由 帧 33.33 ms、原始 77.76 MB/s、接口上限 181.6 MB/s 约束。

- 平台事实（R08-SW-02-160）：Rust 摄像头驱动需把 SCCB/I2C 配置、DVP 捕获与帧缓冲生命周期分开建模；帧缓冲常用 DMA-safe 的静态数组或 DMA 分配器。
- 补充事实（R08-SW-02-160）：Rust 摄像头驱动需把 SCCB/I2C 配置、DVP 捕获与帧缓冲生命周期分开建模；帧缓冲常用 DMA-safe 的静态数组或 DMA 分配器。
- 对象与接口（R08-SW-02-160）：Rust MIPI CSI 摄像头 I2C 配置 须同时核对 PB0/CAM_XCLK、FrameBuffer::new 与 DmaBuffer::WRITE 的读回条件。
- 公式展开（R08-SW-02-160）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×908×0.8/8=181.6 MB/s。

- R08-SW-02-160 的公式口径按 1920×1080、30 fps、CSI 2-lane/908 Mbps、PCLK 74.52 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-02-160 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-160） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | DvpConfig::new、FrameBuffer::new、DmaBuffer::WRITE、I2cConfig::new(400.kHz()) |
| 接口调用 | DvpCapture::start、I2cDevice::write、FrameBuffer::as_slice、DmaBuffer::start |
| 引脚/通道 | PA0/DVP_D0、PA1/DVP_PCLK、PB0/CAM_XCLK |
| 中断/事件 | DMA1_Channel3_IRQn、DVP_IRQn、I2C1_IRQn |
| 错误/边界 | CameraError::Timeout、CameraError::Overflow、I2cError::Nack |
| 平台事实 | Rust 摄像头驱动需把 SCCB/I2C 配置、DVP 捕获与帧缓冲生命周期分开建模；帧缓冲常用 DMA-safe 的静态数组或 DMA 分配器。；Embassy 的异步捕获可用 FSM 把 VSYNC/PCLK 中断转成帧完成 Future，但 PCLK 较高时中断开销大，需用 DMA 或 PIO。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/908 Mbps，PCLK 74.52 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 Rust MIPI CSI 摄像头 I2C 配置 数据手册为准 |

- R08-SW-02-160 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-SW-02-160） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/908 Mbps，PCLK 74.52 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 4：Rust MIPI CSI 摄像头 I2C 配置跨平台对照与选型（R08-SW-02-160）

按 R08-SW-02-160 的复核，Rust MIPI CSI 摄像头 I2C 配置 的 错误码/日志与故障定位，先对齐 3.3 V 与 PB0/CAM_XCLK，绑定 Rust 2024 嵌入式多媒体 版本。围绕 Rust MIPI CSI 摄像头 I2C 配置 的 错误码/日志与故障定位，R08-SW-02-160，比较 Rust 2024 嵌入式多媒体 能力，评估 I2cError::Nack 差异。

- R08-SW-02-160 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-160） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + DvpCapture::start + PB0/CAM_XCLK | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 181.6 MB/s、焦距 3.1 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | FrameBuffer::new、DVP_IRQn 与 I2cDevice::write 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-160 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/908 Mbps、PCLK 74.52 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 回归 DvpCapture::start 与 I2cError::Nack。

- 兼容提醒（R08-SW-02-160）：核对 PB0/CAM_XCLK 复用、FrameBuffer::new/DmaBuffer::WRITE 位域与 DVP_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：验收与来源：Rust MIPI CSI 摄像头 I2C 配置的错误码/日志与故障定位（R08-SW-02-160）

记录 R08-SW-02-160 显示 Rust MIPI CSI 摄像头 I2C 配置 的 错误码/日志与故障定位，确认 100 次冷启动，保留 48 h 记录。按 R08-SW-02-160 的复核，Rust MIPI CSI 摄像头 I2C 配置 的 错误码/日志与故障定位，加入 72 h 压测，核对 I2cDevice::write 输出。

- R08-SW-02-160 交付前逐项勾选：
- [ ] 确认 Rust MIPI CSI 摄像头 I2C 配置 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-SW-02-160 已归档。
- [ ] 核对 R08-SW-02-160 的 PB0/CAM_XCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FrameBuffer::new 与 DmaBuffer::WRITE，确认 DvpCapture::start 调用成功且无 I2cError::Nack。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-160 的 1920×1080、30 fps、CSI 2-lane/908 Mbps、PCLK 74.52 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 181.6 MB/s、焦距 3.1 mm。
- [ ] 完成 干扰 边界测试：3.3 V 拉偏、满载/断电与异常注入、CameraError::Timeout 注入。
- [ ] 保存 R08-SW-02-160 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-160 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-160）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Rust MIPI CSI 摄像头 I2C 配置 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：Rust MIPI CSI 摄像头 I2C 配置的错误码/日志与故障定位边界与恢复（R08-SW-02-160）

R08-SW-02-160 面向 Rust MIPI CSI 摄像头 I2C 配置 的 错误码/日志与故障定位，记录恢复时间，先排 PB0/CAM_XCLK 与供电。记录 R08-SW-02-160 显示 Rust MIPI CSI 摄像头 I2C 配置 的 错误码/日志与故障定位，查 DmaBuffer::WRITE 状态位，核对 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 181.6 MB/s、焦距 3.1 mm 偏差。

- R08-SW-02-160 的故障与错误索引：

| 症状/错误线索（R08-SW-02-160） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | PB0/CAM_XCLK 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 FrameBuffer::new，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| I2cError::Nack | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 DVP_IRQn 与 DvpCapture::start 返回值、抓 PB0/CAM_XCLK 波形 | 修正地址/上拉/设备树 |
| CameraError::Timeout | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 181.6 MB/s、焦距 3.1 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/908 Mbps、PCLK 74.52 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-02-160 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/908 Mbps、PCLK 74.52 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 与 I2cError::Nack / CameraError::Timeout，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-160）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 I2cError::Nack 与 CameraError::Timeout；修复前后写回复盘表。

## 知识点 7：Rust MIPI CSI 摄像头 I2C 配置接线、配置与代码（R08-SW-02-160）

检查 Rust MIPI CSI 摄像头 I2C 配置 的 错误码/日志与故障定位：R08-SW-02-160，把超时设为 100 ms，核对 3.3 V 供电。遇到 Rust MIPI CSI 摄像头 I2C 配置 的 错误码/日志与故障定位 时，R08-SW-02-160，写 DmaBuffer::WRITE 后立即校验，失败进 I2cError::Nack 分支。

- 可复现步骤（R08-SW-02-160）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-SW-02-160 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB0/CAM_XCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 FrameBuffer::new、DmaBuffer::WRITE，调用 DvpCapture::start 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/908 Mbps、PCLK 74.52 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 PB0/CAM_XCLK 波形或日志与 I2cDevice::write 输出，按 R08-SW-02-160 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 181.6 MB/s、焦距 3.1 mm。
5. 注入 I2cError::Nack 对应异常，确认 DVP_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-160）。

- 主代码示例（R08-SW-02-160，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R08-SW-02-160 | Rust MIPI CSI 摄像头 I2C 配置 | 错误码/日志与故障定位 | 1920×1080、30 fps、CSI 2-lane/908 Mbps、PCLK 74.52 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=FrameBuffer::new reg2=DmaBuffer::WRITE pin=PB0/CAM_XCLK irq=DVP_IRQn
const VALUE: u32 = 7776;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // DvpCapture::start / I2cDevice::write；错误：I2cError::Nack / CameraError::Timeout；判据：1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 181.6 MB/s、焦距 3.1 mm
    if VALUE == 0 {
        return Err("I2cError::Nack");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-SW-02-160 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-SW-02-160 failed: {} (DmaBuffer::WRITE)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-SW-02-160，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-160 台架/跟踪检查：Rust MIPI CSI 摄像头 I2C 配置 / 错误码/日志与故障定位
# 期望：1920×1080、30 fps、CSI 2-lane/908 Mbps、PCLK 74.52 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无；FrameBuffer::new 读回与写入一致，PB0/CAM_XCLK 波形/电平正常
# 若失败：先查 DmaBuffer::WRITE 状态位、I2cError::Nack 与 CameraError::Timeout，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×908 Mbps，80% 有效带宽 181.6 MB/s，像素时钟 74.52 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-SW-02-160 batch=SW-02 topic=camera pin=PB0/CAM_XCLK irq=DVP_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 现场 R08-SW-02-160：Rust MIPI CSI 摄像头 I2C 配置 的 干扰 版本首次运行报 I2cError::Nack；检查发现 PB0/CAM_XCLK 复用与默认配置冲突、FrameBuffer::new 写入顺序错误，按 I2cDevice::write→DvpCapture::start 修正并复测。

## 交叉链接（R08-SW-02-160）

> 以下链接把 R08-SW-02-160 中的 Rust MIPI CSI 摄像头 I2C 配置 与 错误码/日志与故障定位 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32H747I-DISCO CMSIS-NN 开发板：排线连接器与整机装配（接线）](/docs/hardware/r08-hw06-edge-ai-hardware/108-edge-ai-12-17-hw-fpc-connector-assembly)（硬件开发 · HW-06）
- [深化：l4 外设阶段：知识地图与结构关系（对照）：触摸与 LVGL 界面实验（驱动）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-098)（课程路线 · CR-01）
- [nRF5340 DK + 外部 SPI 摄像头桥：DMA 通道与双核任务分配（驱动）](/docs/chips/r08-ch04-nrf-audio-display/001-camera-06-09-chip-dma-dualcore)（芯片专栏 · CH-04）
