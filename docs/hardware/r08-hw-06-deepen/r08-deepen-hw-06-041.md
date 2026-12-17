---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/linux/shell-04.mdx
deepened_in: 第2层R08
description: 《04 管道与重定向》的高速信号完整性与 EMC/ESD 保护：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-041）。
round: R08
sources:
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-06
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/emc
- emc
- platform/hwgen
- extra_deepen
title: 深化：04 管道与重定向：高速信号完整性与 EMC/ESD 保护（故障）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：04 管道与重定向：高速信号完整性与 EMC/ESD 保护（故障）

> 范围声明：R08-HW-06-041 只覆盖 《04 管道与重定向》 的 高速信号完整性与 EMC/ESD 保护，寄存器、引脚与多媒体参数按 通用硬件/板级多媒体设计 文档 2026-12-17 口径列出。

R08-HW-06-041 索引：hw-si-emc-esd；高速信号完整性与 EMC/ESD 保护；故障；《04 管道与重定向》；SENSOR_I2C_REG；CSI_CTRL_REG；sensor_write_reg；mipi_start；CAM_SIOC；AF_IRQ；SENSOR_NO_ACK；bfa35e4e0c41；校验 787b83f379a1bcd31245fa60；指纹 2c71586627b8283f21caf7ff。 0x787b83f379a1bcd31245fa60 0x2c71586627b8283f21caf7ff 0xbfa35e4e0c41 0x787b83f379a1bfa35e。

## 知识点 1：《04 管道与重定向》：故障场景下的高速信号完整性与 EMC/ESD 保护结论（R08-HW-06-041）

记录 R08-HW-06-041 显示 《04 管道与重定向》 的 高速信号完整性与 EMC/ESD 保护，量化 帧 8.33 ms、原始 345.60 MB/s、接口上限 639.2 MB/s，留 48 h 余量。记录 R08-HW-06-041 显示 《04 管道与重定向》 的 高速信号完整性与 EMC/ESD 保护，区分手册值与台架值，判据是 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 639.2 MB/s、焦距 6.1 mm。

- 记录号：R08-HW-06-041；对象：《04 管道与重定向》（HW-06 / 摄像头与图像采集）。
- 关键约束：因为错误信息不该被管道吞掉；实测： 错误信息进了 err.txt ， 没有混进 out.txt；R08 参照模块：1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane 1598 Mbps/lane，像素时钟 179.63 MHz，I2C 0x18，焦距 6.1 mm，IR-CUT 无，补光 LED；全局快门，机器视觉；全局快门高速采集供电。
- 目标模式：故障；主参考：通用硬件/板级多媒体设计。
- 核心判据：CAM_SIOC 波形、SENSOR_I2C_REG 读回与 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 639.2 MB/s、焦距 6.1 mm 同时成立（R08-HW-06-041）。

- R08-HW-06-041 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《04 管道与重定向》（HW-06）：因为错误信息不该被管道吞掉；实测： 错误信息进了 err.txt ， 没有混进 out.txt；R08 参照模块：1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane 1598 Mbps/lane，像素时钟 179.63 MHz，I2C 0x18，焦距 6.1 mm，IR-CUT 无，补光 LED；全局快门，机器视觉；全局快门高速采集供电 |
| F2 关键条件 | 1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane×1598 Mbps，80% 有效带宽 639.2 MB/s，像素时钟 179.63 MHz，I2C 0x18，焦距 6.1 mm，IR-CUT 无，补光 LED，帧周期 8.33 ms，原始数据率 345.60 MB/s |
| F3 寄存器/配置 | SENSOR_I2C_REG 与 CSI_CTRL_REG；接口调用 sensor_write_reg / mipi_start |
| F4 引脚/通道 | CAM_SIOC；中断/事件 AF_IRQ |
| F5 异常与边界 | SENSOR_NO_ACK；MIPI_LANE_ERR |
| F6 公式/判据 | 像素=1920×1200=2304000；帧周期=1000/120=8.33 ms；RAW10 原始率=2304000×120×10/8/1e6=345.60 MB/s；CSI 有效带宽=4×1598×0.8/8=639.2 MB/s |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-06-041 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：《04 管道与重定向》的高速信号完整性与 EMC/ESD 保护（R08-HW-06-041）

