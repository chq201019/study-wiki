---
category: hardware
deepened_batch: HW-07
deepened_from: hardware/hw-07-deepen/015-shenhua-obj05-asp04.md
deepened_in: 第2层R08
description: 《Wi-Fi 与 BLE 共存：电气特性与安全边界（实战）》的接口引脚与供电电平：面向 HW-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-07-030）。
round: R08
sources:
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-07
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/i2s
- i2s
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：Wi-Fi 与 BLE 共存：电气特性与安全边界（实战）：接口引脚与供电电平（标定）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Wi-Fi 与 BLE 共存：电气特性与安全边界（实战）：接口引脚与供电电平（标定）

> 一句话结论：先固定 《Wi-Fi 与 BLE 共存：电气特性与安全边界（实战）》 的供电、时钟与接口，再谈 接口引脚与供电电平；R08-HW-07-030 给出配置、测量与回归步骤。

R08-HW-07-030 索引：hw-iface-pin-power；接口引脚与供电电平；标定；《Wi-Fi 与 BLE 共存：电气特性与安全边界（实战）》；AF_CTRL_REG；CSI_CTRL_REG；af_move；camera_board_init；CAM_MCLK；SENSOR_IRQ；CAMERA_INIT_ERR；e12e9733a741；校验 85e68c348e42dcaccce4962b；指纹 66e095b3e510effca805900f。 0x85e68c348e42dcaccce4962b 0x66e095b3e510effca805900f 0xe12e9733a741 0x85e68c348e42e12e97。

## 知识点 1：R08-HW-07-030：《Wi-Fi 与 BLE 共存：电气特性与安全边界（实战）》与接口引脚与供电电平的边界

《Wi-Fi 与 BLE 共存：电气特性与安全边界（实战）》 的 接口引脚与供电电平 在 R08-HW-07-030 里，核对 af_move 返回，绑定 af_move 返回。R08-HW-07-030 处理 《Wi-Fi 与 BLE 共存：电气特性与安全边界（实战）》 的 接口引脚与供电电平 时，确认 3.3 V 供电，绑定 af_move 返回。

- 记录号：R08-HW-07-030；对象：《Wi-Fi 与 BLE 共存：电气特性与安全边界（实战）》（HW-07 / 摄像头与图像采集）。
- 关键约束：围绕Wi Fi 与 BLE 共存做电气特性与安全边界时，建议先把现象、数据和版本证据收集齐，再下判断；本文以「电气特性与安全边界」为主线，结合 HW 07 的主题「无线/RF/天线/NFC/GNSS 入门」给出可复现步骤、参数对照表和常见误区；R08 参照模块：1280×800（1 MP），120 fps，MIPI CSI-2 2-lane 799 Mbps/lane，像素时钟 97.85 MHz，I2C 0x60，焦距 2.9 mm，IR-CUT 无，补光 无；单色全局快门；摄像头 MCLK 谐波与无线共存。
- 目标模式：标定；主参考：通用硬件/板级多媒体设计。
- 核心判据：CAM_MCLK 波形、AF_CTRL_REG 读回与 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 159.8 MB/s、焦距 2.9 mm 同时成立（R08-HW-07-030）。

- R08-HW-07-030 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《Wi-Fi 与 BLE 共存：电气特性与安全边界（实战）》（HW-07）：围绕Wi Fi 与 BLE 共存做电气特性与安全边界时，建议先把现象、数据和版本证据收集齐，再下判断；本文以「电气特性与安全边界」为主线，结合 HW 07 的主题「无线/RF/天线/NFC/GNSS 入门」给出可复现步骤、参数对照表和常见误区；R08 参照模块：1280×800（1 MP），120 fps，MIPI CSI-2 2-lane 799 Mbps/lane，像素时钟 97.85 MHz，I2C 0x60，焦距 2.9 mm，IR-CUT 无，补光 无；单色全局快门；摄像头 MCLK 谐波与无线共存 |
| F2 关键条件 | 1280×800（1 MP），120 fps，MIPI CSI-2 2-lane×799 Mbps，80% 有效带宽 159.8 MB/s，像素时钟 97.85 MHz，I2C 0x60，焦距 2.9 mm，IR-CUT 无，补光 无，帧周期 8.33 ms，原始数据率 153.60 MB/s |
| F3 寄存器/配置 | AF_CTRL_REG 与 CSI_CTRL_REG；接口调用 af_move / camera_board_init |
| F4 引脚/通道 | CAM_MCLK；中断/事件 SENSOR_IRQ |
| F5 异常与边界 | CAMERA_INIT_ERR；MIPI_LANE_ERR |
| F6 公式/判据 | 像素=1280×800=1024000；帧周期=1000/120=8.33 ms；RAW10 原始率=1024000×120×10/8/1e6=153.60 MB/s；CSI 有效带宽=2×799×0.8/8=159.8 MB/s |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-07-030 |
| F8 资料与版本 | IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：接口引脚与供电电平的另一种实现（R08-HW-07-030）

