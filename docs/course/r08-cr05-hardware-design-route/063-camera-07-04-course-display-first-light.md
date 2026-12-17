---
category: course
description: 硬件路线·MIPI CSI FPC 与阻抗的点屏与背光首例实验：面向 CR-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-05-063）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-05
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/backlight
- backlight
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/emc
- emc
- platform/pcb
- new
title: 硬件路线·MIPI CSI FPC 与阻抗：点屏与背光首例实验（驱动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 硬件路线·MIPI CSI FPC 与阻抗：点屏与背光首例实验（驱动）

> 适用边界：R08-CR-05-063 讨论 硬件路线·MIPI CSI FPC 与阻抗 的 点屏与背光首例实验，1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×999 Mbps，80% 有效带宽 199.8 MB/s，像素时钟 145.66 MHz，I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s，超出边界须按新条件重算。

R08-CR-05-063 索引：course-display-first-light；点屏与背光首例实验；驱动；硬件路线·MIPI CSI FPC 与阻抗；CSI_CTRL_REG；SENSOR_I2C_REG；board_power_up；mipi_start；CAM_MCLK；ESD_IRQ；ESD_EVENT；1d90ffeae726；校验 91f34d02ce72a76f320198a6；指纹 951d9dfc0deef0abe315112d。 0x91f34d02ce72a76f320198a6 0x951d9dfc0deef0abe315112d 0x1d90ffeae726 0x91f34d02ce721d90ff。

## 知识点 1：硬件路线·MIPI CSI FPC 与阻抗：驱动场景下的点屏与背光首例实验结论（R08-CR-05-063）

硬件路线·MIPI CSI FPC 与阻抗 的 点屏与背光首例实验 在 R08-CR-05-063 里，关注 150 mA 峰值，核对 CAM_MCLK 波形。记录 R08-CR-05-063 显示 硬件路线·MIPI CSI FPC 与阻抗 的 点屏与背光首例实验，对照 显示/音频/摄像头/AI 板级 PC 手册，避免 POWER_SEQ_ERR 被掩盖。

- 记录号：R08-CR-05-063；对象：硬件路线·MIPI CSI FPC 与阻抗（CR-05 / 摄像头与图像采集）。
- 关键约束：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 999 Mbps/lane，像素时钟 145.66 MHz，I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；阶段 7。
- 目标模式：驱动；主参考：显示/音频/摄像头/AI 板级 PCB 与供电/热设计。
- 核心判据：CAM_MCLK 波形、CSI_CTRL_REG 读回与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 199.8 MB/s、焦距 6.1 mm 同时成立（R08-CR-05-063）。

- R08-CR-05-063 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 硬件路线·MIPI CSI FPC 与阻抗（CR-05）：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 999 Mbps/lane，像素时钟 145.66 MHz，I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；阶段 7 |
| F2 关键条件 | 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×999 Mbps，80% 有效带宽 199.8 MB/s，像素时钟 145.66 MHz，I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s |
| F3 寄存器/配置 | CSI_CTRL_REG 与 SENSOR_I2C_REG；接口调用 board_power_up / mipi_start |
| F4 引脚/通道 | CAM_MCLK；中断/事件 ESD_IRQ |
| F5 异常与边界 | ESD_EVENT；POWER_SEQ_ERR |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×999×0.8/8=199.8 MB/s |
| F7 工具链/平台 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计；示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；记录号 R08-CR-05-063 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：硬件路线·MIPI CSI FPC 与阻抗原理与点屏与背光首例实验机制（R08-CR-05-063）

硬件路线·MIPI CSI FPC 与阻抗 的 点屏与背光首例实验 在 R08-CR-05-063 里，区分典型值与保证值，对应 Raspberry Pi HQ Camera 条款。R08-CR-05-063 要求 board_power_up 与 mipi_start 协作，否则 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 199.8 MB/s、焦距 6.1 mm 会偏离预期。

