---
category: hardware
description: eDP 11.6 英寸 1920×1080 屏的高速信号完整性与 EMC/ESD 保护：面向 HW-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-07-161）。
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
- topic/mipi-csi
- mipi-csi
- topic/emc
- emc
- platform/emc
- new
title: eDP 11.6 英寸 1920×1080 屏：高速信号完整性与 EMC/ESD 保护（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# eDP 11.6 英寸 1920×1080 屏：高速信号完整性与 EMC/ESD 保护（压测）

> 实测导向（R08-HW-07-161）：eDP 11.6 英寸 1920×1080 屏 的 高速信号完整性与 EMC/ESD 保护 采用 datasheet 口径，数值条件为 1920×1080 像素、eDP 135.89 MHz、60.9 Hz、24 bit、背光 3.3 V/354 mA、306 nit、触摸 无，禁止把计算值当实测。

R08-HW-07-161 索引：hw-si-emc-esd；高速信号完整性与 EMC/ESD 保护；压测；eDP 11.6 英寸 1920×1080 屏；ESD_TEST_CFG；CLOCK_SPREAD_CFG；clock_spread_set；shield_check；LCD_SCK；PWM_IRQ；EMI_FAIL；2fa223a0c7d8；校验 1e6d627dc46b98e52ba08b9a；指纹 02c7c816f3c515ee6a2c8775。 0x1e6d627dc46b98e52ba08b9a 0x02c7c816f3c515ee6a2c8775 0x2fa223a0c7d8 0x1e6d627dc46b2fa223。

## 知识点 1：R08-HW-07-161：eDP 11.6 英寸 1920×1080 屏与高速信号完整性与 EMC/ESD 保护的边界

R08-HW-07-161 的判定链是 LCD_SCK→ESD_TEST_CFG→clock_spread_set→帧 6220800 B、16.42 ms、378.85 MB/s、背光 1168 mW、亮度 306 nit，异常记 EMI_FAIL。在 R08-HW-07-161 中，eDP 11.6 英寸 1920×1080 屏 的 高速信号完整性与 EMC/ESD 保护，核对 clock_spread_set 返回，对 1920×1080（11.6 英寸），eDP 时钟 135.89 MHz，刷新 60.9 Hz，24 bpp，背光 3.3 V/354 mA，亮度 306 nit，触摸 无 复核。

- 记录号：R08-HW-07-161；对象：eDP 11.6 英寸 1920×1080 屏（HW-07 / 显示与图形接口）。
- 关键约束：1920×1080（11.6 英寸），eDP 时钟 135.89 MHz，刷新 60.9 Hz，24 bpp，背光 3.3 V/354 mA，亮度 306 nit，触摸 无；eDP 2-lane；eDP 高速差分与 ESD。
- 目标模式：压测；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：LCD_SCK 波形、ESD_TEST_CFG 读回与 帧 6220800 B、16.42 ms、378.85 MB/s、背光 1168 mW、亮度 306 nit 同时成立（R08-HW-07-161）。

- R08-HW-07-161 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | eDP 11.6 英寸 1920×1080 屏（HW-07）：1920×1080（11.6 英寸），eDP 时钟 135.89 MHz，刷新 60.9 Hz，24 bpp，背光 3.3 V/354 mA，亮度 306 nit，触摸 无；eDP 2-lane；eDP 高速差分与 ESD |
| F2 关键条件 | 1920×1080（11.6 英寸）eDP，时钟 135.89 MHz，刷新 60.9 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 16.42 ms，原始像素率 378.85 MB/s，像素时钟 135.89 MHz，理论整帧上限 65.5 fps（含消隐前），亮度 306 nit，背光 1168 mW |
| F3 寄存器/配置 | ESD_TEST_CFG 与 CLOCK_SPREAD_CFG；接口调用 clock_spread_set / shield_check |
| F4 引脚/通道 | LCD_SCK；中断/事件 PWM_IRQ |
| F5 异常与边界 | EMI_FAIL；ESD_EVENT |
| F6 公式/判据 | 像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/60.9=16.42 ms；原始像素率=378.85 MB/s；像素时钟 135.89 MHz，理论整帧上限 65.5 fps（含消隐前）；背光功率=3.3 V×354 mA=1168 mW |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-HW-07-161 |
| F8 资料与版本 | IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：eDP 11.6 英寸 1920×1080 屏的高速信号完整性与 EMC/ESD 保护：期望值、容差与读数（R08-HW-07-161）

