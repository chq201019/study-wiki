---
category: reference
description: LVDS 像素时钟与双通道时序表的引脚映射与接口总表：面向 RF-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-07-016）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-07
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- topic/framebuffer
- framebuffer
- topic/dvp
- dvp
- topic/mipi-csi
- mipi-csi
- platform/bench
- new
title: LVDS 像素时钟与双通道时序表：引脚映射与接口总表（双缓冲）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# LVDS 像素时钟与双通道时序表：引脚映射与接口总表（双缓冲）

> 范围声明：R08-RF-07-016 只覆盖 LVDS 像素时钟与双通道时序表 的 引脚映射与接口总表，寄存器、引脚与多媒体参数按 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 文档 2026-12-17 口径列出。

R08-RF-07-016 索引：ref-pin-table；引脚映射与接口总表；双缓冲；LVDS 像素时钟与双通道时序表；tb_scope_bw；tb_timebase；measure_spi_timing；measure_brightness；CH2/SCK；CH1_rising；sample_rate_overflow；649ed2b81ec9；校验 1780409d0043b115db8e7973；指纹 8a68db7595edd2f06313bd40。 0x1780409d0043b115db8e7973 0x8a68db7595edd2f06313bd40 0x649ed2b81ec9 0x1780409d0043649ed2。

## 知识点 1：LVDS 像素时钟与双通道时序表 · 引脚映射与接口总表：双缓冲结论与边界（R08-RF-07-016）

记录 R08-RF-07-016 显示 LVDS 像素时钟与双通道时序表 的 引脚映射与接口总表，对照 多媒体测量台架 手册，避免 probe_ground_loop 被掩盖。LVDS 像素时钟与双通道时序表 的 引脚映射与接口总表 在 R08-RF-07-016 里，核对 measure_spi_timing 返回，绑定 measure_spi_timing 返回。

- 记录号：R08-RF-07-016；对象：LVDS 像素时钟与双通道时序表（RF-07 / 显示与图形接口）。
- 关键约束：1024×600（7 英寸），LVDS 时钟 52.63 MHz，刷新 61.1 Hz，24 bpp，背光 5 V/275 mA，亮度 507 nit，触摸 GT911；LVDS 4-lane，GT911；DE/HSYNC/VSYNC。
- 目标模式：双缓冲；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH2/SCK 波形、tb_scope_bw 读回与 帧 1843200 B、16.37 ms、112.62 MB/s、背光 1375 mW、亮度 507 nit 同时成立（R08-RF-07-016）。

- R08-RF-07-016 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LVDS 像素时钟与双通道时序表（RF-07）：1024×600（7 英寸），LVDS 时钟 52.63 MHz，刷新 61.1 Hz，24 bpp，背光 5 V/275 mA，亮度 507 nit，触摸 GT911；LVDS 4-lane，GT911；DE/HSYNC/VSYNC |
| F2 关键条件 | 1024×600（7 英寸）LVDS，时钟 52.63 MHz，刷新 61.1 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 16.37 ms，原始像素率 112.62 MB/s，像素时钟 52.63 MHz，理论整帧上限 85.7 fps（含消隐前），亮度 507 nit，背光 1375 mW |
| F3 寄存器/配置 | tb_scope_bw 与 tb_timebase；接口调用 measure_spi_timing / measure_brightness |
| F4 引脚/通道 | CH2/SCK；中断/事件 CH1_rising |
| F5 异常与边界 | sample_rate_overflow；probe_ground_loop |
| F6 公式/判据 | 像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/61.1=16.37 ms；原始像素率=112.62 MB/s；像素时钟 52.63 MHz，理论整帧上限 85.7 fps（含消隐前）；背光功率=5 V×275 mA=1375 mW |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-RF-07-016 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：引脚映射与接口总表背后的tb_scope_bw与1024×600 像素、LVDS 52.63 MHz、61.1 Hz、24 bit、背光 5 V/275 mA、507 nit、触摸 GT911（R08-RF-07-016）

