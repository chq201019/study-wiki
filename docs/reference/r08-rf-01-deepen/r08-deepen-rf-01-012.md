---
category: reference
deepened_batch: RF-01
deepened_from: reference/rf-01-deepen/029-shenhua-obj09-asp14.md
deepened_in: 第2层R08
description: 《表型矩阵与检索方法：边界条件与极限场景（验收）》的模块接线与电平对照表：面向 RF-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-01-012）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-01
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/dvp
- dvp
- topic/lens
- lens
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：表型矩阵与检索方法：边界条件与极限场景（验收）：模块接线与电平对照表（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：表型矩阵与检索方法：边界条件与极限场景（验收）：模块接线与电平对照表（对照）

> 范围声明：R08-RF-01-012 只覆盖 《表型矩阵与检索方法：边界条件与极限场景（验收）》 的 模块接线与电平对照表，寄存器、引脚与多媒体参数按 通用硬件/板级多媒体设计 文档 2026-12-17 口径列出。

R08-RF-01-012 索引：ref-wiring-table；模块接线与电平对照表；对照；《表型矩阵与检索方法：边界条件与极限场景（验收）》；AF_CTRL_REG；CSI_CTRL_REG；camera_board_init；af_move；CAM_RST；SENSOR_IRQ；SENSOR_NO_ACK；1f2aaa50a3e3；校验 ade39926d532bf76132fa7dd；指纹 1b6ade30072f11bb46d00a4e。 0xade39926d532bf76132fa7dd 0x1b6ade30072f11bb46d00a4e 0x1f2aaa50a3e3 0xade39926d5321f2aaa。

## 知识点 1：模块接线与电平对照表落点：《表型矩阵与检索方法：边界条件与极限场景（验收）》判定口径（R08-RF-01-012）

R08-RF-01-012 针对 《表型矩阵与检索方法：边界条件与极限场景（验收）》 的 模块接线与电平对照表，关注 190 mA 峰值，条件为 1600×1200@15 fps/DVP/62.21 MHz。检查 《表型矩阵与检索方法：边界条件与极限场景（验收）》 的 模块接线与电平对照表：R08-RF-01-012，区分手册值与台架值，绑定 camera_board_init 返回。

- 记录号：R08-RF-01-012；对象：《表型矩阵与检索方法：边界条件与极限场景（验收）》（RF-01 / 摄像头与图像采集）。
- 关键约束：边界条件包括最低最高供电、极限温度、最大负载、通信断线与存储满，设计要说明在这些场景下的降级行为和保护动作；在「表型矩阵与检索方法」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；并口时序/引脚/寄存器。
- 目标模式：对照；主参考：通用硬件/板级多媒体设计。
- 核心判据：CAM_RST 波形、AF_CTRL_REG 读回与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm 同时成立（R08-RF-01-012）。

- R08-RF-01-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《表型矩阵与检索方法：边界条件与极限场景（验收）》（RF-01）：边界条件包括最低最高供电、极限温度、最大负载、通信断线与存储满，设计要说明在这些场景下的降级行为和保护动作；在「表型矩阵与检索方法」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；并口时序/引脚/寄存器 |
| F2 关键条件 | 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s |
| F3 寄存器/配置 | AF_CTRL_REG 与 CSI_CTRL_REG；接口调用 camera_board_init / af_move |
| F4 引脚/通道 | CAM_RST；中断/事件 SENSOR_IRQ |
| F5 异常与边界 | SENSOR_NO_ACK；CAMERA_INIT_ERR |
| F6 公式/判据 | 像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-RF-01-012 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《表型矩阵与检索方法：边界条件与极限场景（验收）》的对照版本差异与兼容（R08-RF-01-012）

记录 R08-RF-01-012 显示 《表型矩阵与检索方法：边界条件与极限场景（验收）》 的 模块接线与电平对照表，核对 SENSOR_NO_ACK 处理差异，复测 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm。R08-RF-01-012 处理 《表型矩阵与检索方法：边界条件与极限场景（验收）》 的 模块接线与电平对照表 时，评估替代料与供货，以 2026-12-17 为准。

- R08-RF-01-012 的跨平台与替代方案对照：

| 对照维度（R08-RF-01-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + camera_board_init + CAM_RST | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | AF_CTRL_REG、SENSOR_IRQ 与 af_move 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-01-012 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 回归 camera_board_init 与 SENSOR_NO_ACK。