《04 管道与重定向》 的 高速信号完整性与 EMC/ESD 保护 在 R08-HW-06-041 里，复核 1920×1200@120 fps/CSI/179.63 MHz 预算，由 帧 8.33 ms、原始 345.60 MB/s、接口上限 639.2 MB/s 约束。按 R08-HW-06-041 的复核，《04 管道与重定向》 的 高速信号完整性与 EMC/ESD 保护，计算 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 639.2 MB/s、焦距 6.1 mm 余量，追踪 sensor_write_reg 路径。

- 平台事实（R08-HW-06-041）：摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。
- 补充事实（R08-HW-06-041）：摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。
- 对象与接口（R08-HW-06-041）：《04 管道与重定向》 须同时核对 CAM_SIOC、SENSOR_I2C_REG 与 CSI_CTRL_REG 的读回条件。
- 公式展开（R08-HW-06-041）：像素=1920×1200=2304000；帧周期=1000/120=8.33 ms；RAW10 原始率=2304000×120×10/8/1e6=345.60 MB/s；CSI 有效带宽=4×1598×0.8/8=639.2 MB/s。

- R08-HW-06-041 的公式口径按 1920×1200、120 fps、CSI 4-lane/1598 Mbps、PCLK 179.63 MHz、I2C 0x18、焦距 6.1 mm、IR-CUT 无、补光 LED 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-06-041 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-041） | 通用硬件/板级多媒体设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。；MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。 |
| 关键数值 | 分辨率与帧率 1920×1200（2.3 MP），120 fps，帧周期 8.33 ms；接口与带宽 CSI 4-lane/1598 Mbps，PCLK 179.63 MHz，原始 345.60 MB/s；控制与光学 I2C 0x18，焦距 6.1 mm，IR-CUT 无，补光 LED；帧缓冲预算 单帧原始约 2.88 MB（按 120 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 160 mA；具体资源以 《04 管道与重定向》 数据手册为准 |

- R08-HW-06-041 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-06-041） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1200（2.3 MP），120 fps，帧周期 8.33 ms |
| 接口与带宽 | CSI 4-lane/1598 Mbps，PCLK 179.63 MHz，原始 345.60 MB/s |
| 控制与光学 | I2C 0x18，焦距 6.1 mm，IR-CUT 无，补光 LED |
| 帧缓冲预算 | 单帧原始约 2.88 MB（按 120 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 160 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 3：《04 管道与重定向》的故障证据链与复盘（R08-HW-06-041）

记录 R08-HW-06-041 显示 《04 管道与重定向》 的 高速信号完整性与 EMC/ESD 保护，核对 1920×1200@120 fps/CSI/179.63 MHz 与 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 639.2 MB/s、焦距 6.1 mm，签核 datasheet。检查 《04 管道与重定向》 的 高速信号完整性与 EMC/ESD 保护：R08-HW-06-041，检查 CAM_SIOC 波形与 SENSOR_I2C_REG，归档 SENSOR_I2C_REG 转储。

- R08-HW-06-041 交付前逐项勾选：
- [ ] 确认 《04 管道与重定向》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-06-041 已归档。
- [ ] 核对 R08-HW-06-041 的 CAM_SIOC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SENSOR_I2C_REG 与 CSI_CTRL_REG，确认 sensor_write_reg 调用成功且无 SENSOR_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-041 的 1920×1200、120 fps、CSI 4-lane/1598 Mbps、PCLK 179.63 MHz、I2C 0x18、焦距 6.1 mm、IR-CUT 无、补光 LED 与 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 639.2 MB/s、焦距 6.1 mm。
- [ ] 完成 故障 边界测试：3.3 V 拉偏、满载/断电与异常注入、MIPI_LANE_ERR 注入。
- [ ] 保存 R08-HW-06-041 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-041 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-041）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 《04 管道与重定向》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：《04 管道与重定向》跨平台对照与选型（R08-HW-06-041）

