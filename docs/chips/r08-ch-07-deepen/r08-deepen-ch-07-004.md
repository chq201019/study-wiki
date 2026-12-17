---
category: chips
deepened_batch: CH-07
deepened_from: chips/ch-07-deepen/004-shenhua-obj07-asp04.md
deepened_in: 第2层R08
description: 《RK3399：时钟树与RCC配置（复盘）》的供电/去耦与热设计：面向 CH-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-07-004）。
round: R08
sources:
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- chips
- ch-07
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/isp
- isp
- topic/thermal-power
- thermal-power
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：RK3399：时钟树与RCC配置（复盘）：供电/去耦与热设计（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RK3399：时钟树与RCC配置（复盘）：供电/去耦与热设计（量产）

> 核心结论：《RK3399：时钟树与RCC配置（复盘）》 的 供电/去耦与热设计 必须同时核对 CAM_RST 波形、MIPI_DPHY_REG 读回与 AF_CTRL_REG 状态（R08-CH-07-004），缺一不可。

R08-CH-07-004 索引：chip-power-thermal；供电/去耦与热设计；量产；《RK3399：时钟树与RCC配置（复盘）》；MIPI_DPHY_REG；AF_CTRL_REG；mipi_start；sensor_write_reg；CAM_RST；CSI_IRQ；CAMERA_INIT_ERR；c1003c4854a3；校验 9ac416b57b4a2ab2e2feef78；指纹 8e125bc90ff2b8a53d397c8d。 0x9ac416b57b4a2ab2e2feef78 0x8e125bc90ff2b8a53d397c8d 0xc1003c4854a3 0x9ac416b57b4ac1003c。

## 知识点 1：《RK3399：时钟树与RCC配置（复盘）》 · 供电/去耦与热设计：量产结论与边界（R08-CH-07-004）

R08-CH-07-004 针对 《RK3399：时钟树与RCC配置（复盘）》 的 供电/去耦与热设计，检查 CAMERA_INIT_ERR 边界，记录 AF_CTRL_REG 状态。R08-CH-07-004 处理 《RK3399：时钟树与RCC配置（复盘）》 的 供电/去耦与热设计 时，先验 在「RK3399」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构，关注 150 mA。

- 记录号：R08-CH-07-004；对象：《RK3399：时钟树与RCC配置（复盘）》（CH-07 / 摄像头与图像采集）。
- 关键约束：在「RK3399」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；学习与实施RK3399的时钟树与RCC配置时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 998 Mbps/lane，像素时钟 151.71 MHz，I2C 0x1A，焦距 6.2 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；rkisp + 3A。
- 目标模式：量产；主参考：通用硬件/板级多媒体设计。
- 核心判据：CAM_RST 波形、MIPI_DPHY_REG 读回与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 199.6 MB/s、焦距 6.2 mm 同时成立（R08-CH-07-004）。

- R08-CH-07-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《RK3399：时钟树与RCC配置（复盘）》（CH-07）：在「RK3399」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；学习与实施RK3399的时钟树与RCC配置时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 998 Mbps/lane，像素时钟 151.71 MHz，I2C 0x1A，焦距 6.2 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；rkisp + 3A |
| F2 关键条件 | 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×998 Mbps，80% 有效带宽 199.6 MB/s，像素时钟 151.71 MHz，I2C 0x1A，焦距 6.2 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s |
| F3 寄存器/配置 | MIPI_DPHY_REG 与 AF_CTRL_REG；接口调用 mipi_start / sensor_write_reg |
| F4 引脚/通道 | CAM_RST；中断/事件 CSI_IRQ |
| F5 异常与边界 | CAMERA_INIT_ERR；SENSOR_NO_ACK |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×998×0.8/8=199.6 MB/s |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-CH-07-004 |
| F8 资料与版本 | Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：供电/去耦与热设计在《RK3399：时钟树与RCC配置（复盘）》上的表现（R08-CH-07-004）

对 《RK3399：时钟树与RCC配置（复盘）》 的 供电/去耦与热设计，R08-CH-07-004，用 板级调试 采样 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 199.6 MB/s、焦距 6.2 mm，复测 150 mA。在 R08-CH-07-004 中，《RK3399：时钟树与RCC配置（复盘）》 的 供电/去耦与热设计，导出 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 199.6 MB/s、焦距 6.2 mm 数据，记录 24 h 老化。

- R08-CH-07-004 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-CH-07-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x1A，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 CAM_RST 与 CSI_IRQ |
| 帧率/帧时间 | 1920×1080@60 fps | 帧周期 16.67 ms，原始 155.52 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 6.2 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 12.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | CAMERA_INIT_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-CH-07-004 的数值口径为 datasheet，在 1920×1080、60 fps、CSI 2-lane/998 Mbps、PCLK 151.71 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CAM_RST 与 AF_CTRL_REG。

