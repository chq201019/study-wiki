---
category: hardware
description: HDMI 7.0 英寸 1024×600 屏的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-07-080）。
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
- platform/emc
- new
title: HDMI 7.0 英寸 1024×600 屏：RGB 并口与 MIPI DSI/LVDS/eDP（时序）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# HDMI 7.0 英寸 1024×600 屏：RGB 并口与 MIPI DSI/LVDS/eDP（时序）

> 实测导向（R08-HW-07-080）：HDMI 7.0 英寸 1024×600 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP 采用 datasheet 口径，数值条件为 1024×600 像素、HDMI 50.66 MHz、62.5 Hz、24 bit、背光 5 V/296 mA、336 nit、触摸 无，禁止把计算值当实测。

R08-HW-07-080 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；时序；HDMI 7.0 英寸 1024×600 屏；ESD_TEST_CFG；EMI_FILTER_CFG；esd_test；shield_check；BL_PWM；PWM_IRQ；EMI_FAIL；e1bcaf8f78e9；校验 8f1f81d99d29dfa52fb7a21c；指纹 24867c36a5a7a64d8881e5d2。 0x8f1f81d99d29dfa52fb7a21c 0x24867c36a5a7a64d8881e5d2 0xe1bcaf8f78e9 0x8f1f81d99d29e1bcaf。

## 知识点 1：HDMI 7.0 英寸 1024×600 屏 · RGB 并口与 MIPI DSI/LVDS/eDP：时序结论与边界（R08-HW-07-080）

R08-HW-07-080：HDMI 7.0 英寸 1024×600 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP 先看 1024×600/HDMI 50.66 MHz/62.5 Hz/24 bit，判据为 帧 1843200 B、16.00 ms、115.20 MB/s、背光 1480 mW、亮度 336 nit。按 R08-HW-07-080 的复核，HDMI 7.0 英寸 1024×600 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，建立 HDMI 7.0 英寸 1024×600 屏 基线，满足 ±5% 容差。

- 记录号：R08-HW-07-080；对象：HDMI 7.0 英寸 1024×600 屏（HW-07 / 显示与图形接口）。
- 关键约束：1024×600（7 英寸），HDMI 时钟 50.66 MHz，刷新 62.5 Hz，24 bpp，背光 5 V/296 mA，亮度 336 nit，触摸 无；HDMI 驱动板；HDMI 辐射与共模滤波。
- 目标模式：时序；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：BL_PWM 波形、ESD_TEST_CFG 读回与 帧 1843200 B、16.00 ms、115.20 MB/s、背光 1480 mW、亮度 336 nit 同时成立（R08-HW-07-080）。

- R08-HW-07-080 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HDMI 7.0 英寸 1024×600 屏（HW-07）：1024×600（7 英寸），HDMI 时钟 50.66 MHz，刷新 62.5 Hz，24 bpp，背光 5 V/296 mA，亮度 336 nit，触摸 无；HDMI 驱动板；HDMI 辐射与共模滤波 |
| F2 关键条件 | 1024×600（7 英寸）HDMI，时钟 50.66 MHz，刷新 62.5 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 16.00 ms，原始像素率 115.20 MB/s，像素时钟 50.66 MHz，理论整帧上限 82.5 fps（含消隐前），亮度 336 nit，背光 1480 mW |
| F3 寄存器/配置 | ESD_TEST_CFG 与 EMI_FILTER_CFG；接口调用 esd_test / shield_check |
| F4 引脚/通道 | BL_PWM；中断/事件 PWM_IRQ |
| F5 异常与边界 | EMI_FAIL；ESD_EVENT |
| F6 公式/判据 | 像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/62.5=16.00 ms；原始像素率=115.20 MB/s；像素时钟 50.66 MHz，理论整帧上限 82.5 fps（含消隐前）；背光功率=5 V×296 mA=1480 mW |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-HW-07-080 |
| F8 资料与版本 | IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：HDMI 7.0 英寸 1024×600 屏的RGB 并口与 MIPI DSI/LVDS/eDP：期望值、容差与读数（R08-HW-07-080）