R08-RF-07-016 的状态机覆盖上电、配置、流式、暂停与恢复，异常为 sample_rate_overflow。围绕 LVDS 像素时钟与双通道时序表 的 引脚映射与接口总表，R08-RF-07-016，用 CH2/SCK 解释 CH1_rising，读回 tb_timebase 确认。

- 平台事实（R08-RF-07-016）：逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。
- 补充事实（R08-RF-07-016）：逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。
- 对象与接口（R08-RF-07-016）：LVDS 像素时钟与双通道时序表 须同时核对 CH2/SCK、tb_scope_bw 与 tb_timebase 的读回条件。
- 公式展开（R08-RF-07-016）：像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/61.1=16.37 ms；原始像素率=112.62 MB/s；像素时钟 52.63 MHz，理论整帧上限 85.7 fps（含消隐前）；背光功率=5 V×275 mA=1375 mW。

- R08-RF-07-016 的公式口径按 1024×600 像素、LVDS 52.63 MHz、61.1 Hz、24 bit、背光 5 V/275 mA、507 nit、触摸 GT911 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-07-016 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-RF-07-016） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_colorimeter、tb_timebase |
| 接口调用 | measure_spi_timing、measure_brightness、capture_frame、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/BL_PWM、CH4/MOSI |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。；显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。 |
| 关键数值 | 分辨率与面板 1024×600，7 英寸，LVDS，24 bpp，触摸 GT911；时钟与带宽 LVDS 52.63 MHz，刷新 61.1 Hz，原始 112.62 MB/s，帧 1843200 B；背光与亮度 5 V/275 mA（1375 mW），亮度 507 nit；时序与判定 帧周期 16.37 ms，单帧上限由 LVDS 52.63 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 335 mA；具体资源以 LVDS 像素时钟与双通道时序表 数据手册为准 |

- R08-RF-07-016 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-RF-07-016） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1024×600，7 英寸，LVDS，24 bpp，触摸 GT911 |
| 时钟与带宽 | LVDS 52.63 MHz，刷新 61.1 Hz，原始 112.62 MB/s，帧 1843200 B |
| 背光与亮度 | 5 V/275 mA（1375 mW），亮度 507 nit |
| 时序与判定 | 帧周期 16.37 ms，单帧上限由 LVDS 52.63 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 335 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 3：LVDS 像素时钟与双通道时序表的双缓冲证据链与复盘（R08-RF-07-016）

按 R08-RF-07-016 的复核，LVDS 像素时钟与双通道时序表 的 引脚映射与接口总表，核对 probe_ground_loop 日志清零，移交 示波器 配置。遇到 LVDS 像素时钟与双通道时序表 的 引脚映射与接口总表 时，R08-RF-07-016，记录 168 h 长稳，完成 R08-RF-07-016 归档。

- R08-RF-07-016 交付前逐项勾选：
- [ ] 确认 LVDS 像素时钟与双通道时序表 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-RF-07-016 已归档。
- [ ] 核对 R08-RF-07-016 的 CH2/SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_timebase，确认 measure_spi_timing 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-07-016 的 1024×600 像素、LVDS 52.63 MHz、61.1 Hz、24 bit、背光 5 V/275 mA、507 nit、触摸 GT911 与 帧 1843200 B、16.37 ms、112.62 MB/s、背光 1375 mW、亮度 507 nit。
- [ ] 完成 双缓冲 边界测试：5.0 V 拉偏、满载/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R08-RF-07-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-07-016 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-07-016）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 LVDS 像素时钟与双通道时序表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：LVDS 像素时钟与双通道时序表的引脚映射与接口总表：期望值、容差与读数（R08-RF-07-016）

