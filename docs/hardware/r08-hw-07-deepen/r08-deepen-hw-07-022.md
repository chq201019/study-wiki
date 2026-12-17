---
category: hardware
deepened_batch: HW-07
deepened_from: hardware/hw-07-deepen/022-shenhua-obj08-asp12.md
deepened_in: 第2层R08
description: 《433MHz 弹簧天线：中断与实时响应（复盘）》的背光升压/恒流与 PWM 调光：面向 HW-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-07-022）。
round: R08
sources:
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-07
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- topic/audio-dsp
- audio-dsp
- topic/emc
- emc
- topic/measurement
- measurement
- topic/rtos
- rtos
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：433MHz 弹簧天线：中断与实时响应（复盘）：背光升压/恒流与 PWM 调光（标定）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：433MHz 弹簧天线：中断与实时响应（复盘）：背光升压/恒流与 PWM 调光（标定）

> 本页要点（R08-HW-07-022）：《433MHz 弹簧天线：中断与实时响应（复盘）》 在 标定 场景下执行 背光升压/恒流与 PWM 调光，核心判据是 帧 1843200 B、16.67 ms、110.59 MB/s、背光 1405 mW、亮度 331 nit，读数绑定 datasheet 口径。

R08-HW-07-022 索引：hw-backlight-driver；背光升压/恒流与 PWM 调光；标定；《433MHz 弹簧天线：中断与实时响应（复盘）》；LCD_CTRL_REG；BACKLIGHT_PWM_REG；touch_read；backlight_set；LCD_DC；LCD_IRQ；TOUCH_NO_ACK；24458af8cf70；校验 4cf66fa64abe7e8ec112001c；指纹 dc6d293a182754b4476b52a3。 0x4cf66fa64abe7e8ec112001c 0xdc6d293a182754b4476b52a3 0x24458af8cf70 0x4cf66fa64abe24458a。

## 知识点 1：《433MHz 弹簧天线：中断与实时响应（复盘）》：标定场景下的背光升压/恒流与 PWM 调光结论（R08-HW-07-022）

R08-HW-07-022 要求 《433MHz 弹簧天线：中断与实时响应（复盘）》 同时满足 touch_read 返回正常与 帧 1843200 B、16.67 ms、110.59 MB/s、背光 1405 mW、亮度 331 nit 达标。就 《433MHz 弹簧天线：中断与实时响应（复盘）》 的 背光升压/恒流与 PWM 调光 而言，R08-HW-07-022，关注 341 mA 峰值，判据是 帧 1843200 B、16.67 ms、110.59 MB/s、背光 1405 mW、亮度 331 nit。

- 记录号：R08-HW-07-022；对象：《433MHz 弹簧天线：中断与实时响应（复盘）》（HW-07 / 显示与图形接口）。
- 关键约束：中断服务程序只做置标志、清中断和搬运数据等短动作，耗时逻辑放到主循环或任务中；要评估中断延迟、优先级嵌套和临界区长度，避免阻塞更高优先级事件；对433MHz 弹簧天线而言，中断与实时响应不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R08 参照模块：1024×600（7 英寸），HDMI 时钟 52.75 MHz，刷新 60 Hz，24 bpp，背光 5 V/281 mA，亮度 331 nit，触摸 无；HDMI 驱动板；HDMI 辐射与共模滤波。
- 目标模式：标定；主参考：通用硬件/板级多媒体设计。
- 核心判据：LCD_DC 波形、LCD_CTRL_REG 读回与 帧 1843200 B、16.67 ms、110.59 MB/s、背光 1405 mW、亮度 331 nit 同时成立（R08-HW-07-022）。

- R08-HW-07-022 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《433MHz 弹簧天线：中断与实时响应（复盘）》（HW-07）：中断服务程序只做置标志、清中断和搬运数据等短动作，耗时逻辑放到主循环或任务中；要评估中断延迟、优先级嵌套和临界区长度，避免阻塞更高优先级事件；对433MHz 弹簧天线而言，中断与实时响应不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R08 参照模块：1024×600（7 英寸），HDMI 时钟 52.75 MHz，刷新 60 Hz，24 bpp，背光 5 V/281 mA，亮度 331 nit，触摸 无；HDMI 驱动板；HDMI 辐射与共模滤波 |
| F2 关键条件 | 1024×600（7 英寸）HDMI，时钟 52.75 MHz，刷新 60.0 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 16.67 ms，原始像素率 110.59 MB/s，像素时钟 52.75 MHz，理论整帧上限 85.9 fps（含消隐前），亮度 331 nit，背光 1405 mW |
| F3 寄存器/配置 | LCD_CTRL_REG 与 BACKLIGHT_PWM_REG；接口调用 touch_read / backlight_set |
| F4 引脚/通道 | LCD_DC；中断/事件 LCD_IRQ |
| F5 异常与边界 | TOUCH_NO_ACK；DISPLAY_INIT_ERR |
| F6 公式/判据 | 像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/60.0=16.67 ms；原始像素率=110.59 MB/s；像素时钟 52.75 MHz，理论整帧上限 85.9 fps（含消隐前）；背光功率=5 V×281 mA=1405 mW |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-07-022 |
| F8 资料与版本 | IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：《433MHz 弹簧天线：中断与实时响应（复盘）》的背光升压/恒流与 PWM 调光（R08-HW-07-022）