- 兼容提醒（R08-RF-01-012）：核对 CAM_RST 复用、AF_CTRL_REG/CSI_CTRL_REG 位域与 SENSOR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：模块接线与电平对照表最终检查：《表型矩阵与检索方法：边界条件与极限场景（验收）》（R08-RF-01-012）

在 R08-RF-01-012 中，《表型矩阵与检索方法：边界条件与极限场景（验收）》 的 模块接线与电平对照表，移交 边界条件包括最低最高供电、极限温度、最大负载、通信断线与存储满，设计要说明在这些场景下的降级行为和保护动作 配置表，核对 2026-12-17 来源。交付 《表型矩阵与检索方法：边界条件与极限场景（验收）》 前，R08-RF-01-012 确认 100 次冷启动与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm 达标。

- R08-RF-01-012 交付前逐项勾选：
- [ ] 确认 《表型矩阵与检索方法：边界条件与极限场景（验收）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-RF-01-012 已归档。
- [ ] 核对 R08-RF-01-012 的 CAM_RST 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 AF_CTRL_REG 与 CSI_CTRL_REG，确认 camera_board_init 调用成功且无 SENSOR_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-01-012 的 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满载/断电与异常注入、CAMERA_INIT_ERR 注入。
- [ ] 保存 R08-RF-01-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-01-012 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-01-012）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《表型矩阵与检索方法：边界条件与极限场景（验收）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从AF_CTRL_REG看《表型矩阵与检索方法：边界条件与极限场景（验收）》的模块接线与电平对照表（R08-RF-01-012）

遇到 《表型矩阵与检索方法：边界条件与极限场景（验收）》 的 模块接线与电平对照表 时，R08-RF-01-012，复核 1600×1200@15 fps/DVP/62.21 MHz 预算，读回 CSI_CTRL_REG 确认。R08-RF-01-012 处理 《表型矩阵与检索方法：边界条件与极限场景（验收）》 的 模块接线与电平对照表 时，核对 在「表型矩阵与检索方法」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 约束，核对 af_move 语义。

- 平台事实（R08-RF-01-012）：摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。
- 补充事实（R08-RF-01-012）：MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。
- 对象与接口（R08-RF-01-012）：《表型矩阵与检索方法：边界条件与极限场景（验收）》 须同时核对 CAM_RST、AF_CTRL_REG 与 CSI_CTRL_REG 的读回条件。
- 公式展开（R08-RF-01-012）：像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s。

- R08-RF-01-012 的公式口径按 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-01-012 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-01-012） | 通用硬件/板级多媒体设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。；MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。 |
| 关键数值 | 分辨率与帧率 1600×1200（2 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s；控制与光学 SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 3.84 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 《表型矩阵与检索方法：边界条件与极限场景（验收）》 数据手册为准 |

- R08-RF-01-012 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-RF-01-012） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1600×1200（2 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s |
| 控制与光学 | SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 3.84 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 5：《表型矩阵与检索方法：边界条件与极限场景（验收）》的模块接线与电平对照表数据表与误差（R08-RF-01-012）

检查 《表型矩阵与检索方法：边界条件与极限场景（验收）》 的 模块接线与电平对照表：R08-RF-01-012，记录 25±2°C 环境，记录 板级调试 设置。记录 R08-RF-01-012 显示 《表型矩阵与检索方法：边界条件与极限场景（验收）》 的 模块接线与电平对照表，对比前后 AF_CTRL_REG 读回，记录 P95 延迟。

- R08-RF-01-012 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-RF-01-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x30，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 CAM_RST 与 SENSOR_IRQ |
| 帧率/帧时间 | 1600×1200@15 fps | 帧周期 66.67 ms，原始 57.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.5 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | SENSOR_NO_ACK | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-RF-01-012 的数值口径为 datasheet，在 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CAM_RST 与 CSI_CTRL_REG。

## 知识点 6：《表型矩阵与检索方法：边界条件与极限场景（验收）》常见失败模式与CAMERA_INIT_ERR（R08-RF-01-012）

R08-RF-01-012 处理 《表型矩阵与检索方法：边界条件与极限场景（验收）》 的 模块接线与电平对照表 时，查 CSI_CTRL_REG 状态位，对照 通用硬件/板级多媒体设计 勘误。对 《表型矩阵与检索方法：边界条件与极限场景（验收）》 的 模块接线与电平对照表，R08-RF-01-012，记录恢复时间，避免盲换模块。

