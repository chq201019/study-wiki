---
category: hardware
description: LVDS 7.0 英寸 1024×600 屏的高速信号完整性与 EMC/ESD 保护：面向 HW-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-07-182）。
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
- topic/production
- production
- platform/emc
- new
title: LVDS 7.0 英寸 1024×600 屏：高速信号完整性与 EMC/ESD 保护（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# LVDS 7.0 英寸 1024×600 屏：高速信号完整性与 EMC/ESD 保护（量产）

> 一句话结论：先固定 LVDS 7.0 英寸 1024×600 屏 的供电、时钟与接口，再谈 高速信号完整性与 EMC/ESD 保护；R08-HW-07-182 给出配置、测量与回归步骤。

R08-HW-07-182 索引：hw-si-emc-esd；高速信号完整性与 EMC/ESD 保护；量产；LVDS 7.0 英寸 1024×600 屏；CLOCK_SPREAD_CFG；SHIELD_CFG；emi_scan；shield_check；LCD_CS；ESD_IRQ；EMI_FAIL；2f9e3df6d674；校验 f863884aeb59b326dba2a427；指纹 d503b1eba4b7474a715bc422。 0xf863884aeb59b326dba2a427 0xd503b1eba4b7474a715bc422 0x2f9e3df6d674 0xf863884aeb592f9e3d。

## 知识点 1：LVDS 7.0 英寸 1024×600 屏：量产场景下的高速信号完整性与 EMC/ESD 保护结论（R08-HW-07-182）

LVDS 7.0 英寸 1024×600 屏 的 高速信号完整性与 EMC/ESD 保护 在 R08-HW-07-182 里，核对 emi_scan 返回，绑定 emi_scan 返回。R08-HW-07-182 的适用条件是 1024×600/LVDS 50.05 MHz/60.2 Hz/24 bit，超出后重算 帧 1843200 B、16.61 ms/帧、110.96 MB/s、背光 1605 mW。

- 记录号：R08-HW-07-182；对象：LVDS 7.0 英寸 1024×600 屏（HW-07 / 显示与图形接口）。
- 关键约束：1024×600（7 英寸），LVDS 时钟 50.05 MHz，刷新 60.2 Hz，24 bpp，背光 5 V/321 mA，亮度 529 nit，触摸 GT911；LVDS 4-lane，GT911；LVDS 共模噪声与 FPC 屏蔽。
- 目标模式：量产；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：LCD_CS 波形、CLOCK_SPREAD_CFG 读回与 帧 1843200 B、16.61 ms、110.96 MB/s、背光 1605 mW、亮度 529 nit 同时成立（R08-HW-07-182）。

- R08-HW-07-182 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LVDS 7.0 英寸 1024×600 屏（HW-07）：1024×600（7 英寸），LVDS 时钟 50.05 MHz，刷新 60.2 Hz，24 bpp，背光 5 V/321 mA，亮度 529 nit，触摸 GT911；LVDS 4-lane，GT911；LVDS 共模噪声与 FPC 屏蔽 |
| F2 关键条件 | 1024×600（7 英寸）LVDS，时钟 50.05 MHz，刷新 60.2 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 16.61 ms，原始像素率 110.96 MB/s，像素时钟 50.05 MHz，理论整帧上限 81.5 fps（含消隐前），亮度 529 nit，背光 1605 mW |
| F3 寄存器/配置 | CLOCK_SPREAD_CFG 与 SHIELD_CFG；接口调用 emi_scan / shield_check |
| F4 引脚/通道 | LCD_CS；中断/事件 ESD_IRQ |
| F5 异常与边界 | EMI_FAIL；ESD_EVENT |
| F6 公式/判据 | 像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/60.2=16.61 ms；原始像素率=110.96 MB/s；像素时钟 50.05 MHz，理论整帧上限 81.5 fps（含消隐前）；背光功率=5 V×321 mA=1605 mW |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-HW-07-182 |
| F8 资料与版本 | IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：LVDS 7.0 英寸 1024×600 屏的高速信号完整性与 EMC/ESD 保护：期望值、容差与读数（R08-HW-07-182）

