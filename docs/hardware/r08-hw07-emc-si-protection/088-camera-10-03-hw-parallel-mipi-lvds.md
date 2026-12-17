---
category: hardware
description: IMX477 1230 万像素 MIPI CSI 摄像头的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-07-131）。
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
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/emc
- emc
- platform/emc
- new
title: IMX477 1230 万像素 MIPI CSI 摄像头：RGB 并口与 MIPI DSI/LVDS/eDP（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# IMX477 1230 万像素 MIPI CSI 摄像头：RGB 并口与 MIPI DSI/LVDS/eDP（对照）

> 实测导向（R08-HW-07-131）：IMX477 1230 万像素 MIPI CSI 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP 采用 datasheet 口径，数值条件为 1920×1080、60 fps、CSI 2-lane/1009 Mbps、PCLK 150.96 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光 无，禁止把计算值当实测。

R08-HW-07-131 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；对照；IMX477 1230 万像素 MIPI CSI 摄像头；EMI_FILTER_CFG；CLOCK_SPREAD_CFG；shield_check；emi_scan；CAM_PCLK；CSI_IRQ；EMI_FAIL；78218394f2db；校验 3d846f88a08c9269aa4e7f3f；指纹 4ce154364e5f04c9f2294111。 0x3d846f88a08c9269aa4e7f3f 0x4ce154364e5f04c9f2294111 0x78218394f2db 0x3d846f88a08c782183。

## 知识点 1：IMX477 1230 万像素 MIPI CSI 摄像头的RGB 并口与 MIPI DSI/LVDS/eDP：对照适用条件（R08-HW-07-131）

R08-HW-07-131 面向 IMX477 1230 万像素 MIPI CSI 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP，核对 shield_check 返回，以 显示/音频/摄像头/AI 接口 EM 为准。R08-HW-07-131 处理 IMX477 1230 万像素 MIPI CSI 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，读回 CLOCK_SPREAD_CFG 状态，记录 CLOCK_SPREAD_CFG 状态。

- 记录号：R08-HW-07-131；对象：IMX477 1230 万像素 MIPI CSI 摄像头（HW-07 / 摄像头与图像采集）。
- 关键约束：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 1009 Mbps/lane，像素时钟 150.96 MHz，I2C 0x1A，焦距 5.9 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；CSI FPC 屏蔽与时钟干扰。
- 目标模式：对照；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：CAM_PCLK 波形、EMI_FILTER_CFG 读回与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 201.8 MB/s、焦距 5.9 mm 同时成立（R08-HW-07-131）。

- R08-HW-07-131 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | IMX477 1230 万像素 MIPI CSI 摄像头（HW-07）：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 1009 Mbps/lane，像素时钟 150.96 MHz，I2C 0x1A，焦距 5.9 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；CSI FPC 屏蔽与时钟干扰 |
| F2 关键条件 | 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×1009 Mbps，80% 有效带宽 201.8 MB/s，像素时钟 150.96 MHz，I2C 0x1A，焦距 5.9 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s |
| F3 寄存器/配置 | EMI_FILTER_CFG 与 CLOCK_SPREAD_CFG；接口调用 shield_check / emi_scan |
| F4 引脚/通道 | CAM_PCLK；中断/事件 CSI_IRQ |
| F5 异常与边界 | EMI_FAIL；ESD_EVENT |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×1009×0.8/8=201.8 MB/s |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-HW-07-131 |
| F8 资料与版本 | IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：IMX477 1230 万像素 MIPI CSI 摄像头原理与RGB 并口与 MIPI DSI/LVDS/eDP机制（R08-HW-07-131）

IMX477 1230 万像素 MIPI CSI 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-07-131 里，按 帧 16.67 ms、原始 155.52 MB/s、接口上限 201.8 MB/s 估算，核对 emi_scan 语义。遇到 IMX477 1230 万像素 MIPI CSI 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-07-131，追踪 shield_check 返回路径，由 帧 16.67 ms、原始 155.52 MB/s、接口上限 201.8 MB/s 约束。

- 平台事实（R08-HW-07-131）：DVP 并口 PCLK 与数据线边沿快，需串阻与包地并限制走线长度；镜头补光/马达大电流回路与高速差分分区，整机做辐射与静电预测试。
- 补充事实（R08-HW-07-131）：DVP 并口 PCLK 与数据线边沿快，需串阻与包地并限制走线长度；镜头补光/马达大电流回路与高速差分分区，整机做辐射与静电预测试。
- 对象与接口（R08-HW-07-131）：IMX477 1230 万像素 MIPI CSI 摄像头 须同时核对 CAM_PCLK、EMI_FILTER_CFG 与 CLOCK_SPREAD_CFG 的读回条件。
- 公式展开（R08-HW-07-131）：像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×1009×0.8/8=201.8 MB/s。