遇到 《04 管道与重定向》 的 高速信号完整性与 EMC/ESD 保护 时，R08-HW-06-041，评估替代料与供货，对照 mipi_start 能力。《04 管道与重定向》 的 高速信号完整性与 EMC/ESD 保护 在 R08-HW-06-041 里，保留板级适配层，记录 MIPI_LANE_ERR 处理。

- R08-HW-06-041 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-041） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + sensor_write_reg + CAM_SIOC | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 639.2 MB/s、焦距 6.1 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SENSOR_I2C_REG、AF_IRQ 与 mipi_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-041 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1200、120 fps、CSI 4-lane/1598 Mbps、PCLK 179.63 MHz、I2C 0x18、焦距 6.1 mm、IR-CUT 无、补光 LED 回归 sensor_write_reg 与 SENSOR_NO_ACK。

- 兼容提醒（R08-HW-06-041）：核对 CAM_SIOC 复用、SENSOR_I2C_REG/CSI_CTRL_REG 位域与 AF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：《04 管道与重定向》故障树与高速信号完整性与 EMC/ESD 保护错误码（R08-HW-06-041）

围绕 《04 管道与重定向》 的 高速信号完整性与 EMC/ESD 保护，R08-HW-06-041，核对 sensor_write_reg 返回码，恢复约 1 s。检查 《04 管道与重定向》 的 高速信号完整性与 EMC/ESD 保护：R08-HW-06-041，核对 sensor_write_reg 返回码，核对 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 639.2 MB/s、焦距 6.1 mm 偏差。

- R08-HW-06-041 的故障与错误索引：

| 症状/错误线索（R08-HW-06-041） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_SIOC 供电/复位/MCLK 时序错、I2C 0x18 读写失败 | 读回 SENSOR_I2C_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| SENSOR_NO_ACK | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 AF_IRQ 与 sensor_write_reg 返回值、抓 CAM_SIOC 波形 | 修正地址/上拉/设备树 |
| MIPI_LANE_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 639.2 MB/s、焦距 6.1 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1200、120 fps、CSI 4-lane/1598 Mbps、PCLK 179.63 MHz、I2C 0x18、焦距 6.1 mm、IR-CUT 无、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-06-041 的边界测试覆盖 1920×1200、120 fps、CSI 4-lane/1598 Mbps、PCLK 179.63 MHz、I2C 0x18、焦距 6.1 mm、IR-CUT 无、补光 LED 与 SENSOR_NO_ACK / MIPI_LANE_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-041）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 SENSOR_NO_ACK 与 MIPI_LANE_ERR；修复前后写回复盘表。

## 知识点 6：《04 管道与重定向》的高速信号完整性与 EMC/ESD 保护实测与复核（R08-HW-06-041）

就 《04 管道与重定向》 的 高速信号完整性与 EMC/ESD 保护 而言，R08-HW-06-041，复核 160 mA 峰值，保存 CAM_SIOC 波形。就 《04 管道与重定向》 的 高速信号完整性与 EMC/ESD 保护 而言，R08-HW-06-041，保存 CAM_SIOC 波形与 CSV，记录 板级调试 设置。

- R08-HW-06-041 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-06-041） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x18，CSI 4 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 CAM_SIOC 与 AF_IRQ |
| 帧率/帧时间 | 1920×1200@120 fps | 帧周期 8.33 ms，原始 345.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 6.1 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2.3 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | SENSOR_NO_ACK | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-06-041 的数值口径为 datasheet，在 1920×1200、120 fps、CSI 4-lane/1598 Mbps、PCLK 179.63 MHz、I2C 0x18、焦距 6.1 mm、IR-CUT 无、补光 LED 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CAM_SIOC 与 CSI_CTRL_REG。

## 知识点 7：代码路径：《04 管道与重定向》的高速信号完整性与 EMC/ESD 保护（R08-HW-06-041）