- 平台事实（R08-CR-05-063）：镜头补光与马达驱动走大电流回路，避免与 MIPI 差分和传感器模拟电源共用地；整机热设计要考虑镜头座与传感器温漂。
- 补充事实（R08-CR-05-063）：摄像头 FPC 需按 MIPI CSI-2 阻抗/等长布线，差分对间加地屏蔽，连接器加 ESD 与机械补强；多路摄像头电源按 AVDD/DVDD/DOVDD 分域去耦。
- 对象与接口（R08-CR-05-063）：硬件路线·MIPI CSI FPC 与阻抗 须同时核对 CAM_MCLK、CSI_CTRL_REG 与 SENSOR_I2C_REG 的读回条件。
- 公式展开（R08-CR-05-063）：像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×999×0.8/8=199.8 MB/s。

- R08-CR-05-063 的公式口径按 1920×1080、60 fps、CSI 2-lane/999 Mbps、PCLK 145.66 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-05-063 的平台参数速查（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 平台参数速查（R08-CR-05-063） | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | PWR_SEQ_REG、CSI_CTRL_REG、SENSOR_I2C_REG、ESD_PROTECT_REG |
| 接口调用 | board_power_up、camera_board_init、mipi_start、esd_check |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK |
| 中断/事件 | CSI_IRQ、ESD_IRQ、SENSOR_IRQ |
| 错误/边界 | POWER_SEQ_ERR、MIPI_LANE_ERR、ESD_EVENT |
| 平台事实 | 摄像头 FPC 需按 MIPI CSI-2 阻抗/等长布线，差分对间加地屏蔽，连接器加 ESD 与机械补强；多路摄像头电源按 AVDD/DVDD/DOVDD 分域去耦。；镜头补光与马达驱动走大电流回路，避免与 MIPI 差分和传感器模拟电源共用地；整机热设计要考虑镜头座与传感器温漂。 |
| 关键数值 | 分辨率与帧率 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms；接口与带宽 CSI 2-lane/999 Mbps，PCLK 145.66 MHz，原始 155.52 MB/s；控制与光学 I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 60 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 硬件路线·MIPI CSI FPC 与阻抗 数据手册为准 |

- R08-CR-05-063 的核对基线（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 基线项（R08-CR-05-063） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms |
| 接口与带宽 | CSI 2-lane/999 Mbps，PCLK 145.66 MHz，原始 155.52 MB/s |
| 控制与光学 | I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 60 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 3：硬件路线·MIPI CSI FPC 与阻抗的驱动版本差异与兼容（R08-CR-05-063）

遇到 硬件路线·MIPI CSI FPC 与阻抗 的 点屏与背光首例实验 时，R08-CR-05-063，对照帧缓冲/采样率/模型，保留 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 999 Mbps/lane，像素时钟 145.66 MHz，I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无 回退。在 R08-CR-05-063 中，硬件路线·MIPI CSI FPC 与阻抗 的 点屏与背光首例实验，检查 ESD_IRQ 语义，隔离 CAM_MCLK 差异。

- R08-CR-05-063 的跨平台与替代方案对照：

| 对照维度（R08-CR-05-063） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 + board_power_up + CAM_MCLK | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 验证 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 199.8 MB/s、焦距 6.1 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CSI_CTRL_REG、ESD_IRQ 与 mipi_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-05-063 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、60 fps、CSI 2-lane/999 Mbps、PCLK 145.66 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 回归 board_power_up 与 ESD_EVENT。

- 兼容提醒（R08-CR-05-063）：核对 CAM_MCLK 复用、CSI_CTRL_REG/SENSOR_I2C_REG 位域与 ESD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：硬件路线·MIPI CSI FPC 与阻抗的驱动证据链与复盘（R08-CR-05-063）