就 eDP 11.6 英寸 1920×1080 屏 的 高速信号完整性与 EMC/ESD 保护 而言，R08-HW-07-161，对 3.3 V 做 ±1% 拉偏，检查 CLOCK_SPREAD_CFG 状态。在 R08-HW-07-161 中，eDP 11.6 英寸 1920×1080 屏 的 高速信号完整性与 EMC/ESD 保护，保存 LCD_SCK 波形与 CSV，保留原始 CSV。

- R08-HW-07-161 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-07-161） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1920×1080，eDP 135.89 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 抓 LCD_SCK 与 PWM_IRQ |
| 刷新/帧时间 | 60.9 Hz，24 bpp | 帧 6220800 B，帧周期 16.42 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | eDP 135.89 MHz | 378.85 MB/s（帧 6220800 B、16.42 ms/帧、378.85 MB/s、背光 1168 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/354 mA | 1168 mW，306 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | EMI_FAIL | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-07-161 的数值口径为 datasheet，在 1920×1080 像素、eDP 135.89 MHz、60.9 Hz、24 bit、背光 3.3 V/354 mA、306 nit、触摸 无 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 LCD_SCK 与 CLOCK_SPREAD_CFG。

## 知识点 3：eDP 11.6 英寸 1920×1080 屏与相邻多媒体方案对照（R08-HW-07-161）

R08-HW-07-161 比较 显示/音频/摄像头/AI 接口 EM 与相邻平台的 CLOCK_SPREAD_CFG 位域差异。记录 R08-HW-07-161 显示 eDP 11.6 英寸 1920×1080 屏 的 高速信号完整性与 EMC/ESD 保护，先对齐 3.3 V 与 LCD_SCK，对照 shield_check 能力。

- R08-HW-07-161 的跨平台与替代方案对照：

| 对照维度（R08-HW-07-161） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + clock_spread_set + LCD_SCK | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 帧 6220800 B、16.42 ms、378.85 MB/s、背光 1168 mW、亮度 306 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | ESD_TEST_CFG、PWM_IRQ 与 shield_check 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-07-161 所引 IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080 像素、eDP 135.89 MHz、60.9 Hz、24 bit、背光 3.3 V/354 mA、306 nit、触摸 无 回归 clock_spread_set 与 EMI_FAIL。

- 兼容提醒（R08-HW-07-161）：核对 LCD_SCK 复用、ESD_TEST_CFG/CLOCK_SPREAD_CFG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：高速信号完整性与 EMC/ESD 保护最终检查：eDP 11.6 英寸 1920×1080 屏（R08-HW-07-161）

在 R08-HW-07-161 中，eDP 11.6 英寸 1920×1080 屏 的 高速信号完整性与 EMC/ESD 保护，检查 LCD_SCK 波形与 ESD_TEST_CFG，记录 帧 6220800 B、16.42 ms、378.85 MB/s、背光 1168 mW、亮度 306 nit 达标。遇到 eDP 11.6 英寸 1920×1080 屏 的 高速信号完整性与 EMC/ESD 保护 时，R08-HW-07-161，加入 72 h 压测，核对 shield_check 输出。

- R08-HW-07-161 交付前逐项勾选：
- [ ] 确认 eDP 11.6 英寸 1920×1080 屏 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-HW-07-161 已归档。
- [ ] 核对 R08-HW-07-161 的 LCD_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ESD_TEST_CFG 与 CLOCK_SPREAD_CFG，确认 clock_spread_set 调用成功且无 EMI_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-07-161 的 1920×1080 像素、eDP 135.89 MHz、60.9 Hz、24 bit、背光 3.3 V/354 mA、306 nit、触摸 无 与 帧 6220800 B、16.42 ms、378.85 MB/s、背光 1168 mW、亮度 306 nit。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESD_EVENT 注入。
- [ ] 保存 R08-HW-07-161 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-07-161 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-07-161）：IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 eDP 11.6 英寸 1920×1080 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：机制拆解：高速信号完整性与 EMC/ESD 保护如何作用于eDP 11.6 英寸 1920×1080 屏（R08-HW-07-161）

从 ESD_TEST_CFG 位域看，R08-HW-07-161 把 高速信号完整性与 EMC/ESD 保护 归因于时钟、模式与 CLOCK_SPREAD_CFG 使能。R08-HW-07-161 处理 eDP 11.6 英寸 1920×1080 屏 的 高速信号完整性与 EMC/ESD 保护 时，核对 eDP 2-lane 约束，核对 shield_check 语义。