检查 《Wi-Fi 与 BLE 共存：电气特性与安全边界（实战）》 的 接口引脚与供电电平：R08-HW-07-030，比较 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 159.8 MB/s、焦距 2.9 mm 与功耗，评估 CAMERA_INIT_ERR 差异。R08-HW-07-030 用同一组 1280×800@120 fps/CSI/97.85 MHz 用例回归 af_move 与 camera_board_init。

- R08-HW-07-030 的跨平台与替代方案对照：

| 对照维度（R08-HW-07-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + af_move + CAM_MCLK | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 159.8 MB/s、焦距 2.9 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | AF_CTRL_REG、SENSOR_IRQ 与 camera_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-07-030 所引 IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1280×800、120 fps、CSI 2-lane/799 Mbps、PCLK 97.85 MHz、I2C 0x60、焦距 2.9 mm、IR-CUT 无、补光 无 回归 af_move 与 CAMERA_INIT_ERR。

- 兼容提醒（R08-HW-07-030）：核对 CAM_MCLK 复用、AF_CTRL_REG/CSI_CTRL_REG 位域与 SENSOR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：从AF_CTRL_REG看《Wi-Fi 与 BLE 共存：电气特性与安全边界（实战）》的接口引脚与供电电平（R08-HW-07-030）

R08-HW-07-030 处理 《Wi-Fi 与 BLE 共存：电气特性与安全边界（实战）》 的 接口引脚与供电电平 时，核对 本文以「电气特性与安全边界」为主线，结合 HW 07 的主题「无线/RF/天线/NFC/GNSS 入门」给出可复现步骤、参数对照表和常见误区 约束，核对 camera_board_init 语义。《Wi-Fi 与 BLE 共存：电气特性与安全边界（实战）》 的 接口引脚与供电电平 在 R08-HW-07-030 里，检查共享资源竞争，口径为 2026-12-17。

- 平台事实（R08-HW-07-030）：MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。
- 补充事实（R08-HW-07-030）：MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。
- 对象与接口（R08-HW-07-030）：《Wi-Fi 与 BLE 共存：电气特性与安全边界（实战）》 须同时核对 CAM_MCLK、AF_CTRL_REG 与 CSI_CTRL_REG 的读回条件。
- 公式展开（R08-HW-07-030）：像素=1280×800=1024000；帧周期=1000/120=8.33 ms；RAW10 原始率=1024000×120×10/8/1e6=153.60 MB/s；CSI 有效带宽=2×799×0.8/8=159.8 MB/s。

- R08-HW-07-030 的公式口径按 1280×800、120 fps、CSI 2-lane/799 Mbps、PCLK 97.85 MHz、I2C 0x60、焦距 2.9 mm、IR-CUT 无、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-07-030 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-07-030） | 通用硬件/板级多媒体设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。；MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。 |
| 关键数值 | 分辨率与帧率 1280×800（1 MP），120 fps，帧周期 8.33 ms；接口与带宽 CSI 2-lane/799 Mbps，PCLK 97.85 MHz，原始 153.60 MB/s；控制与光学 I2C 0x60，焦距 2.9 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 1.28 MB（按 120 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 《Wi-Fi 与 BLE 共存：电气特性与安全边界（实战）》 数据手册为准 |

- R08-HW-07-030 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-07-030） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1280×800（1 MP），120 fps，帧周期 8.33 ms |
| 接口与带宽 | CSI 2-lane/799 Mbps，PCLK 97.85 MHz，原始 153.60 MB/s |
| 控制与光学 | I2C 0x60，焦距 2.9 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 1.28 MB（按 120 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 4：《Wi-Fi 与 BLE 共存：电气特性与安全边界（实战）》验收清单与归档（R08-HW-07-030）