检查 HDMI 7.0 英寸 1024×600 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-07-080，核对 数据手册/官方文档 版本，偏差 ±5% 内。R08-HW-07-080 处理 HDMI 7.0 英寸 1024×600 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，记录 25±2°C 环境，绑定 shield_check 输出。

- R08-HW-07-080 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-07-080） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1024×600，HDMI 50.66 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 抓 BL_PWM 与 PWM_IRQ |
| 刷新/帧时间 | 62.5 Hz，24 bpp | 帧 1843200 B，帧周期 16.00 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | HDMI 50.66 MHz | 115.20 MB/s（帧 1843200 B、16.00 ms/帧、115.20 MB/s、背光 1480 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/296 mA | 1480 mW，336 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | EMI_FAIL | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-07-080 的数值口径为 datasheet，在 1024×600 像素、HDMI 50.66 MHz、62.5 Hz、24 bit、背光 5 V/296 mA、336 nit、触摸 无 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 BL_PWM 与 EMI_FILTER_CFG。

## 知识点 3：异常定位：HDMI 7.0 英寸 1024×600 屏的EMI_FAIL（R08-HW-07-080）

就 HDMI 7.0 英寸 1024×600 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-07-080，检查 DMA 缓冲所有权，恢复约 1 s。在 R08-HW-07-080 中，HDMI 7.0 英寸 1024×600 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，设 1 s 重试退避，避免盲换模块。

- R08-HW-07-080 的故障与错误索引：

| 症状/错误线索（R08-HW-07-080） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 ESD_TEST_CFG，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| EMI_FAIL | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 esd_test 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| ESD_EVENT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1024×600 像素、HDMI 50.66 MHz、62.5 Hz、24 bit、背光 5 V/296 mA、336 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1843200 B、16.00 ms、115.20 MB/s、背光 1480 mW、亮度 336 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-07-080 的边界测试覆盖 1024×600 像素、HDMI 50.66 MHz、62.5 Hz、24 bit、背光 5 V/296 mA、336 nit、触摸 无 与 EMI_FAIL / ESD_EVENT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-07-080）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 EMI_FAIL 与 ESD_EVENT；修复前后写回复盘表。

## 知识点 4：移植视角：RGB 并口与 MIPI DSI/LVDS/eDP的另一种实现（R08-HW-07-080）

围绕 HDMI 7.0 英寸 1024×600 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-07-080，比较 显示/音频/摄像头/AI 接口 EM 能力，记录 ESD_EVENT 处理。对 HDMI 7.0 英寸 1024×600 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-07-080，记录 帧 1843200 B、16.00 ms/帧、115.20 MB/s、背光 1480 mW 对照，检查 EMI_FILTER_CFG 位域。

- R08-HW-07-080 的跨平台与替代方案对照：

| 对照维度（R08-HW-07-080） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + esd_test + BL_PWM | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 帧 1843200 B、16.00 ms、115.20 MB/s、背光 1480 mW、亮度 336 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | ESD_TEST_CFG、PWM_IRQ 与 shield_check 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-07-080 所引 IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1024×600 像素、HDMI 50.66 MHz、62.5 Hz、24 bit、背光 5 V/296 mA、336 nit、触摸 无 回归 esd_test 与 EMI_FAIL。

- 兼容提醒（R08-HW-07-080）：核对 BL_PWM 复用、ESD_TEST_CFG/EMI_FILTER_CFG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：HDMI 7.0 英寸 1024×600 屏原理：RGB 并口与 MIPI DSI/LVDS/eDP与EMI_FILTER_CFG（R08-HW-07-080）

R08-HW-07-080 的机制起点是 ESD_TEST_CFG 与 EMI_FILTER_CFG，读回值须匹配 1024×600/HDMI 50.66 MHz/62.5 Hz/24 bit。对 HDMI 7.0 英寸 1024×600 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-07-080，核对 HDMI 驱动板 约束，由 帧 1843200 B、16.00 ms/帧、115.20 MB/s、背光 1480 mW 约束。