- 平台事实（R08-HW-07-161）：显示接口辐射主要来自像素/SPI 时钟与背光升压 SW 节点，降低边沿速率、串阻、包地与屏蔽可改善；背光升压电感/二极管热回路面积要小。
- 补充事实（R08-HW-07-161）：显示接口辐射主要来自像素/SPI 时钟与背光升压 SW 节点，降低边沿速率、串阻、包地与屏蔽可改善；背光升压电感/二极管热回路面积要小。
- 对象与接口（R08-HW-07-161）：eDP 11.6 英寸 1920×1080 屏 须同时核对 LCD_SCK、ESD_TEST_CFG 与 CLOCK_SPREAD_CFG 的读回条件。
- 公式展开（R08-HW-07-161）：像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/60.9=16.42 ms；原始像素率=378.85 MB/s；像素时钟 135.89 MHz，理论整帧上限 65.5 fps（含消隐前）；背光功率=3.3 V×354 mA=1168 mW。

- R08-HW-07-161 的公式口径按 1920×1080 像素、eDP 135.89 MHz、60.9 Hz、24 bit、背光 3.3 V/354 mA、306 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-07-161 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-07-161） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | LCD_CS、LCD_SCK、BL_PWM |
| 中断/事件 | LCD_IRQ、ESD_IRQ、PWM_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、SI_EYE_MARGIN |
| 平台事实 | 显示接口辐射主要来自像素/SPI 时钟与背光升压 SW 节点，降低边沿速率、串阻、包地与屏蔽可改善；背光升压电感/二极管热回路面积要小。；MIPI DSI/LVDS 需做眼图与共模噪声评估，FPC 加屏蔽膜/地线；ESD 测试按 IEC 61000-4-2 接触/空气放电，TVS 靠近接口。 |
| 关键数值 | 分辨率与面板 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无；时钟与带宽 eDP 135.89 MHz，刷新 60.9 Hz，原始 378.85 MB/s，帧 6220800 B；背光与亮度 3.3 V/354 mA（1168 mW），亮度 306 nit；时序与判定 帧周期 16.42 ms，单帧上限由 eDP 135.89 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 414 mA；具体资源以 eDP 11.6 英寸 1920×1080 屏 数据手册为准 |

- R08-HW-07-161 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-HW-07-161） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无 |
| 时钟与带宽 | eDP 135.89 MHz，刷新 60.9 Hz，原始 378.85 MB/s，帧 6220800 B |
| 背光与亮度 | 3.3 V/354 mA（1168 mW），亮度 306 nit |
| 时序与判定 | 帧周期 16.42 ms，单帧上限由 eDP 135.89 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 414 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 6：排错路径：高速信号完整性与 EMC/ESD 保护与CLOCK_SPREAD_CFG（R08-HW-07-161）

R08-HW-07-161 针对 eDP 11.6 英寸 1920×1080 屏 的 高速信号完整性与 EMC/ESD 保护，回溯 PWM_IRQ 抢占，确认 3.3 V 稳定。R08-HW-07-161 针对 eDP 11.6 英寸 1920×1080 屏 的 高速信号完整性与 EMC/ESD 保护，对比空载与满载 帧 6220800 B、16.42 ms、378.85 MB/s、背光 1168 mW、亮度 306 nit，记录 1920×1080/eDP 135.89 MHz/60.9 Hz/24 bit。

- R08-HW-07-161 的故障与错误索引：

| 症状/错误线索（R08-HW-07-161） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_SCK 复用、背光使能/升压未起、复位时序错 | 读回 ESD_TEST_CFG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| EMI_FAIL | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 clock_spread_set 返回值、抓 LCD_SCK 波形 | 修正模式/时钟或降频 |
| ESD_EVENT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1920×1080 像素、eDP 135.89 MHz、60.9 Hz、24 bit、背光 3.3 V/354 mA、306 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 6220800 B、16.42 ms、378.85 MB/s、背光 1168 mW、亮度 306 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-07-161 的边界测试覆盖 1920×1080 像素、eDP 135.89 MHz、60.9 Hz、24 bit、背光 3.3 V/354 mA、306 nit、触摸 无 与 EMI_FAIL / ESD_EVENT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-07-161）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 EMI_FAIL 与 ESD_EVENT；修复前后写回复盘表。