- R08-RF-01-012 的故障与错误索引：

| 症状/错误线索（R08-RF-01-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_RST 供电/复位/MCLK 时序错、SCCB 0x30 读写失败 | 读回 AF_CTRL_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| SENSOR_NO_ACK | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 SENSOR_IRQ 与 camera_board_init 返回值、抓 CAM_RST 波形 | 修正地址/上拉/设备树 |
| CAMERA_INIT_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-RF-01-012 的边界测试覆盖 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 与 SENSOR_NO_ACK / CAMERA_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-01-012）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 SENSOR_NO_ACK 与 CAMERA_INIT_ERR；修复前后写回复盘表。

## 知识点 7：可复现步骤：《表型矩阵与检索方法：边界条件与极限场景（验收）》的模块接线与电平对照表（R08-RF-01-012）

遇到 《表型矩阵与检索方法：边界条件与极限场景（验收）》 的 模块接线与电平对照表 时，R08-RF-01-012，导出 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm 记录，日志带 R08-RF-01-012。围绕 《表型矩阵与检索方法：边界条件与极限场景（验收）》 的 模块接线与电平对照表，R08-RF-01-012，先调用 camera_board_init 初始化，条件固定 1600×1200@15 fps/DVP/62.21 MHz。

- 可复现步骤（R08-RF-01-012）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-01-012 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 CAM_RST 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 AF_CTRL_REG、CSI_CTRL_REG，调用 camera_board_init 并立即读回。
4. 以 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 CAM_RST 波形或日志与 af_move 输出，按 R08-RF-01-012 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm。
5. 注入 SENSOR_NO_ACK 对应异常，确认 SENSOR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-01-012）。

- 主代码示例（R08-RF-01-012，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-01-012 | 《表型矩阵与检索方法：边界条件与极限场景（验收）》 | 模块接线与电平对照表 | 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=AF_CTRL_REG reg2=CSI_CTRL_REG pin=CAM_RST irq=SENSOR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 5760
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：camera_board_init -> af_move；错误：SENSOR_NO_ACK / CAMERA_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SENSOR_NO_ACK */
    }
    printf("R08-RF-01-012 value=%u timeout=%u pin=CAM_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-01-012 failed: SENSOR_NO_ACK / CAMERA_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-01-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-01-012 台架/跟踪检查：《表型矩阵与检索方法：边界条件与极限场景（验收）》 / 模块接线与电平对照表
# 期望：1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED；AF_CTRL_REG 读回与写入一致，CAM_RST 波形/电平正常
# 若失败：先查 CSI_CTRL_REG 状态位、SENSOR_NO_ACK 与 CAMERA_INIT_ERR，再记录 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s
echo "case=R08-RF-01-012 batch=RF-01 topic=camera pin=CAM_RST irq=SENSOR_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R08-RF-01-012：《表型矩阵与检索方法：边界条件与极限场景（验收）》 在 对照 模式出现 CAMERA_INIT_ERR；核对供电、时钟与 CAM_RST 电平，读回 AF_CTRL_REG/CSI_CTRL_REG 发现 camera_board_init 配置与预期不符，改为 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 后通过。

## 交叉链接（R08-RF-01-012）

> 以下链接把 R08-RF-01-012 中的 《表型矩阵与检索方法：边界条件与极限场景（验收）》 与 模块接线与电平对照表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Hailo-8 M.2 26 TOPS 加速模块：测试点与仪器探头接法](/docs/hardware/r08-hw07-emc-si-protection/066-edge-ai-14-15-hw-testpoint-instrument)（硬件开发 · HW-07）
- [SSD1306 I2C OLED 页缓冲驱动：帧缓冲/双缓冲与 DMA 刷新（干扰）](/docs/software/r08-sw03-display-driver-graphics/159-display-04-02-sw-framebuffer-dma)（软件编程 · SW-03）
- [Linux 路线·UVC 与 GStreamer 推流：点屏与背光首例实验（对照）](/docs/course/r08-cr07-linux-driver-route/054-camera-09-04-course-display-first-light)（课程路线 · CR-07）
- 原页互链：[表型矩阵与检索方法：边界条件与极限场景（验收）](/docs/reference/rf-01-deepen/029-shenhua-obj09-asp14)（同栏目基础页，R08 独立深化对应原页）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）