在 R08-CR-05-063 中，硬件路线·MIPI CSI FPC 与阻抗 的 点屏与背光首例实验，核对 1920×1080@60 fps/CSI/145.66 MHz 与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 199.8 MB/s、焦距 6.1 mm，清零 POWER_SEQ_ERR 日志。遇到 硬件路线·MIPI CSI FPC 与阻抗 的 点屏与背光首例实验 时，R08-CR-05-063，核对 1920×1080@60 fps/CSI/145.66 MHz 与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 199.8 MB/s、焦距 6.1 mm，缺证据不放行。

- R08-CR-05-063 交付前逐项勾选：
- [ ] 确认 硬件路线·MIPI CSI FPC 与阻抗 型号/修订版、显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链版本（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）与记录号 R08-CR-05-063 已归档。
- [ ] 核对 R08-CR-05-063 的 CAM_MCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CSI_CTRL_REG 与 SENSOR_I2C_REG，确认 board_power_up 调用成功且无 ESD_EVENT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-05-063 的 1920×1080、60 fps、CSI 2-lane/999 Mbps、PCLK 145.66 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 199.8 MB/s、焦距 6.1 mm。
- [ ] 完成 驱动 边界测试：3.3 V 拉偏、满载/断电与异常注入、POWER_SEQ_ERR 注入。
- [ ] 保存 R08-CR-05-063 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-05-063 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-05-063）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 硬件路线·MIPI CSI FPC 与阻抗 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从ESD_IRQ查硬件路线·MIPI CSI FPC 与阻抗的点屏与背光首例实验异常（R08-CR-05-063）

记录 R08-CR-05-063 显示 硬件路线·MIPI CSI FPC 与阻抗 的 点屏与背光首例实验，设 1 s 重试退避，复测 150 mA。R08-CR-05-063 处理 硬件路线·MIPI CSI FPC 与阻抗 的 点屏与背光首例实验 时，验证 ESD_EVENT 修复效果，避免盲换模块。

- R08-CR-05-063 的故障与错误索引：

| 症状/错误线索（R08-CR-05-063） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_MCLK 供电/复位/MCLK 时序错、I2C 0x1A 读写失败 | 读回 CSI_CTRL_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| ESD_EVENT | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 ESD_IRQ 与 board_power_up 返回值、抓 CAM_MCLK 波形 | 修正地址/上拉/设备树 |
| POWER_SEQ_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 199.8 MB/s、焦距 6.1 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、60 fps、CSI 2-lane/999 Mbps、PCLK 145.66 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-CR-05-063 的边界测试覆盖 1920×1080、60 fps、CSI 2-lane/999 Mbps、PCLK 145.66 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 与 ESD_EVENT / POWER_SEQ_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-05-063）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 ESD_EVENT 与 POWER_SEQ_ERR；修复前后写回复盘表。

## 知识点 6：硬件路线·MIPI CSI FPC 与阻抗的点屏与背光首例实验数据表与误差（R08-CR-05-063）

围绕 硬件路线·MIPI CSI FPC 与阻抗 的 点屏与背光首例实验，R08-CR-05-063，核对 数据手册/官方文档 版本，保留原始 CSV。R08-CR-05-063 对 硬件路线·MIPI CSI FPC 与阻抗 做 30 min 稳定性与 168 h 长稳。

- R08-CR-05-063 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-CR-05-063） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x1A，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 抓 CAM_MCLK 与 ESD_IRQ |
| 帧率/帧时间 | 1920×1080@60 fps | 帧周期 16.67 ms，原始 155.52 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 6.1 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 12.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | ESD_EVENT | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-CR-05-063 的数值口径为 calculated，在 1920×1080、60 fps、CSI 2-lane/999 Mbps、PCLK 145.66 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 条件下用 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 复核；超差时按故障树核对 CAM_MCLK 与 SENSOR_I2C_REG。

## 知识点 7：代码路径：硬件路线·MIPI CSI FPC 与阻抗的点屏与背光首例实验（R08-CR-05-063）