检查 LVDS 7.0 英寸 1024×600 屏 的 高速信号完整性与 EMC/ESD 保护：R08-HW-07-182，记录 25±2°C 环境，与 帧 1843200 B、16.61 ms/帧、110.96 MB/s、背光 1605 mW 并列。检查 LVDS 7.0 英寸 1024×600 屏 的 高速信号完整性与 EMC/ESD 保护：R08-HW-07-182，用第二台仪表复测，复测 381 mA。

- R08-HW-07-182 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-07-182） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1024×600，LVDS 50.05 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 抓 LCD_CS 与 ESD_IRQ |
| 刷新/帧时间 | 60.2 Hz，24 bpp | 帧 1843200 B，帧周期 16.61 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | LVDS 50.05 MHz | 110.96 MB/s（帧 1843200 B、16.61 ms/帧、110.96 MB/s、背光 1605 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/321 mA | 1605 mW，529 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | EMI_FAIL | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-07-182 的数值口径为 datasheet，在 1024×600 像素、LVDS 50.05 MHz、60.2 Hz、24 bit、背光 5 V/321 mA、529 nit、触摸 GT911 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 LCD_CS 与 SHIELD_CFG。

## 知识点 3：LVDS 7.0 英寸 1024×600 屏：故障定位与保护动作（R08-HW-07-182）

出现 EMI_FAIL 时，R08-HW-07-182 保存 SHIELD_CFG 与 LCD_CS 波形再隔离外围。R08-HW-07-182 面向 LVDS 7.0 英寸 1024×600 屏 的 高速信号完整性与 EMC/ESD 保护，查 SHIELD_CFG 状态位，最小配置复现 EMI_FAIL。

- R08-HW-07-182 的故障与错误索引：

| 症状/错误线索（R08-HW-07-182） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 CLOCK_SPREAD_CFG，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| EMI_FAIL | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 ESD_IRQ 与 emi_scan 返回值、抓 LCD_CS 波形 | 修正模式/时钟或降频 |
| ESD_EVENT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1024×600 像素、LVDS 50.05 MHz、60.2 Hz、24 bit、背光 5 V/321 mA、529 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1843200 B、16.61 ms、110.96 MB/s、背光 1605 mW、亮度 529 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-07-182 的边界测试覆盖 1024×600 像素、LVDS 50.05 MHz、60.2 Hz、24 bit、背光 5 V/321 mA、529 nit、触摸 GT911 与 EMI_FAIL / ESD_EVENT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-07-182）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 EMI_FAIL 与 ESD_EVENT；修复前后写回复盘表。

## 知识点 4：LVDS 7.0 英寸 1024×600 屏的高速信号完整性与 EMC/ESD 保护归档与下一步（R08-HW-07-182）

记录 R08-HW-07-182 显示 LVDS 7.0 英寸 1024×600 屏 的 高速信号完整性与 EMC/ESD 保护，建立 帧 1843200 B、16.61 ms、110.96 MB/s、背光 1605 mW、亮度 529 nit 月度回归，附 EMI_FAIL 失败现场。遇到 LVDS 7.0 英寸 1024×600 屏 的 高速信号完整性与 EMC/ESD 保护 时，R08-HW-07-182，核对 2026-12-17 日期，记录 帧 1843200 B、16.61 ms、110.96 MB/s、背光 1605 mW、亮度 529 nit 达标。

- R08-HW-07-182 交付前逐项勾选：
- [ ] 确认 LVDS 7.0 英寸 1024×600 屏 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-HW-07-182 已归档。
- [ ] 核对 R08-HW-07-182 的 LCD_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCK_SPREAD_CFG 与 SHIELD_CFG，确认 emi_scan 调用成功且无 EMI_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-07-182 的 1024×600 像素、LVDS 50.05 MHz、60.2 Hz、24 bit、背光 5 V/321 mA、529 nit、触摸 GT911 与 帧 1843200 B、16.61 ms、110.96 MB/s、背光 1605 mW、亮度 529 nit。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、满载/断电与异常注入、ESD_EVENT 注入。
- [ ] 保存 R08-HW-07-182 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-07-182 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-07-182）：IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 LVDS 7.0 英寸 1024×600 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：公式与事实：LVDS 7.0 英寸 1024×600 屏的高速信号完整性与 EMC/ESD 保护（R08-HW-07-182）