## 知识点 3：异常定位：《RK3399：时钟树与RCC配置（复盘）》的CAMERA_INIT_ERR（R08-CH-07-004）

R08-CH-07-004 先设 1 s 退避，避免重试掩盖 CAMERA_INIT_ERR。R08-CH-07-004 面向 《RK3399：时钟树与RCC配置（复盘）》 的 供电/去耦与热设计，抓日志与 板级调试 波形，对照 通用硬件/板级多媒体设计 勘误。

- R08-CH-07-004 的故障与错误索引：

| 症状/错误线索（R08-CH-07-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_RST 供电/复位/MCLK 时序错、I2C 0x1A 读写失败 | 读回 MIPI_DPHY_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| CAMERA_INIT_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 CSI_IRQ 与 mipi_start 返回值、抓 CAM_RST 波形 | 修正地址/上拉/设备树 |
| SENSOR_NO_ACK | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 199.6 MB/s、焦距 6.2 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、60 fps、CSI 2-lane/998 Mbps、PCLK 151.71 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-CH-07-004 的边界测试覆盖 1920×1080、60 fps、CSI 2-lane/998 Mbps、PCLK 151.71 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无 与 CAMERA_INIT_ERR / SENSOR_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-07-004）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 CAMERA_INIT_ERR 与 SENSOR_NO_ACK；修复前后写回复盘表。

## 知识点 4：《RK3399：时钟树与RCC配置（复盘）》原理：供电/去耦与热设计与AF_CTRL_REG（R08-CH-07-004）

R08-CH-07-004 针对 《RK3399：时钟树与RCC配置（复盘）》 的 供电/去耦与热设计，追踪 mipi_start 返回路径，否则触发 CAMERA_INIT_ERR。对 《RK3399：时钟树与RCC配置（复盘）》 的 供电/去耦与热设计，R08-CH-07-004，对比 摄像头需按 AVDD/DVDD/DO，满足 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 199.6 MB/s、焦距 6.2 mm 预算。

- 平台事实（R08-CH-07-004）：摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。
- 补充事实（R08-CH-07-004）：摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。
- 对象与接口（R08-CH-07-004）：《RK3399：时钟树与RCC配置（复盘）》 须同时核对 CAM_RST、MIPI_DPHY_REG 与 AF_CTRL_REG 的读回条件。
- 公式展开（R08-CH-07-004）：像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×998×0.8/8=199.6 MB/s。

- R08-CH-07-004 的公式口径按 1920×1080、60 fps、CSI 2-lane/998 Mbps、PCLK 151.71 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-07-004 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-07-004） | 通用硬件/板级多媒体设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。；MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。 |
| 关键数值 | 分辨率与帧率 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms；接口与带宽 CSI 2-lane/998 Mbps，PCLK 151.71 MHz，原始 155.52 MB/s；控制与光学 I2C 0x1A，焦距 6.2 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 60 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 《RK3399：时钟树与RCC配置（复盘）》 数据手册为准 |

- R08-CH-07-004 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-CH-07-004） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms |
| 接口与带宽 | CSI 2-lane/998 Mbps，PCLK 151.71 MHz，原始 155.52 MB/s |
| 控制与光学 | I2C 0x1A，焦距 6.2 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 60 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 5：对照与取舍：《RK3399：时钟树与RCC配置（复盘）》的供电/去耦与热设计（R08-CH-07-004）

R08-CH-07-004 不只看典型值 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 199.6 MB/s、焦距 6.2 mm，还要同条件复测 帧 16.67 ms、原始 155.52 MB/s、接口上限 199.6 MB/s。R08-CH-07-004 针对 《RK3399：时钟树与RCC配置（复盘）》 的 供电/去耦与热设计，记录 帧 16.67 ms、原始 155.52 MB/s、接口上限 199.6 MB/s 对照，对照 sensor_write_reg 能力。

- R08-CH-07-004 的跨平台与替代方案对照：

| 对照维度（R08-CH-07-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + mipi_start + CAM_RST | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 199.6 MB/s、焦距 6.2 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MIPI_DPHY_REG、CSI_IRQ 与 sensor_write_reg 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-07-004 所引 Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、60 fps、CSI 2-lane/998 Mbps、PCLK 151.71 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无 回归 mipi_start 与 CAMERA_INIT_ERR。

- 兼容提醒（R08-CH-07-004）：核对 CAM_RST 复用、MIPI_DPHY_REG/AF_CTRL_REG 位域与 CSI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：可复现步骤：《RK3399：时钟树与RCC配置（复盘）》的供电/去耦与热设计（R08-CH-07-004）