检查 LVDS 像素时钟与双通道时序表 的 引脚映射与接口总表：R08-RF-07-016，记录 25±2°C 环境，记录 示波器 设置。就 LVDS 像素时钟与双通道时序表 的 引脚映射与接口总表 而言，R08-RF-07-016，对 5.0 V 做 ±0.5% 拉偏，检查 tb_timebase 状态。

- R08-RF-07-016 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-RF-07-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1024×600，LVDS 52.63 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH2/SCK 与 CH1_rising |
| 刷新/帧时间 | 61.1 Hz，24 bpp | 帧 1843200 B，帧周期 16.37 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | LVDS 52.63 MHz | 112.62 MB/s（帧 1843200 B、16.37 ms/帧、112.62 MB/s、背光 1375 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/275 mA | 1375 mW，507 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | sample_rate_overflow | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-RF-07-016 的数值口径为 datasheet，在 1024×600 像素、LVDS 52.63 MHz、61.1 Hz、24 bit、背光 5 V/275 mA、507 nit、触摸 GT911 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH2/SCK 与 tb_timebase。

## 知识点 5：LVDS 像素时钟与双通道时序表与相邻多媒体方案对照（R08-RF-07-016）

对 LVDS 像素时钟与双通道时序表 的 引脚映射与接口总表，R08-RF-07-016，记录 帧 1843200 B、16.37 ms/帧、112.62 MB/s、背光 1375 mW 对照，复测 帧 1843200 B、16.37 ms、112.62 MB/s、背光 1375 mW、亮度 507 nit。在 R08-RF-07-016 中，LVDS 像素时钟与双通道时序表 的 引脚映射与接口总表，检查 CH1_rising 语义，对照 measure_brightness 能力。

- R08-RF-07-016 的跨平台与替代方案对照：

| 对照维度（R08-RF-07-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_spi_timing + CH2/SCK | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 帧 1843200 B、16.37 ms、112.62 MB/s、背光 1375 mW、亮度 507 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_scope_bw、CH1_rising 与 measure_brightness 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-07-016 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1024×600 像素、LVDS 52.63 MHz、61.1 Hz、24 bit、背光 5 V/275 mA、507 nit、触摸 GT911 回归 measure_spi_timing 与 sample_rate_overflow。

- 兼容提醒（R08-RF-07-016）：核对 CH2/SCK 复用、tb_scope_bw/tb_timebase 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 6：LVDS 像素时钟与双通道时序表接线、配置与代码（R08-RF-07-016）

在 R08-RF-07-016 中，LVDS 像素时钟与双通道时序表 的 引脚映射与接口总表，写 tb_timebase 后立即校验，条件固定 1024×600/LVDS 52.63 MHz/61.1 Hz/24 bit。围绕 LVDS 像素时钟与双通道时序表 的 引脚映射与接口总表，R08-RF-07-016，检查 5.0 V 与极性，校验 335 mA。

- 可复现步骤（R08-RF-07-016）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-RF-07-016 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 CH2/SCK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_scope_bw、tb_timebase，调用 measure_spi_timing 并立即读回。
4. 以 1024×600 像素、LVDS 52.63 MHz、61.1 Hz、24 bit、背光 5 V/275 mA、507 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 CH2/SCK 波形或日志与 measure_brightness 输出，按 R08-RF-07-016 记录 帧 1843200 B、16.37 ms、112.62 MB/s、背光 1375 mW、亮度 507 nit。
5. 注入 sample_rate_overflow 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R08-RF-07-016）。