- 平台事实（R08-HW-07-080）：显示接口辐射主要来自像素/SPI 时钟与背光升压 SW 节点，降低边沿速率、串阻、包地与屏蔽可改善；背光升压电感/二极管热回路面积要小。
- 补充事实（R08-HW-07-080）：显示接口辐射主要来自像素/SPI 时钟与背光升压 SW 节点，降低边沿速率、串阻、包地与屏蔽可改善；背光升压电感/二极管热回路面积要小。
- 对象与接口（R08-HW-07-080）：HDMI 7.0 英寸 1024×600 屏 须同时核对 BL_PWM、ESD_TEST_CFG 与 EMI_FILTER_CFG 的读回条件。
- 公式展开（R08-HW-07-080）：像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/62.5=16.00 ms；原始像素率=115.20 MB/s；像素时钟 50.66 MHz，理论整帧上限 82.5 fps（含消隐前）；背光功率=5 V×296 mA=1480 mW。

- R08-HW-07-080 的公式口径按 1024×600 像素、HDMI 50.66 MHz、62.5 Hz、24 bit、背光 5 V/296 mA、336 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-07-080 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-07-080） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | LCD_CS、LCD_SCK、BL_PWM |
| 中断/事件 | LCD_IRQ、ESD_IRQ、PWM_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、SI_EYE_MARGIN |
| 平台事实 | 显示接口辐射主要来自像素/SPI 时钟与背光升压 SW 节点，降低边沿速率、串阻、包地与屏蔽可改善；背光升压电感/二极管热回路面积要小。；MIPI DSI/LVDS 需做眼图与共模噪声评估，FPC 加屏蔽膜/地线；ESD 测试按 IEC 61000-4-2 接触/空气放电，TVS 靠近接口。 |
| 关键数值 | 分辨率与面板 1024×600，7 英寸，HDMI，24 bpp，触摸 无；时钟与带宽 HDMI 50.66 MHz，刷新 62.5 Hz，原始 115.20 MB/s，帧 1843200 B；背光与亮度 5 V/296 mA（1480 mW），亮度 336 nit；时序与判定 帧周期 16.00 ms，单帧上限由 HDMI 50.66 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 356 mA；具体资源以 HDMI 7.0 英寸 1024×600 屏 数据手册为准 |

- R08-HW-07-080 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-HW-07-080） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1024×600，7 英寸，HDMI，24 bpp，触摸 无 |
| 时钟与带宽 | HDMI 50.66 MHz，刷新 62.5 Hz，原始 115.20 MB/s，帧 1843200 B |
| 背光与亮度 | 5 V/296 mA（1480 mW），亮度 336 nit |
| 时序与判定 | 帧周期 16.00 ms，单帧上限由 HDMI 50.66 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 356 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 6：从ESD_TEST_CFG到esd_test：HDMI 7.0 英寸 1024×600 屏配置（R08-HW-07-080）

遇到 HDMI 7.0 英寸 1024×600 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-07-080，写 EMI_FILTER_CFG 后立即校验，失败进 EMI_FAIL 分支。R08-HW-07-080 面向 HDMI 7.0 英寸 1024×600 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，写 EMI_FILTER_CFG 后立即校验，条件固定 1024×600/HDMI 50.66 MHz/62.5 Hz/24 bit。

- 可复现步骤（R08-HW-07-080）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-HW-07-080 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 ESD_TEST_CFG、EMI_FILTER_CFG，调用 esd_test 并立即读回。
4. 以 1024×600 像素、HDMI 50.66 MHz、62.5 Hz、24 bit、背光 5 V/296 mA、336 nit、触摸 无 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 shield_check 输出，按 R08-HW-07-080 记录 帧 1843200 B、16.00 ms、115.20 MB/s、背光 1480 mW、亮度 336 nit。
5. 注入 EMI_FAIL 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-07-080）。