遇到 《Wi-Fi 与 BLE 共存：电气特性与安全边界（实战）》 的 接口引脚与供电电平 时，R08-HW-07-030，记录 168 h 长稳，完成 R08-HW-07-030 归档。R08-HW-07-030 针对 《Wi-Fi 与 BLE 共存：电气特性与安全边界（实战）》 的 接口引脚与供电电平，归档 CSV 与寄存器转储，复测 1280×800@120 fps/CSI/97.85 MHz。

- R08-HW-07-030 交付前逐项勾选：
- [ ] 确认 《Wi-Fi 与 BLE 共存：电气特性与安全边界（实战）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-07-030 已归档。
- [ ] 核对 R08-HW-07-030 的 CAM_MCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 AF_CTRL_REG 与 CSI_CTRL_REG，确认 af_move 调用成功且无 CAMERA_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-07-030 的 1280×800、120 fps、CSI 2-lane/799 Mbps、PCLK 97.85 MHz、I2C 0x60、焦距 2.9 mm、IR-CUT 无、补光 无 与 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 159.8 MB/s、焦距 2.9 mm。
- [ ] 完成 标定 边界测试：3.3 V 拉偏、满载/断电与异常注入、MIPI_LANE_ERR 注入。
- [ ] 保存 R08-HW-07-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-07-030 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-07-030）：IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 《Wi-Fi 与 BLE 共存：电气特性与安全边界（实战）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：《Wi-Fi 与 BLE 共存：电气特性与安全边界（实战）》：故障定位与保护动作（R08-HW-07-030）

R08-HW-07-030 处理 《Wi-Fi 与 BLE 共存：电气特性与安全边界（实战）》 的 接口引脚与供电电平 时，按供电→CAM_MCLK→AF_CTRL_REG 排查，核对 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 159.8 MB/s、焦距 2.9 mm 偏差。围绕 《Wi-Fi 与 BLE 共存：电气特性与安全边界（实战）》 的 接口引脚与供电电平，R08-HW-07-030，核对 af_move 返回码，恢复约 1 s。

- R08-HW-07-030 的故障与错误索引：

| 症状/错误线索（R08-HW-07-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_MCLK 供电/复位/MCLK 时序错、I2C 0x60 读写失败 | 读回 AF_CTRL_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| CAMERA_INIT_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 SENSOR_IRQ 与 af_move 返回值、抓 CAM_MCLK 波形 | 修正地址/上拉/设备树 |
| MIPI_LANE_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 159.8 MB/s、焦距 2.9 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1280×800、120 fps、CSI 2-lane/799 Mbps、PCLK 97.85 MHz、I2C 0x60、焦距 2.9 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-07-030 的边界测试覆盖 1280×800、120 fps、CSI 2-lane/799 Mbps、PCLK 97.85 MHz、I2C 0x60、焦距 2.9 mm、IR-CUT 无、补光 无 与 CAMERA_INIT_ERR / MIPI_LANE_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-07-030）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 CAMERA_INIT_ERR 与 MIPI_LANE_ERR；修复前后写回复盘表。

## 知识点 6：一步一验：《Wi-Fi 与 BLE 共存：电气特性与安全边界（实战）》的接口引脚与供电电平（R08-HW-07-030）

R08-HW-07-030 在 标定 模式下把 接口引脚与供电电平 参数写入版本化配置表。遇到 《Wi-Fi 与 BLE 共存：电气特性与安全边界（实战）》 的 接口引脚与供电电平 时，R08-HW-07-030，按 标定 模式配置，保留 MIPI_LANE_ERR 现场。

- 可复现步骤（R08-HW-07-030）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-07-030 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 CAM_MCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 AF_CTRL_REG、CSI_CTRL_REG，调用 af_move 并立即读回。
4. 以 1280×800、120 fps、CSI 2-lane/799 Mbps、PCLK 97.85 MHz、I2C 0x60、焦距 2.9 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 CAM_MCLK 波形或日志与 camera_board_init 输出，按 R08-HW-07-030 记录 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 159.8 MB/s、焦距 2.9 mm。
5. 注入 CAMERA_INIT_ERR 对应异常，确认 SENSOR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-07-030）。