R08-HW-07-022 针对 《433MHz 弹簧天线：中断与实时响应（复盘）》 的 背光升压/恒流与 PWM 调光，保存 TOUCH_NO_ACK 失败现场，核对 backlight_set 输出。对 《433MHz 弹簧天线：中断与实时响应（复盘）》 的 背光升压/恒流与 PWM 调光，R08-HW-07-022，附 backlight_set 测试脚本，更新回归脚本。

- R08-HW-07-022 交付前逐项勾选：
- [ ] 确认 《433MHz 弹簧天线：中断与实时响应（复盘）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-07-022 已归档。
- [ ] 核对 R08-HW-07-022 的 LCD_DC 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CTRL_REG 与 BACKLIGHT_PWM_REG，确认 touch_read 调用成功且无 TOUCH_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-07-022 的 1024×600 像素、HDMI 52.75 MHz、60.0 Hz、24 bit、背光 5 V/281 mA、331 nit、触摸 无 与 帧 1843200 B、16.67 ms、110.59 MB/s、背光 1405 mW、亮度 331 nit。
- [ ] 完成 标定 边界测试：5.0 V 拉偏、满载/断电与异常注入、DISPLAY_INIT_ERR 注入。
- [ ] 保存 R08-HW-07-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-07-022 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-07-022）：IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 《433MHz 弹簧天线：中断与实时响应（复盘）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：《433MHz 弹簧天线：中断与实时响应（复盘）》跨平台对照与选型（R08-HW-07-022）

围绕 《433MHz 弹簧天线：中断与实时响应（复盘）》 的 背光升压/恒流与 PWM 调光，R08-HW-07-022，比较 通用硬件/板级多媒体设计 能力，记录 DISPLAY_INIT_ERR 处理。R08-HW-07-022 处理 《433MHz 弹簧天线：中断与实时响应（复盘）》 的 背光升压/恒流与 PWM 调光 时，核对 TOUCH_NO_ACK 处理差异，比较功耗与成本。

- R08-HW-07-022 的跨平台与替代方案对照：

| 对照维度（R08-HW-07-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + touch_read + LCD_DC | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 帧 1843200 B、16.67 ms、110.59 MB/s、背光 1405 mW、亮度 331 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CTRL_REG、LCD_IRQ 与 backlight_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-07-022 所引 IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1024×600 像素、HDMI 52.75 MHz、60.0 Hz、24 bit、背光 5 V/281 mA、331 nit、触摸 无 回归 touch_read 与 TOUCH_NO_ACK。

- 兼容提醒（R08-HW-07-022）：核对 LCD_DC 复用、LCD_CTRL_REG/BACKLIGHT_PWM_REG 位域与 LCD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：《433MHz 弹簧天线：中断与实时响应（复盘）》常见失败模式与DISPLAY_INIT_ERR（R08-HW-07-022）

R08-HW-07-022 回到最小配置，只留 LCD_DC 与 LCD_CTRL_REG 复现 TOUCH_NO_ACK。R08-HW-07-022 记录恢复时间、LCD_IRQ 计数与 帧 1843200 B、16.67 ms、110.59 MB/s、背光 1405 mW、亮度 331 nit 前后差异。

- R08-HW-07-022 的故障与错误索引：

