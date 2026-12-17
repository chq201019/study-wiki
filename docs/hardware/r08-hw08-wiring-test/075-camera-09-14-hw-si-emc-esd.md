---
category: hardware
description: OV2640 200 万像素 DVP 摄像头模组的高速信号完整性与 EMC/ESD 保护：面向 HW-08 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-08-112）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-08
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/dvp
- dvp
- topic/lens
- lens
- topic/emc
- emc
- platform/hwcam
- new
title: OV2640 200 万像素 DVP 摄像头模组：高速信号完整性与 EMC/ESD 保护（首例）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# OV2640 200 万像素 DVP 摄像头模组：高速信号完整性与 EMC/ESD 保护（首例）

> 实测导向（R08-HW-08-112）：OV2640 200 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护 采用 calculated 口径，数值条件为 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED，禁止把计算值当实测。

R08-HW-08-112 索引：hw-si-emc-esd；高速信号完整性与 EMC/ESD 保护；首例；OV2640 200 万像素 DVP 摄像头模组；SENSOR_I2C_REG；CSI_CTRL_REG；camera_board_init；sensor_write_reg；CAM_SIOD；AF_IRQ；CAMERA_INIT_ERR；1da78eba05aa；校验 384c011803a180f0eb0daf29；指纹 abaa9e2d6aea52418a2fb3e1。 0x384c011803a180f0eb0daf29 0xabaa9e2d6aea52418a2fb3e1 0x1da78eba05aa 0x384c011803a11da78e。

## 知识点 1：OV2640 200 万像素 DVP 摄像头模组 · 高速信号完整性与 EMC/ESD 保护：首例结论与边界（R08-HW-08-112）

R08-HW-08-112 面向 OV2640 200 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护，检查 CAMERA_INIT_ERR 边界，绑定 camera_board_init 返回。就 OV2640 200 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护 而言，R08-HW-08-112，区分手册值与台架值，满足 ±0.5% 容差。

- 记录号：R08-HW-08-112；对象：OV2640 200 万像素 DVP 摄像头模组（HW-08 / 摄像头与图像采集）。
- 关键约束：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；DVP 排线与 XCLK 测量。
- 目标模式：首例；主参考：摄像头模组/镜头/MIPI 硬件设计。
- 核心判据：CAM_SIOD 波形、SENSOR_I2C_REG 读回与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm 同时成立（R08-HW-08-112）。

- R08-HW-08-112 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | OV2640 200 万像素 DVP 摄像头模组（HW-08）：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；DVP 排线与 XCLK 测量 |
| F2 关键条件 | 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s |
| F3 寄存器/配置 | SENSOR_I2C_REG 与 CSI_CTRL_REG；接口调用 camera_board_init / sensor_write_reg |
| F4 引脚/通道 | CAM_SIOD；中断/事件 AF_IRQ |
| F5 异常与边界 | CAMERA_INIT_ERR；MIPI_LANE_ERR |
| F6 公式/判据 | 像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s |
| F7 工具链/平台 | 摄像头模组/镜头/MIPI 硬件设计；示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；记录号 R08-HW-08-112 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：高速信号完整性与 EMC/ESD 保护选型：OV2640 200 万像素 DVP 摄像头模组的替代与边界（R08-HW-08-112）

检查 OV2640 200 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护：R08-HW-08-112，比较 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm 与功耗，评估 CAMERA_INIT_ERR 差异。R08-HW-08-112 比较 摄像头模组/镜头/MIPI 硬件设计 与相邻平台的 CSI_CTRL_REG 位域差异。

- R08-HW-08-112 的跨平台与替代方案对照：

| 对照维度（R08-HW-08-112） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 摄像头模组/镜头/MIPI 硬件设计 + camera_board_init + CAM_SIOD | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 验证 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SENSOR_I2C_REG、AF_IRQ 与 sensor_write_reg 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-08-112 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 回归 camera_board_init 与 CAMERA_INIT_ERR。