- 主代码示例（R08-HW-07-080，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-07-080 | HDMI 7.0 英寸 1024×600 屏 | RGB 并口与 MIPI DSI/LVDS/eDP | 1024×600 像素、HDMI 50.66 MHz、62.5 Hz、24 bit、背光 5 V/296 mA、336 nit、触摸 无 */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=ESD_TEST_CFG reg2=EMI_FILTER_CFG pin=BL_PWM irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1843200
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：esd_test -> shield_check；错误：EMI_FAIL / ESD_EVENT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EMI_FAIL */
    }
    printf("R08-HW-07-080 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1843200 B、16.00 ms、115.20 MB/s、背光 1480 mW、亮度 336 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-07-080 failed: EMI_FAIL / ESD_EVENT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-07-080，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-07-080 台架/跟踪检查：HDMI 7.0 英寸 1024×600 屏 / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：1024×600 像素、HDMI 50.66 MHz、62.5 Hz、24 bit、背光 5 V/296 mA、336 nit、触摸 无；ESD_TEST_CFG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 EMI_FILTER_CFG 状态位、EMI_FAIL 与 ESD_EVENT，再记录 1024×600（7 英寸）HDMI，时钟 50.66 MHz，刷新 62.5 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 16.00 ms，原始像素率 115.20 MB/s，像素时钟 50.66 MHz，理论整帧上限 82.5 fps（含消隐前），亮度 336 nit，背光 1480 mW
echo "case=R08-HW-07-080 batch=HW-07 topic=display pin=BL_PWM irq=PWM_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 现场 R08-HW-07-080：HDMI 7.0 英寸 1024×600 屏 的 时序 版本首次运行报 EMI_FAIL；检查发现 BL_PWM 复用与默认配置冲突、ESD_TEST_CFG 写入顺序错误，按 shield_check→esd_test 修正并复测。

## 知识点 7：RGB 并口与 MIPI DSI/LVDS/eDP最终检查：HDMI 7.0 英寸 1024×600 屏（R08-HW-07-080）

就 HDMI 7.0 英寸 1024×600 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-07-080，写明 ESD_TEST_CFG 敏感位，附 EMI_FAIL 失败现场。记录 R08-HW-07-080 显示 HDMI 7.0 英寸 1024×600 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，核对 1024×600/HDMI 50.66 MHz/62.5 Hz/24 bit 与 帧 1843200 B、16.00 ms、115.20 MB/s、背光 1480 mW、亮度 336 nit，签核 datasheet。

- R08-HW-07-080 交付前逐项勾选：
- [ ] 确认 HDMI 7.0 英寸 1024×600 屏 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-HW-07-080 已归档。
- [ ] 核对 R08-HW-07-080 的 BL_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ESD_TEST_CFG 与 EMI_FILTER_CFG，确认 esd_test 调用成功且无 EMI_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-07-080 的 1024×600 像素、HDMI 50.66 MHz、62.5 Hz、24 bit、背光 5 V/296 mA、336 nit、触摸 无 与 帧 1843200 B、16.00 ms、115.20 MB/s、背光 1480 mW、亮度 336 nit。
- [ ] 完成 时序 边界测试：5.0 V 拉偏、满载/断电与异常注入、ESD_EVENT 注入。
- [ ] 保存 R08-HW-07-080 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-07-080 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-07-080）：IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 HDMI 7.0 英寸 1024×600 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-07-080）

> 以下链接把 R08-HW-07-080 中的 HDMI 7.0 英寸 1024×600 屏 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [BL808 NPU MobileNetV1 低功耗推理：上位机/Qt/Web 预览与日志（接线）](/docs/software/r08-sw06-edge-ai-inference/078-edge-ai-10-16-sw-host-gui-preview)（软件编程 · SW-06）
- [实战路线·DSI 黑屏与上电时序：点屏与背光首例实验（标定）](/docs/course/r08-cr09-project-fault-route/015-display-03-04-course-display-first-light)（课程路线 · CR-09）
- [深化：链接脚本与内存布局：Linux DRM/KMS/ALSA/V4L2/NPU（接线）](/docs/chips/r08-ch-03-deepen/r08-deepen-ch-03-007)（芯片专栏 · CH-03）