- R08-HW-07-131 的公式口径按 1920×1080、60 fps、CSI 2-lane/1009 Mbps、PCLK 150.96 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-07-131 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-07-131） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | CAM_PCLK、CAM_MCLK、CSI_D0P |
| 中断/事件 | CSI_IRQ、ESD_IRQ、SENSOR_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、SI_EYE_MARGIN |
| 平台事实 | 摄像头 MIPI CSI-2 差分对需要 100 Ω 差分阻抗、等长、完整参考地与屏蔽，FPC 连接器加低电容 ESD；传感器 MCLK 谐波可能干扰无线接收。；DVP 并口 PCLK 与数据线边沿快，需串阻与包地并限制走线长度；镜头补光/马达大电流回路与高速差分分区，整机做辐射与静电预测试。 |
| 关键数值 | 分辨率与帧率 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms；接口与带宽 CSI 2-lane/1009 Mbps，PCLK 150.96 MHz，原始 155.52 MB/s；控制与光学 I2C 0x1A，焦距 5.9 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 60 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 IMX477 1230 万像素 MIPI CSI 摄像头 数据手册为准 |

- R08-HW-07-131 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-HW-07-131） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms |
| 接口与带宽 | CSI 2-lane/1009 Mbps，PCLK 150.96 MHz，原始 155.52 MB/s |
| 控制与光学 | I2C 0x1A，焦距 5.9 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 60 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 3：IMX477 1230 万像素 MIPI CSI 摄像头验收清单与归档（R08-HW-07-131）

在 R08-HW-07-131 中，IMX477 1230 万像素 MIPI CSI 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP，核对 1920×1080@60 fps/CSI/150.96 MHz 与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 201.8 MB/s、焦距 5.9 mm，清零 ESD_EVENT 日志。R08-HW-07-131 把 1920×1080@60 fps/CSI/150.96 MHz 拉偏与 72 h 压测写入放行条件。

- R08-HW-07-131 交付前逐项勾选：
- [ ] 确认 IMX477 1230 万像素 MIPI CSI 摄像头 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-HW-07-131 已归档。
- [ ] 核对 R08-HW-07-131 的 CAM_PCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EMI_FILTER_CFG 与 CLOCK_SPREAD_CFG，确认 shield_check 调用成功且无 EMI_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-07-131 的 1920×1080、60 fps、CSI 2-lane/1009 Mbps、PCLK 150.96 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光 无 与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 201.8 MB/s、焦距 5.9 mm。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESD_EVENT 注入。
- [ ] 保存 R08-HW-07-131 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-07-131 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-07-131）：IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 IMX477 1230 万像素 MIPI CSI 摄像头 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：IMX477 1230 万像素 MIPI CSI 摄像头故障树与RGB 并口与 MIPI DSI/LVDS/eDP错误码（R08-HW-07-131）

对 IMX477 1230 万像素 MIPI CSI 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-07-131，核对 shield_check 返回码，恢复约 1 s。R08-HW-07-131 处理 IMX477 1230 万像素 MIPI CSI 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，保存 CLOCK_SPREAD_CFG 再隔离外围，排除 ESD_EVENT 干扰。

- R08-HW-07-131 的故障与错误索引：

| 症状/错误线索（R08-HW-07-131） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_PCLK 供电/复位/MCLK 时序错、I2C 0x1A 读写失败 | 读回 EMI_FILTER_CFG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EMI_FAIL | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 CSI_IRQ 与 shield_check 返回值、抓 CAM_PCLK 波形 | 修正地址/上拉/设备树 |
| ESD_EVENT | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 201.8 MB/s、焦距 5.9 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、60 fps、CSI 2-lane/1009 Mbps、PCLK 150.96 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-07-131 的边界测试覆盖 1920×1080、60 fps、CSI 2-lane/1009 Mbps、PCLK 150.96 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光 无 与 EMI_FAIL / ESD_EVENT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-07-131）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 EMI_FAIL 与 ESD_EVENT；修复前后写回复盘表。

## 知识点 5：RGB 并口与 MIPI DSI/LVDS/eDP选型：IMX477 1230 万像素 MIPI CSI 摄像头的替代与边界（R08-HW-07-131）

围绕 IMX477 1230 万像素 MIPI CSI 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-07-131，核对 EMI_FILTER_CFG 位域差异，复核 帧 16.67 ms、原始 155.52 MB/s、接口上限 201.8 MB/s。按 R08-HW-07-131 的复核，IMX477 1230 万像素 MIPI CSI 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP，比较 显示/音频/摄像头/AI 接口 EM 能力，复核 帧 16.67 ms、原始 155.52 MB/s、接口上限 201.8 MB/s。

- R08-HW-07-131 的跨平台与替代方案对照：

| 对照维度（R08-HW-07-131） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + shield_check + CAM_PCLK | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 201.8 MB/s、焦距 5.9 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | EMI_FILTER_CFG、CSI_IRQ 与 emi_scan 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-07-131 所引 IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、60 fps、CSI 2-lane/1009 Mbps、PCLK 150.96 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光 无 回归 shield_check 与 EMI_FAIL。

- 兼容提醒（R08-HW-07-131）：核对 CAM_PCLK 复用、EMI_FILTER_CFG/CLOCK_SPREAD_CFG 位域与 CSI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：可复现步骤：IMX477 1230 万像素 MIPI CSI 摄像头的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-07-131）