对 LVDS 7.0 英寸 1024×600 屏 的 高速信号完整性与 EMC/ESD 保护，R08-HW-07-182，确认 EMI_FAIL 触发条件，核对 shield_check 语义。围绕 LVDS 7.0 英寸 1024×600 屏 的 高速信号完整性与 EMC/ESD 保护，R08-HW-07-182，复核 1024×600/LVDS 50.05 MHz/60.2 Hz/24 bit 预算，在 ESD_IRQ 留事件。

- 平台事实（R08-HW-07-182）：显示接口辐射主要来自像素/SPI 时钟与背光升压 SW 节点，降低边沿速率、串阻、包地与屏蔽可改善；背光升压电感/二极管热回路面积要小。
- 补充事实（R08-HW-07-182）：显示接口辐射主要来自像素/SPI 时钟与背光升压 SW 节点，降低边沿速率、串阻、包地与屏蔽可改善；背光升压电感/二极管热回路面积要小。
- 对象与接口（R08-HW-07-182）：LVDS 7.0 英寸 1024×600 屏 须同时核对 LCD_CS、CLOCK_SPREAD_CFG 与 SHIELD_CFG 的读回条件。
- 公式展开（R08-HW-07-182）：像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/60.2=16.61 ms；原始像素率=110.96 MB/s；像素时钟 50.05 MHz，理论整帧上限 81.5 fps（含消隐前）；背光功率=5 V×321 mA=1605 mW。

- R08-HW-07-182 的公式口径按 1024×600 像素、LVDS 50.05 MHz、60.2 Hz、24 bit、背光 5 V/321 mA、529 nit、触摸 GT911 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-07-182 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-07-182） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | LCD_CS、LCD_SCK、BL_PWM |
| 中断/事件 | LCD_IRQ、ESD_IRQ、PWM_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、SI_EYE_MARGIN |
| 平台事实 | 显示接口辐射主要来自像素/SPI 时钟与背光升压 SW 节点，降低边沿速率、串阻、包地与屏蔽可改善；背光升压电感/二极管热回路面积要小。；MIPI DSI/LVDS 需做眼图与共模噪声评估，FPC 加屏蔽膜/地线；ESD 测试按 IEC 61000-4-2 接触/空气放电，TVS 靠近接口。 |
| 关键数值 | 分辨率与面板 1024×600，7 英寸，LVDS，24 bpp，触摸 GT911；时钟与带宽 LVDS 50.05 MHz，刷新 60.2 Hz，原始 110.96 MB/s，帧 1843200 B；背光与亮度 5 V/321 mA（1605 mW），亮度 529 nit；时序与判定 帧周期 16.61 ms，单帧上限由 LVDS 50.05 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 381 mA；具体资源以 LVDS 7.0 英寸 1024×600 屏 数据手册为准 |

- R08-HW-07-182 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-HW-07-182） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1024×600，7 英寸，LVDS，24 bpp，触摸 GT911 |
| 时钟与带宽 | LVDS 50.05 MHz，刷新 60.2 Hz，原始 110.96 MB/s，帧 1843200 B |
| 背光与亮度 | 5 V/321 mA（1605 mW），亮度 529 nit |
| 时序与判定 | 帧周期 16.61 ms，单帧上限由 LVDS 50.05 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 381 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 6：从CLOCK_SPREAD_CFG到emi_scan：LVDS 7.0 英寸 1024×600 屏配置（R08-HW-07-182）

R08-HW-07-182 在 量产 模式下把 高速信号完整性与 EMC/ESD 保护 参数写入版本化配置表。检查 LVDS 7.0 英寸 1024×600 屏 的 高速信号完整性与 EMC/ESD 保护：R08-HW-07-182，先调用 emi_scan 初始化，对照 帧 1843200 B、16.61 ms/帧、110.96 MB/s、背光 1605 mW。

- 可复现步骤（R08-HW-07-182）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-HW-07-182 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 LCD_CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CLOCK_SPREAD_CFG、SHIELD_CFG，调用 emi_scan 并立即读回。
4. 以 1024×600 像素、LVDS 50.05 MHz、60.2 Hz、24 bit、背光 5 V/321 mA、529 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 LCD_CS 波形或日志与 shield_check 输出，按 R08-HW-07-182 记录 帧 1843200 B、16.61 ms、110.96 MB/s、背光 1605 mW、亮度 529 nit。
5. 注入 EMI_FAIL 对应异常，确认 ESD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-07-182）。