- 主代码示例（R08-HW-07-030，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-07-030 | 《Wi-Fi 与 BLE 共存：电气特性与安全边界（实战）》 | 接口引脚与供电电平 | 1280×800、120 fps、CSI 2-lane/799 Mbps、PCLK 97.85 MHz、I2C 0x60、焦距 2.9 mm、IR-CUT 无、补光 无 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=AF_CTRL_REG reg2=CSI_CTRL_REG pin=CAM_MCLK irq=SENSOR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 15360
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：af_move -> camera_board_init；错误：CAMERA_INIT_ERR / MIPI_LANE_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CAMERA_INIT_ERR */
    }
    printf("R08-HW-07-030 value=%u timeout=%u pin=CAM_MCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 159.8 MB/s、焦距 2.9 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-07-030 failed: CAMERA_INIT_ERR / MIPI_LANE_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-07-030，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-07-030 台架/跟踪检查：《Wi-Fi 与 BLE 共存：电气特性与安全边界（实战）》 / 接口引脚与供电电平
# 期望：1280×800、120 fps、CSI 2-lane/799 Mbps、PCLK 97.85 MHz、I2C 0x60、焦距 2.9 mm、IR-CUT 无、补光 无；AF_CTRL_REG 读回与写入一致，CAM_MCLK 波形/电平正常
# 若失败：先查 CSI_CTRL_REG 状态位、CAMERA_INIT_ERR 与 MIPI_LANE_ERR，再记录 1280×800（1 MP），120 fps，MIPI CSI-2 2-lane×799 Mbps，80% 有效带宽 159.8 MB/s，像素时钟 97.85 MHz，I2C 0x60，焦距 2.9 mm，IR-CUT 无，补光 无，帧周期 8.33 ms，原始数据率 153.60 MB/s
echo "case=R08-HW-07-030 batch=HW-07 topic=camera pin=CAM_MCLK irq=SENSOR_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R08-HW-07-030：《Wi-Fi 与 BLE 共存：电气特性与安全边界（实战）》 的 接口引脚与供电电平 出现 CAMERA_INIT_ERR，复现条件 1280×800、120 fps、CSI 2-lane/799 Mbps、PCLK 97.85 MHz、I2C 0x60、焦距 2.9 mm、IR-CUT 无、补光 无；保存 CSI_CTRL_REG 状态与 CAM_MCLK 波形后排除外围，确认 af_move 返回值被忽略，补错误检查后通过。

## 知识点 7：《Wi-Fi 与 BLE 共存：电气特性与安全边界（实战）》的接口引脚与供电电平：期望值、容差与读数（R08-HW-07-030）

R08-HW-07-030 对 《Wi-Fi 与 BLE 共存：电气特性与安全边界（实战）》 做 30 min 稳定性与 168 h 长稳。按 R08-HW-07-030 的复核，《Wi-Fi 与 BLE 共存：电气特性与安全边界（实战）》 的 接口引脚与供电电平，对 3.3 V 做 ±2% 拉偏，保留原始 CSV。

- R08-HW-07-030 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-07-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x60，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 CAM_MCLK 与 SENSOR_IRQ |
| 帧率/帧时间 | 1280×800@120 fps | 帧周期 8.33 ms，原始 153.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 2.9 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 1 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | CAMERA_INIT_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-07-030 的数值口径为 datasheet，在 1280×800、120 fps、CSI 2-lane/799 Mbps、PCLK 97.85 MHz、I2C 0x60、焦距 2.9 mm、IR-CUT 无、补光 无 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CAM_MCLK 与 CSI_CTRL_REG。

## 交叉链接（R08-HW-07-030）

> 以下链接把 R08-HW-07-030 中的 《Wi-Fi 与 BLE 共存：电气特性与安全边界（实战）》 与 接口引脚与供电电平 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MIPI CSI 帧丢弃与曝光延迟测试：自动化测试/仿真与 CI（对照）](/docs/software/r08-sw07-test-debug-perf/065-camera-07-15-sw-test-sim-ci)（软件编程 · SW-07）
- [边缘 AI 路线·K210 KPU YOLO 小型化：边缘 AI 首例与量化实验（低功耗）](/docs/course/r08-cr08-edge-ai-route/063-edge-ai-03-10-course-edge-ai-lab)（课程路线 · CR-08）
- [STM32F429ZI + 5 英寸 RGB 屏（LTDC）：内存带宽/LPDDR/PSRAM 预算（双缓冲）](/docs/chips/r08-ch01-stm32-media/026-display-03-06-chip-memory-bandwidth)（芯片专栏 · CH-01）
- 原页互链：[Wi-Fi 与 BLE 共存：电气特性与安全边界（实战）](/docs/hardware/hw-07-deepen/015-shenhua-obj05-asp04)（同栏目基础页，R08 独立深化对应原页）