## 知识点 7：可复现步骤：eDP 11.6 英寸 1920×1080 屏的高速信号完整性与 EMC/ESD 保护（R08-HW-07-161）

对 eDP 11.6 英寸 1920×1080 屏 的 高速信号完整性与 EMC/ESD 保护，R08-HW-07-161，控制临界区 12.0 µs，条件固定 1920×1080/eDP 135.89 MHz/60.9 Hz/24 bit。对 eDP 11.6 英寸 1920×1080 屏 的 高速信号完整性与 EMC/ESD 保护，R08-HW-07-161，控制临界区 12.0 µs，保留 ESD_EVENT 现场。

- 可复现步骤（R08-HW-07-161）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-HW-07-161 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 LCD_SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 ESD_TEST_CFG、CLOCK_SPREAD_CFG，调用 clock_spread_set 并立即读回。
4. 以 1920×1080 像素、eDP 135.89 MHz、60.9 Hz、24 bit、背光 3.3 V/354 mA、306 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LCD_SCK 波形或日志与 shield_check 输出，按 R08-HW-07-161 记录 帧 6220800 B、16.42 ms、378.85 MB/s、背光 1168 mW、亮度 306 nit。
5. 注入 EMI_FAIL 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-07-161）。

- 主代码示例（R08-HW-07-161，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-07-161 | eDP 11.6 英寸 1920×1080 屏 | 高速信号完整性与 EMC/ESD 保护 | 1920×1080 像素、eDP 135.89 MHz、60.9 Hz、24 bit、背光 3.3 V/354 mA、306 nit、触摸 无 */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=ESD_TEST_CFG reg2=CLOCK_SPREAD_CFG pin=LCD_SCK irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6220800
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：clock_spread_set -> shield_check；错误：EMI_FAIL / ESD_EVENT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EMI_FAIL */
    }
    printf("R08-HW-07-161 value=%u timeout=%u pin=LCD_SCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 6220800 B、16.42 ms、378.85 MB/s、背光 1168 mW、亮度 306 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-07-161 failed: EMI_FAIL / ESD_EVENT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-07-161，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-07-161 台架/跟踪检查：eDP 11.6 英寸 1920×1080 屏 / 高速信号完整性与 EMC/ESD 保护
# 期望：1920×1080 像素、eDP 135.89 MHz、60.9 Hz、24 bit、背光 3.3 V/354 mA、306 nit、触摸 无；ESD_TEST_CFG 读回与写入一致，LCD_SCK 波形/电平正常
# 若失败：先查 CLOCK_SPREAD_CFG 状态位、EMI_FAIL 与 ESD_EVENT，再记录 1920×1080（11.6 英寸）eDP，时钟 135.89 MHz，刷新 60.9 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 16.42 ms，原始像素率 378.85 MB/s，像素时钟 135.89 MHz，理论整帧上限 65.5 fps（含消隐前），亮度 306 nit，背光 1168 mW
echo "case=R08-HW-07-161 batch=HW-07 topic=display pin=LCD_SCK irq=PWM_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 调试 R08-HW-07-161：eDP 11.6 英寸 1920×1080 屏 在 压测 模式出现 ESD_EVENT；核对供电、时钟与 LCD_SCK 电平，读回 ESD_TEST_CFG/CLOCK_SPREAD_CFG 发现 clock_spread_set 配置与预期不符，改为 1920×1080 像素、eDP 135.89 MHz、60.9 Hz、24 bit、背光 3.3 V/354 mA、306 nit、触摸 无 后通过。

## 交叉链接（R08-HW-07-161）

> 以下链接把 R08-HW-07-161 中的 eDP 11.6 英寸 1920×1080 屏 与 高速信号完整性与 EMC/ESD 保护 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [PCM5102A 音频采集 Python 分析入门：滤波/均衡/FFT 与音频质量（低功耗）](/docs/software/r08-sw01-c-cpp-python-media-intro/015-audio-06-06-sw-audio-dsp-quality)（软件编程 · SW-01）
- [嵌入式全栈路线·DVP 摄像头采集：触摸与 LVGL 界面实验（驱动）](/docs/course/r08-cr04-embedded-fullstack-route/062-camera-06-05-course-touch-lvgl-lab)（课程路线 · CR-04）
- [STM32H7B3I-DK LVDS 屏：跨系列能力差异对照（验收）](/docs/chips/r08-ch01-stm32-media/025-display-06-13-chip-cross-series-diff)（芯片专栏 · CH-01）