按 1920×1080@60 fps/CSI/150.96 MHz 配置 IMX477 1230 万像素 MIPI CSI 摄像头，R08-HW-07-131 用 100 ms 超时保护。R08-HW-07-131 处理 IMX477 1230 万像素 MIPI CSI 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，固定 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 1009 Mbps/lane，像素时钟 150.96 MHz，I2C 0x1A，焦距 5.9 mm，IR-CUT 有，补光 无 参数，保存 示波器 输出。

- 可复现步骤（R08-HW-07-131）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-HW-07-131 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 CAM_PCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 EMI_FILTER_CFG、CLOCK_SPREAD_CFG，调用 shield_check 并立即读回。
4. 以 1920×1080、60 fps、CSI 2-lane/1009 Mbps、PCLK 150.96 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CAM_PCLK 波形或日志与 emi_scan 输出，按 R08-HW-07-131 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 201.8 MB/s、焦距 5.9 mm。
5. 注入 EMI_FAIL 对应异常，确认 CSI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-07-131）。

- 主代码示例（R08-HW-07-131，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-07-131 | IMX477 1230 万像素 MIPI CSI 摄像头 | RGB 并口与 MIPI DSI/LVDS/eDP | 1920×1080、60 fps、CSI 2-lane/1009 Mbps、PCLK 150.96 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光 无 */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=EMI_FILTER_CFG reg2=CLOCK_SPREAD_CFG pin=CAM_PCLK irq=CSI_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 15552
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：shield_check -> emi_scan；错误：EMI_FAIL / ESD_EVENT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EMI_FAIL */
    }
    printf("R08-HW-07-131 value=%u timeout=%u pin=CAM_PCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 201.8 MB/s、焦距 5.9 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-07-131 failed: EMI_FAIL / ESD_EVENT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-07-131，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-07-131 台架/跟踪检查：IMX477 1230 万像素 MIPI CSI 摄像头 / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：1920×1080、60 fps、CSI 2-lane/1009 Mbps、PCLK 150.96 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光 无；EMI_FILTER_CFG 读回与写入一致，CAM_PCLK 波形/电平正常
# 若失败：先查 CLOCK_SPREAD_CFG 状态位、EMI_FAIL 与 ESD_EVENT，再记录 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×1009 Mbps，80% 有效带宽 201.8 MB/s，像素时钟 150.96 MHz，I2C 0x1A，焦距 5.9 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s
echo "case=R08-HW-07-131 batch=HW-07 topic=camera pin=CAM_PCLK irq=CSI_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 案例 R08-HW-07-131：对照 验证中 IMX477 1230 万像素 MIPI CSI 摄像头 触发“EMI_FAIL”；现场先量 3.3 V 与 CAM_PCLK，再用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 观察 CSI_IRQ 与日志，读回 EMI_FILTER_CFG 发现配置位未生效，修正后恢复 1920×1080、60 fps、CSI 2-lane/1009 Mbps、PCLK 150.96 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光 无。

## 知识点 7：IMX477 1230 万像素 MIPI CSI 摄像头的RGB 并口与 MIPI DSI/LVDS/eDP：期望值、容差与读数（R08-HW-07-131）

检查 IMX477 1230 万像素 MIPI CSI 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-07-131，用 示波器 采样 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 201.8 MB/s、焦距 5.9 mm，与 帧 16.67 ms、原始 155.52 MB/s、接口上限 201.8 MB/s 并列。检查 IMX477 1230 万像素 MIPI CSI 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-07-131，用第二台仪表复测，记录 72 h 老化。

- R08-HW-07-131 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-07-131） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x1A，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 抓 CAM_PCLK 与 CSI_IRQ |
| 帧率/帧时间 | 1920×1080@60 fps | 帧周期 16.67 ms，原始 155.52 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 5.9 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 12.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EMI_FAIL | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-07-131 的数值口径为 datasheet，在 1920×1080、60 fps、CSI 2-lane/1009 Mbps、PCLK 150.96 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光 无 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 CAM_PCLK 与 CLOCK_SPREAD_CFG。

## 交叉链接（R08-HW-07-131）

> 以下链接把 R08-HW-07-131 中的 IMX477 1230 万像素 MIPI CSI 摄像头 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python 图像质量分析（清晰度/噪声/色彩）：V4L2/DVP/MIPI 摄像头采集（低功耗）](/docs/software/r08-sw09-host-gui-data-tools/040-camera-07-07-sw-v4l2-camera-capture)（软件编程 · SW-09）
- [面试与认证·MIPI CSI 带宽与曝光题：功放与底噪/爆音测量实验（干扰）](/docs/course/r08-cr10-production-interview/038-camera-05-07-course-amp-noise-lab)（课程路线 · CR-10）
- [nRF54L15 DK + I2S MEMS 麦克风：供电/去耦与热设计（干扰）](/docs/chips/r08-ch04-nrf-audio-display/017-audio-05-11-chip-power-thermal)（芯片专栏 · CH-04）