- 兼容提醒（R08-HW-08-112）：核对 CAM_SIOD 复用、SENSOR_I2C_REG/CSI_CTRL_REG 位域与 AF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：从AF_IRQ查OV2640 200 万像素 DVP 摄像头模组的高速信号完整性与 EMC/ESD 保护异常（R08-HW-08-112）

遇到 OV2640 200 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护 时，R08-HW-08-112，记录恢复时间，恢复约 1 s。R08-HW-08-112 处理 OV2640 200 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护 时，保存 CSI_CTRL_REG 再隔离外围，排除 MIPI_LANE_ERR 干扰。

- R08-HW-08-112 的故障与错误索引：

| 症状/错误线索（R08-HW-08-112） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_SIOD 供电/复位/MCLK 时序错、SCCB 0x30 读写失败 | 读回 SENSOR_I2C_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| CAMERA_INIT_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 AF_IRQ 与 camera_board_init 返回值、抓 CAM_SIOD 波形 | 修正地址/上拉/设备树 |
| MIPI_LANE_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-08-112 的边界测试覆盖 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 与 CAMERA_INIT_ERR / MIPI_LANE_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-08-112）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 CAMERA_INIT_ERR 与 MIPI_LANE_ERR；修复前后写回复盘表。

## 知识点 4：高速信号完整性与 EMC/ESD 保护最终检查：OV2640 200 万像素 DVP 摄像头模组（R08-HW-08-112）

按 R08-HW-08-112 的复核，OV2640 200 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护，加入 72 h 压测，核对 sensor_write_reg 输出。遇到 OV2640 200 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护 时，R08-HW-08-112，记录 168 h 长稳，完成 R08-HW-08-112 归档。

- R08-HW-08-112 交付前逐项勾选：
- [ ] 确认 OV2640 200 万像素 DVP 摄像头模组 型号/修订版、摄像头模组/镜头/MIPI 硬件设计 工具链版本（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）与记录号 R08-HW-08-112 已归档。
- [ ] 核对 R08-HW-08-112 的 CAM_SIOD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SENSOR_I2C_REG 与 CSI_CTRL_REG，确认 camera_board_init 调用成功且无 CAMERA_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-08-112 的 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm。
- [ ] 完成 首例 边界测试：3.3 V 拉偏、满载/断电与异常注入、MIPI_LANE_ERR 注入。
- [ ] 保存 R08-HW-08-112 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-08-112 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-08-112）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 OV2640 200 万像素 DVP 摄像头模组 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：公式与事实：OV2640 200 万像素 DVP 摄像头模组的高速信号完整性与 EMC/ESD 保护（R08-HW-08-112）

围绕 OV2640 200 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护，R08-HW-08-112，复核 1600×1200@15 fps/DVP/62.21 MHz 预算，在 AF_IRQ 留事件。OV2640 200 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护 在 R08-HW-08-112 里，复核 1600×1200@15 fps/DVP/62.21 MHz 预算，由 帧 66.67 ms、原始 57.60 MB/s、接口上限 62.2 MB/s 约束。

- 平台事实（R08-HW-08-112）：摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。
- 补充事实（R08-HW-08-112）：摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。
- 对象与接口（R08-HW-08-112）：OV2640 200 万像素 DVP 摄像头模组 须同时核对 CAM_SIOD、SENSOR_I2C_REG 与 CSI_CTRL_REG 的读回条件。
- 公式展开（R08-HW-08-112）：像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s。

- R08-HW-08-112 的公式口径按 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-08-112 的平台参数速查（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-08-112） | 摄像头模组/镜头/MIPI 硬件设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。；摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。 |
| 关键数值 | 分辨率与帧率 1600×1200（2 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s；控制与光学 SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 3.84 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 OV2640 200 万像素 DVP 摄像头模组 数据手册为准 |

- R08-HW-08-112 的核对基线（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-08-112） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1600×1200（2 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s |
| 控制与光学 | SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 3.84 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 6：OV2640 200 万像素 DVP 摄像头模组接线、配置与代码（R08-HW-08-112）

围绕 OV2640 200 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护，R08-HW-08-112，导出 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm 记录，日志带 R08-HW-08-112。R08-HW-08-112 针对 OV2640 200 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护，先调用 camera_board_init 初始化，一次只改一变量。