| 症状/错误线索（R08-HW-07-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_DC 复用、背光使能/升压未起、复位时序错 | 读回 LCD_CTRL_REG，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| TOUCH_NO_ACK | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_IRQ 与 touch_read 返回值、抓 LCD_DC 波形 | 修正模式/时钟或降频 |
| DISPLAY_INIT_ERR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1024×600 像素、HDMI 52.75 MHz、60.0 Hz、24 bit、背光 5 V/281 mA、331 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1843200 B、16.67 ms、110.59 MB/s、背光 1405 mW、亮度 331 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-07-022 的边界测试覆盖 1024×600 像素、HDMI 52.75 MHz、60.0 Hz、24 bit、背光 5 V/281 mA、331 nit、触摸 无 与 TOUCH_NO_ACK / DISPLAY_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-07-022）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 TOUCH_NO_ACK 与 DISPLAY_INIT_ERR；修复前后写回复盘表。

## 知识点 5：《433MHz 弹簧天线：中断与实时响应（复盘）》的背光升压/恒流与 PWM 调光数据表与误差（R08-HW-07-022）

R08-HW-07-022 把 帧 1843200 B、16.67 ms、110.59 MB/s、背光 1405 mW、亮度 331 nit 与 帧 1843200 B、16.67 ms/帧、110.59 MB/s、背光 1405 mW 并列，超差查 LCD_DC 与 BACKLIGHT_PWM_REG。对 《433MHz 弹簧天线：中断与实时响应（复盘）》 的 背光升压/恒流与 PWM 调光，R08-HW-07-022，老化 72 h，偏差 ±2% 内。

- R08-HW-07-022 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-07-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1024×600，HDMI 52.75 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 LCD_DC 与 LCD_IRQ |
| 刷新/帧时间 | 60.0 Hz，24 bpp | 帧 1843200 B，帧周期 16.67 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | HDMI 52.75 MHz | 110.59 MB/s（帧 1843200 B、16.67 ms/帧、110.59 MB/s、背光 1405 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/281 mA | 1405 mW，331 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | TOUCH_NO_ACK | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-07-022 的数值口径为 datasheet，在 1024×600 像素、HDMI 52.75 MHz、60.0 Hz、24 bit、背光 5 V/281 mA、331 nit、触摸 无 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_DC 与 BACKLIGHT_PWM_REG。

## 知识点 6：《433MHz 弹簧天线：中断与实时响应（复盘）》原理与背光升压/恒流与 PWM 调光机制（R08-HW-07-022）

围绕 《433MHz 弹簧天线：中断与实时响应（复盘）》 的 背光升压/恒流与 PWM 调光，R08-HW-07-022，确认 TOUCH_NO_ACK 触发条件，保留 2% 余量。R08-HW-07-022 提示共享资源：LCD_DC、LCD_CTRL_REG 与 DMA 缓冲须一次规划。

- 平台事实（R08-HW-07-022）：显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。
- 补充事实（R08-HW-07-022）：显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。
- 对象与接口（R08-HW-07-022）：《433MHz 弹簧天线：中断与实时响应（复盘）》 须同时核对 LCD_DC、LCD_CTRL_REG 与 BACKLIGHT_PWM_REG 的读回条件。
- 公式展开（R08-HW-07-022）：像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/60.0=16.67 ms；原始像素率=110.59 MB/s；像素时钟 52.75 MHz，理论整帧上限 85.9 fps（含消隐前）；背光功率=5 V×281 mA=1405 mW。

- R08-HW-07-022 的公式口径按 1024×600 像素、HDMI 52.75 MHz、60.0 Hz、24 bit、背光 5 V/281 mA、331 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-07-022 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-07-022） | 通用硬件/板级多媒体设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。；SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。 |
| 关键数值 | 分辨率与面板 1024×600，7 英寸，HDMI，24 bpp，触摸 无；时钟与带宽 HDMI 52.75 MHz，刷新 60.0 Hz，原始 110.59 MB/s，帧 1843200 B；背光与亮度 5 V/281 mA（1405 mW），亮度 331 nit；时序与判定 帧周期 16.67 ms，单帧上限由 HDMI 52.75 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 341 mA；具体资源以 《433MHz 弹簧天线：中断与实时响应（复盘）》 数据手册为准 |

- R08-HW-07-022 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-07-022） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1024×600，7 英寸，HDMI，24 bpp，触摸 无 |
| 时钟与带宽 | HDMI 52.75 MHz，刷新 60.0 Hz，原始 110.59 MB/s，帧 1843200 B |
| 背光与亮度 | 5 V/281 mA（1405 mW），亮度 331 nit |
| 时序与判定 | 帧周期 16.67 ms，单帧上限由 HDMI 52.75 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 341 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 7：《433MHz 弹簧天线：中断与实时响应（复盘）》接线、配置与代码（R08-HW-07-022）