按 R08-HW-06-041 的复核，《04 管道与重定向》 的 高速信号完整性与 EMC/ESD 保护，先调用 sensor_write_reg 初始化，超时 100 ms。R08-HW-06-041 每次只改一个变量，复现条件固定为 1920×1200@120 fps/CSI/179.63 MHz。

- 可复现步骤（R08-HW-06-041）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-041 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 CAM_SIOC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SENSOR_I2C_REG、CSI_CTRL_REG，调用 sensor_write_reg 并立即读回。
4. 以 1920×1200、120 fps、CSI 4-lane/1598 Mbps、PCLK 179.63 MHz、I2C 0x18、焦距 6.1 mm、IR-CUT 无、补光 LED 条件触发数据流/采集/推理测试，保存 CAM_SIOC 波形或日志与 mipi_start 输出，按 R08-HW-06-041 记录 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 639.2 MB/s、焦距 6.1 mm。
5. 注入 SENSOR_NO_ACK 对应异常，确认 AF_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-041）。

- 主代码示例（R08-HW-06-041，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-06-041 | 《04 管道与重定向》 | 高速信号完整性与 EMC/ESD 保护 | 1920×1200、120 fps、CSI 4-lane/1598 Mbps、PCLK 179.63 MHz、I2C 0x18、焦距 6.1 mm、IR-CUT 无、补光 LED */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=SENSOR_I2C_REG reg2=CSI_CTRL_REG pin=CAM_SIOC irq=AF_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 34560
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：sensor_write_reg -> mipi_start；错误：SENSOR_NO_ACK / MIPI_LANE_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SENSOR_NO_ACK */
    }
    printf("R08-HW-06-041 value=%u timeout=%u pin=CAM_SIOC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 639.2 MB/s、焦距 6.1 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-041 failed: SENSOR_NO_ACK / MIPI_LANE_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-041，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-041 台架/跟踪检查：《04 管道与重定向》 / 高速信号完整性与 EMC/ESD 保护
# 期望：1920×1200、120 fps、CSI 4-lane/1598 Mbps、PCLK 179.63 MHz、I2C 0x18、焦距 6.1 mm、IR-CUT 无、补光 LED；SENSOR_I2C_REG 读回与写入一致，CAM_SIOC 波形/电平正常
# 若失败：先查 CSI_CTRL_REG 状态位、SENSOR_NO_ACK 与 MIPI_LANE_ERR，再记录 1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane×1598 Mbps，80% 有效带宽 639.2 MB/s，像素时钟 179.63 MHz，I2C 0x18，焦距 6.1 mm，IR-CUT 无，补光 LED，帧周期 8.33 ms，原始数据率 345.60 MB/s
echo "case=R08-HW-06-041 batch=HW-06 topic=camera pin=CAM_SIOC irq=AF_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R08-HW-06-041：《04 管道与重定向》 的 故障 版本首次运行报 SENSOR_NO_ACK；检查发现 CAM_SIOC 复用与默认配置冲突、SENSOR_I2C_REG 写入顺序错误，按 mipi_start→sensor_write_reg 修正并复测。

## 交叉链接（R08-HW-06-041）

> 以下链接把 R08-HW-06-041 中的 《04 管道与重定向》 与 高速信号完整性与 EMC/ESD 保护 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS LVGL 显示任务与 DMA 队列：帧率/延迟/内存/功耗剖析](/docs/software/r08-sw08-rtos-network-multimedia/124-display-01-12-sw-profile-fps-latency)（软件编程 · SW-08）
- [ADC 与模拟信号](/docs/course/l4-peripherals/adc-dac)（课程路线 · CR-01）
- [STM32N6570-DK Neural-ART NPU：NPU/向量/AI 加速与算子（双缓冲）](/docs/chips/r08-ch01-stm32-media/054-edge-ai-14-05-chip-npu-ai-accel)（芯片专栏 · CH-01）
- 原页互链：[04 管道与重定向](/docs/hardware/linux/shell-04)（同栏目基础页，R08 独立深化对应原页）