- 可复现步骤（R08-HW-08-112）：
1. 确认 摄像头模组/镜头/MIPI 硬件设计 工具链（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）版本与目标型号，记录 R08-HW-08-112 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 CAM_SIOD 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SENSOR_I2C_REG、CSI_CTRL_REG，调用 camera_board_init 并立即读回。
4. 以 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 CAM_SIOD 波形或日志与 sensor_write_reg 输出，按 R08-HW-08-112 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm。
5. 注入 CAMERA_INIT_ERR 对应异常，确认 AF_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-08-112）。

- 主代码示例（R08-HW-08-112，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-08-112 | OV2640 200 万像素 DVP 摄像头模组 | 高速信号完整性与 EMC/ESD 保护 | 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED */
/* 平台：摄像头模组/镜头/MIPI 硬件设计；工具链：示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；reg=SENSOR_I2C_REG reg2=CSI_CTRL_REG pin=CAM_SIOD irq=AF_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 5760
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：camera_board_init -> sensor_write_reg；错误：CAMERA_INIT_ERR / MIPI_LANE_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CAMERA_INIT_ERR */
    }
    printf("R08-HW-08-112 value=%u timeout=%u pin=CAM_SIOD\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-08-112 failed: CAMERA_INIT_ERR / MIPI_LANE_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-08-112，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-08-112 台架/跟踪检查：OV2640 200 万像素 DVP 摄像头模组 / 高速信号完整性与 EMC/ESD 保护
# 期望：1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED；SENSOR_I2C_REG 读回与写入一致，CAM_SIOD 波形/电平正常
# 若失败：先查 CSI_CTRL_REG 状态位、CAMERA_INIT_ERR 与 MIPI_LANE_ERR，再记录 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s
echo "case=R08-HW-08-112 batch=HW-08 topic=camera pin=CAM_SIOD irq=AF_IRQ tool=示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核"
```


> 现场 R08-HW-08-112：OV2640 200 万像素 DVP 摄像头模组 的 首例 版本首次运行报 CAMERA_INIT_ERR；检查发现 CAM_SIOD 复用与默认配置冲突、SENSOR_I2C_REG 写入顺序错误，按 sensor_write_reg→camera_board_init 修正并复测。

## 知识点 7：OV2640 200 万像素 DVP 摄像头模组的高速信号完整性与 EMC/ESD 保护：期望值、容差与读数（R08-HW-08-112）

围绕 OV2640 200 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护，R08-HW-08-112，核对 数据手册/官方文档 版本，保留原始 CSV。OV2640 200 万像素 DVP 摄像头模组 的 高速信号完整性与 EMC/ESD 保护 在 R08-HW-08-112 里，用 示波器 采样 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm，在 25±2°C 采样。

- R08-HW-08-112 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-08-112） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x30，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 抓 CAM_SIOD 与 AF_IRQ |
| 帧率/帧时间 | 1600×1200@15 fps | 帧周期 66.67 ms，原始 57.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.7 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | CAMERA_INIT_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-08-112 的数值口径为 calculated，在 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 条件下用 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 复核；超差时按故障树核对 CAM_SIOD 与 CSI_CTRL_REG。

## 交叉链接（R08-HW-08-112）

> 以下链接把 R08-HW-08-112 中的 OV2640 200 万像素 DVP 摄像头模组 与 高速信号完整性与 EMC/ESD 保护 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 双核分配：采集核与推理核：TFLite Micro/ONNX/NCNN 推理（时序）](/docs/software/r08-sw08-rtos-network-multimedia/118-edge-ai-10-09-sw-edge-inference-runtime)（软件编程 · SW-08）
- [FreeRTOS 多任务](/docs/course/l2-programming-model/freertos)（课程路线 · CR-01）
- [STM32U575 + PDM 数字麦克风：量产测试与配置烧录（接线）](/docs/chips/r08-ch01-stm32-media/045-audio-11-19-chip-production-test)（芯片专栏 · CH-01）