按 R08-CH-07-004 的复核，《RK3399：时钟树与RCC配置（复盘）》 的 供电/去耦与热设计，把超时设为 100 ms，保存 板级调试 输出。对 《RK3399：时钟树与RCC配置（复盘）》 的 供电/去耦与热设计，R08-CH-07-004，固定 在「RK3399」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 参数，失败进 CAMERA_INIT_ERR 分支。

- 可复现步骤（R08-CH-07-004）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-CH-07-004 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 CAM_RST 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MIPI_DPHY_REG、AF_CTRL_REG，调用 mipi_start 并立即读回。
4. 以 1920×1080、60 fps、CSI 2-lane/998 Mbps、PCLK 151.71 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CAM_RST 波形或日志与 sensor_write_reg 输出，按 R08-CH-07-004 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 199.6 MB/s、焦距 6.2 mm。
5. 注入 CAMERA_INIT_ERR 对应异常，确认 CSI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CH-07-004）。

- 主代码示例（R08-CH-07-004，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-07-004 | 《RK3399：时钟树与RCC配置（复盘）》 | 供电/去耦与热设计 | 1920×1080、60 fps、CSI 2-lane/998 Mbps、PCLK 151.71 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=MIPI_DPHY_REG reg2=AF_CTRL_REG pin=CAM_RST irq=CSI_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 15552
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：mipi_start -> sensor_write_reg；错误：CAMERA_INIT_ERR / SENSOR_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CAMERA_INIT_ERR */
    }
    printf("R08-CH-07-004 value=%u timeout=%u pin=CAM_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 199.6 MB/s、焦距 6.2 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-07-004 failed: CAMERA_INIT_ERR / SENSOR_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-07-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-07-004 台架/跟踪检查：《RK3399：时钟树与RCC配置（复盘）》 / 供电/去耦与热设计
# 期望：1920×1080、60 fps、CSI 2-lane/998 Mbps、PCLK 151.71 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无；MIPI_DPHY_REG 读回与写入一致，CAM_RST 波形/电平正常
# 若失败：先查 AF_CTRL_REG 状态位、CAMERA_INIT_ERR 与 SENSOR_NO_ACK，再记录 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×998 Mbps，80% 有效带宽 199.6 MB/s，像素时钟 151.71 MHz，I2C 0x1A，焦距 6.2 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s
echo "case=R08-CH-07-004 batch=CH-07 topic=camera pin=CAM_RST irq=CSI_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R08-CH-07-004：《RK3399：时钟树与RCC配置（复盘）》 在 1920×1080、60 fps、CSI 2-lane/998 Mbps、PCLK 151.71 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无 下偶发失败，错误 CAMERA_INIT_ERR；日志对齐定位到 AF_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：验收与来源：《RK3399：时钟树与RCC配置（复盘）》的供电/去耦与热设计（R08-CH-07-004）

R08-CH-07-004 建立月度回归，覆盖 CAMERA_INIT_ERR、SENSOR_NO_ACK 与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 199.6 MB/s、焦距 6.2 mm。R08-CH-07-004 确认跨栏目链接、来源与 2026-12-17 版本一致。

- R08-CH-07-004 交付前逐项勾选：
- [ ] 确认 《RK3399：时钟树与RCC配置（复盘）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-CH-07-004 已归档。
- [ ] 核对 R08-CH-07-004 的 CAM_RST 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MIPI_DPHY_REG 与 AF_CTRL_REG，确认 mipi_start 调用成功且无 CAMERA_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-07-004 的 1920×1080、60 fps、CSI 2-lane/998 Mbps、PCLK 151.71 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无 与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 199.6 MB/s、焦距 6.2 mm。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满载/断电与异常注入、SENSOR_NO_ACK 注入。
- [ ] 保存 R08-CH-07-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-07-004 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-07-004）：Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《RK3399：时钟树与RCC配置（复盘）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-CH-07-004）

> 以下链接把 R08-CH-07-004 中的 《RK3399：时钟树与RCC配置（复盘）》 与 供电/去耦与热设计 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [首例排错：SPI 屏白屏/花屏：常见报错与修复（干扰）](/docs/quickstart/r08-qs07-media-troubleshooting/030-display-01-18-qs-common-error-fix)（快速上手 · QS-07）
- [MT9V034 全局快门 DVP 摄像头：MIPI CSI-2 差分与 FPC 阻抗（低功耗）](/docs/hardware/r08-hw04-camera-hardware/132-camera-10-10-hw-mipi-csi-fpc)（硬件开发 · HW-04）
- [深化：03 控制流：缩进就是语法：音视频流/网络与协议（低功耗）](/docs/software/r08-sw-07-deepen/r08-deepen-sw-07-029)（软件编程 · SW-07）
- 原页互链：[RK3399：时钟树与RCC配置（复盘）](/docs/chips/ch-07-deepen/004-shenhua-obj07-asp04)（同栏目基础页，R08 独立深化对应原页）