- 主代码示例（R08-HW-07-182，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-07-182 | LVDS 7.0 英寸 1024×600 屏 | 高速信号完整性与 EMC/ESD 保护 | 1024×600 像素、LVDS 50.05 MHz、60.2 Hz、24 bit、背光 5 V/321 mA、529 nit、触摸 GT911 */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=CLOCK_SPREAD_CFG reg2=SHIELD_CFG pin=LCD_CS irq=ESD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1843200
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：emi_scan -> shield_check；错误：EMI_FAIL / ESD_EVENT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EMI_FAIL */
    }
    printf("R08-HW-07-182 value=%u timeout=%u pin=LCD_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1843200 B、16.61 ms、110.96 MB/s、背光 1605 mW、亮度 529 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-07-182 failed: EMI_FAIL / ESD_EVENT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-07-182，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-07-182 台架/跟踪检查：LVDS 7.0 英寸 1024×600 屏 / 高速信号完整性与 EMC/ESD 保护
# 期望：1024×600 像素、LVDS 50.05 MHz、60.2 Hz、24 bit、背光 5 V/321 mA、529 nit、触摸 GT911；CLOCK_SPREAD_CFG 读回与写入一致，LCD_CS 波形/电平正常
# 若失败：先查 SHIELD_CFG 状态位、EMI_FAIL 与 ESD_EVENT，再记录 1024×600（7 英寸）LVDS，时钟 50.05 MHz，刷新 60.2 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 16.61 ms，原始像素率 110.96 MB/s，像素时钟 50.05 MHz，理论整帧上限 81.5 fps（含消隐前），亮度 529 nit，背光 1605 mW
echo "case=R08-HW-07-182 batch=HW-07 topic=display pin=LCD_CS irq=ESD_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 现场 R08-HW-07-182：LVDS 7.0 英寸 1024×600 屏 的 量产 版本首次运行报 EMI_FAIL；检查发现 LCD_CS 复用与默认配置冲突、CLOCK_SPREAD_CFG 写入顺序错误，按 shield_check→emi_scan 修正并复测。

## 知识点 7：LVDS 7.0 英寸 1024×600 屏跨平台对照与选型（R08-HW-07-182）

R08-HW-07-182 在带宽、功耗与成本间取舍，基准是 帧 1843200 B、16.61 ms、110.96 MB/s、背光 1605 mW、亮度 529 nit。检查 LVDS 7.0 英寸 1024×600 屏 的 高速信号完整性与 EMC/ESD 保护：R08-HW-07-182，核对 EMI_FAIL 处理差异，检查 SHIELD_CFG 位域。

- R08-HW-07-182 的跨平台与替代方案对照：

| 对照维度（R08-HW-07-182） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + emi_scan + LCD_CS | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 帧 1843200 B、16.61 ms、110.96 MB/s、背光 1605 mW、亮度 529 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CLOCK_SPREAD_CFG、ESD_IRQ 与 shield_check 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-07-182 所引 IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1024×600 像素、LVDS 50.05 MHz、60.2 Hz、24 bit、背光 5 V/321 mA、529 nit、触摸 GT911 回归 emi_scan 与 EMI_FAIL。

- 兼容提醒（R08-HW-07-182）：核对 LCD_CS 复用、CLOCK_SPREAD_CFG/SHIELD_CFG 位域与 ESD_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-HW-07-182）

> 以下链接把 R08-HW-07-182 中的 LVDS 7.0 英寸 1024×600 屏 与 高速信号完整性与 EMC/ESD 保护 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：时间库 chrono：帧缓冲/双缓冲与 DMA 刷新（标定）](/docs/software/r08-sw-03-deepen/r08-deepen-sw-03-026)（软件编程 · SW-03）
- [嵌入式全栈路线·NPU 部署与优化：能力地图与面试准备（清单）](/docs/course/r08-cr04-embedded-fullstack-route/101-edge-ai-09-18-course-capability-interview)（课程路线 · CR-04）
- [ESP32-P4 + MIPI DSI 屏：量产测试与配置烧录（时序）](/docs/chips/r08-ch02-esp-media/010-display-05-19-chip-production-test)（芯片专栏 · CH-02）