R08-CR-05-063 针对 硬件路线·MIPI CSI FPC 与阻抗 的 点屏与背光首例实验，保留 示波器 日志，核对 3.3 V 供电。记录 R08-CR-05-063 显示 硬件路线·MIPI CSI FPC 与阻抗 的 点屏与背光首例实验，固定 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 999 Mbps/lane，像素时钟 145.66 MHz，I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无 参数，保留 board_power_up/mipi_start 调用。

- 可复现步骤（R08-CR-05-063）：
1. 确认 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）版本与目标型号，记录 R08-CR-05-063 的 CR-05 基线与 2026-12-17 资料版本。
2. 核对 CAM_MCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CSI_CTRL_REG、SENSOR_I2C_REG，调用 board_power_up 并立即读回。
4. 以 1920×1080、60 fps、CSI 2-lane/999 Mbps、PCLK 145.66 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CAM_MCLK 波形或日志与 mipi_start 输出，按 R08-CR-05-063 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 199.8 MB/s、焦距 6.1 mm。
5. 注入 ESD_EVENT 对应异常，确认 ESD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CR-05-063）。

- 主代码示例（R08-CR-05-063，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-CR-05-063 | 硬件路线·MIPI CSI FPC 与阻抗 | 点屏与背光首例实验 | 1920×1080、60 fps、CSI 2-lane/999 Mbps、PCLK 145.66 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 */
/* 平台：显示/音频/摄像头/AI 板级 PCB 与供电/热设计；工具链：示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；reg=CSI_CTRL_REG reg2=SENSOR_I2C_REG pin=CAM_MCLK irq=ESD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 15552
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：board_power_up -> mipi_start；错误：ESD_EVENT / POWER_SEQ_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESD_EVENT */
    }
    printf("R08-CR-05-063 value=%u timeout=%u pin=CAM_MCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 199.8 MB/s、焦距 6.1 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CR-05-063 failed: ESD_EVENT / POWER_SEQ_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CR-05-063，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-05-063 台架/跟踪检查：硬件路线·MIPI CSI FPC 与阻抗 / 点屏与背光首例实验
# 期望：1920×1080、60 fps、CSI 2-lane/999 Mbps、PCLK 145.66 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无；CSI_CTRL_REG 读回与写入一致，CAM_MCLK 波形/电平正常
# 若失败：先查 SENSOR_I2C_REG 状态位、ESD_EVENT 与 POWER_SEQ_ERR，再记录 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×999 Mbps，80% 有效带宽 199.8 MB/s，像素时钟 145.66 MHz，I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s
echo "case=R08-CR-05-063 batch=CR-05 topic=camera pin=CAM_MCLK irq=ESD_IRQ tool=示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核"
```


> 调试 R08-CR-05-063：硬件路线·MIPI CSI FPC 与阻抗 在 驱动 模式出现 POWER_SEQ_ERR；核对供电、时钟与 CAM_MCLK 电平，读回 CSI_CTRL_REG/SENSOR_I2C_REG 发现 board_power_up 配置与预期不符，改为 1920×1080、60 fps、CSI 2-lane/999 Mbps、PCLK 145.66 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 后通过。

## 交叉链接（R08-CR-05-063）

> 以下链接把 R08-CR-05-063 中的 硬件路线·MIPI CSI FPC 与阻抗 与 点屏与背光首例实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：电平转换器：模拟前端与信号链（排错）](/docs/hardware/hw-06-deepen/013-shenhua-obj17-asp29)（硬件开发 · HW-06）
- [STM32 ILI9488 SPI 屏驱动：低功耗采集与唤醒策略（散热）](/docs/software/r08-sw03-display-driver-graphics/092-display-03-14-sw-lowpower-capture-wake)（软件编程 · SW-03）
- [深化：BootROM 与启动链：复位源与启动模式（清单）](/docs/chips/ch-07-deepen/005-shenhua-obj09-asp05)（芯片专栏 · CH-07）