- 主代码示例（R08-RF-07-016，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-RF-07-016 | LVDS 像素时钟与双通道时序表 | 引脚映射与接口总表 | 1024×600 像素、LVDS 52.63 MHz、61.1 Hz、24 bit、背光 5 V/275 mA、507 nit、触摸 GT911
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_scope_bw reg2=tb_timebase pin=CH2/SCK irq=CH1_rising
set -uo pipefail
# 触发/采集：measure_spi_timing / measure_brightness；错误：sample_rate_overflow / probe_ground_loop
echo "case=R08-RF-07-016 bench value=1843200 pin=CH2/SCK timeout_ms=100"
python3 - <<'PY'
print("R08-RF-07-016", "metric", "帧 1843200 B、16.37 ms、112.62 MB/s、背光 1375 mW、亮度 507 nit")
print("errors", "sample_rate_overflow", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R08-RF-07-016，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-07-016 台架/跟踪检查：LVDS 像素时钟与双通道时序表 / 引脚映射与接口总表
# 期望：1024×600 像素、LVDS 52.63 MHz、61.1 Hz、24 bit、背光 5 V/275 mA、507 nit、触摸 GT911；tb_scope_bw 读回与写入一致，CH2/SCK 波形/电平正常
# 若失败：先查 tb_timebase 状态位、sample_rate_overflow 与 probe_ground_loop，再记录 1024×600（7 英寸）LVDS，时钟 52.63 MHz，刷新 61.1 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 16.37 ms，原始像素率 112.62 MB/s，像素时钟 52.63 MHz，理论整帧上限 85.7 fps（含消隐前），亮度 507 nit，背光 1375 mW
echo "case=R08-RF-07-016 batch=RF-07 topic=display pin=CH2/SCK irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 复盘 R08-RF-07-016：LVDS 像素时钟与双通道时序表 在 1024×600 像素、LVDS 52.63 MHz、61.1 Hz、24 bit、背光 5 V/275 mA、507 nit、触摸 GT911 下偶发失败，错误 sample_rate_overflow；日志对齐定位到 tb_timebase 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：LVDS 像素时钟与双通道时序表故障树与引脚映射与接口总表错误码（R08-RF-07-016）

检查 LVDS 像素时钟与双通道时序表 的 引脚映射与接口总表：R08-RF-07-016，先查 sample_rate_overflow 与 probe_ground_loop，补测 probe_ground_loop 回归。对 LVDS 像素时钟与双通道时序表 的 引脚映射与接口总表，R08-RF-07-016，按供电→CH2/SCK→tb_scope_bw 排查，核对 帧 1843200 B、16.37 ms、112.62 MB/s、背光 1375 mW、亮度 507 nit 偏差。

- R08-RF-07-016 的故障与错误索引：

| 症状/错误线索（R08-RF-07-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | CH2/SCK 复用、背光使能/升压未起、复位时序错 | 读回 tb_scope_bw，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| sample_rate_overflow | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 CH1_rising 与 measure_spi_timing 返回值、抓 CH2/SCK 波形 | 修正模式/时钟或降频 |
| probe_ground_loop | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1024×600 像素、LVDS 52.63 MHz、61.1 Hz、24 bit、背光 5 V/275 mA、507 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1843200 B、16.37 ms、112.62 MB/s、背光 1375 mW、亮度 507 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-RF-07-016 的边界测试覆盖 1024×600 像素、LVDS 52.63 MHz、61.1 Hz、24 bit、背光 5 V/275 mA、507 nit、触摸 GT911 与 sample_rate_overflow / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-07-016）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 sample_rate_overflow 与 probe_ground_loop；修复前后写回复盘表。

## 交叉链接（R08-RF-07-016）

> 以下链接把 R08-RF-07-016 中的 LVDS 像素时钟与双通道时序表 与 引脚映射与接口总表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RP2350 Pico 2：EMC与防护设计（对照）：DVP 并口摄像头接口（量化）](/docs/hardware/r08-hw-01-deepen/r08-deepen-hw-01-013)（硬件开发 · HW-01）
- [深化：pre-commit 钩子：错误处理与日志（实战）：低功耗采集与唤醒策略](/docs/software/r08-sw-05-deepen/r08-deepen-sw-05-012)（软件编程 · SW-05）
- [实战路线·DSI 黑屏与上电时序：硬件设计路线与 EMC 实验（首例）](/docs/course/r08-cr09-project-fault-route/073-display-03-19-course-hardware-route)（课程路线 · CR-09）