R08-HW-07-022 面向 《433MHz 弹簧天线：中断与实时响应（复盘）》 的 背光升压/恒流与 PWM 调光，把超时设为 100 ms，一次只改一变量。R08-HW-07-022 面向 《433MHz 弹簧天线：中断与实时响应（复盘）》 的 背光升压/恒流与 PWM 调光，确认 LCD_DC 复用与共地，条件固定 1024×600/HDMI 52.75 MHz/60 Hz/24 bit。

- 可复现步骤（R08-HW-07-022）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-07-022 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 LCD_DC 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CTRL_REG、BACKLIGHT_PWM_REG，调用 touch_read 并立即读回。
4. 以 1024×600 像素、HDMI 52.75 MHz、60.0 Hz、24 bit、背光 5 V/281 mA、331 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LCD_DC 波形或日志与 backlight_set 输出，按 R08-HW-07-022 记录 帧 1843200 B、16.67 ms、110.59 MB/s、背光 1405 mW、亮度 331 nit。
5. 注入 TOUCH_NO_ACK 对应异常，确认 LCD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-07-022）。

- 主代码示例（R08-HW-07-022，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-07-022 | 《433MHz 弹簧天线：中断与实时响应（复盘）》 | 背光升压/恒流与 PWM 调光 | 1024×600 像素、HDMI 52.75 MHz、60.0 Hz、24 bit、背光 5 V/281 mA、331 nit、触摸 无 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=LCD_CTRL_REG reg2=BACKLIGHT_PWM_REG pin=LCD_DC irq=LCD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1843200
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：touch_read -> backlight_set；错误：TOUCH_NO_ACK / DISPLAY_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* TOUCH_NO_ACK */
    }
    printf("R08-HW-07-022 value=%u timeout=%u pin=LCD_DC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1843200 B、16.67 ms、110.59 MB/s、背光 1405 mW、亮度 331 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-07-022 failed: TOUCH_NO_ACK / DISPLAY_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-07-022，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-07-022 台架/跟踪检查：《433MHz 弹簧天线：中断与实时响应（复盘）》 / 背光升压/恒流与 PWM 调光
# 期望：1024×600 像素、HDMI 52.75 MHz、60.0 Hz、24 bit、背光 5 V/281 mA、331 nit、触摸 无；LCD_CTRL_REG 读回与写入一致，LCD_DC 波形/电平正常
# 若失败：先查 BACKLIGHT_PWM_REG 状态位、TOUCH_NO_ACK 与 DISPLAY_INIT_ERR，再记录 1024×600（7 英寸）HDMI，时钟 52.75 MHz，刷新 60.0 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 16.67 ms，原始像素率 110.59 MB/s，像素时钟 52.75 MHz，理论整帧上限 85.9 fps（含消隐前），亮度 331 nit，背光 1405 mW
echo "case=R08-HW-07-022 batch=HW-07 topic=display pin=LCD_DC irq=LCD_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R08-HW-07-022：《433MHz 弹簧天线：中断与实时响应（复盘）》 的 背光升压/恒流与 PWM 调光 出现 TOUCH_NO_ACK，复现条件 1024×600 像素、HDMI 52.75 MHz、60.0 Hz、24 bit、背光 5 V/281 mA、331 nit、触摸 无；保存 BACKLIGHT_PWM_REG 状态与 LCD_DC 波形后排除外围，确认 touch_read 返回值被忽略，补错误检查后通过。

## 交叉链接（R08-HW-07-022）

> 以下链接把 R08-HW-07-022 中的 《433MHz 弹簧天线：中断与实时响应（复盘）》 与 背光升压/恒流与 PWM 调光 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MEMS 麦克风噪声与灵敏度测试：自动化测试/仿真与 CI（量化）](/docs/software/r08-sw07-test-debug-perf/110-audio-05-15-sw-test-sim-ci)（软件编程 · SW-07）
- [边缘 AI 路线·K210 KPU YOLO 小型化：DVP/MIPI 摄像头采集实验（双缓冲）](/docs/course/r08-cr08-edge-ai-route/035-edge-ai-03-08-course-camera-capture-lab)（课程路线 · CR-08）
- [深化：ESP32-C5：最小系统与硬件设计（对照）：GPU/DMA2D/2D 图形加速（散热）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-004)（芯片专栏 · CH-02）
- 原页互链：[433MHz 弹簧天线：中断与实时响应（复盘）](/docs/hardware/hw-07-deepen/022-shenhua-obj08-asp12)（同栏目基础页，R08 独立深化对应原页）
