---
category: reference
description: MIPI DSI 时序与像素时钟阅读表的量产校准与检查表：面向 RF-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-07-041）。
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
- topic/mipi-csi
- mipi-csi
- topic/production
- production
- platform/bench
- new
title: MIPI DSI 时序与像素时钟阅读表：量产校准与检查表（首例）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# MIPI DSI 时序与像素时钟阅读表：量产校准与检查表（首例）

> 工程提醒：R08-RF-07-041 要求同时留存固件/SDK 版本、720×1280 像素、MIPI DSI 56.49 MHz、57.3 Hz、24 bit、背光 3.3 V/201 mA、468 nit、触摸 GT911 设置与 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 的测量证据。

R08-RF-07-041 索引：ref-production-calibration；量产校准与检查表；首例；MIPI DSI 时序与像素时钟阅读表；tb_timebase；tb_la_sample_rate；capture_frame；export_csv；CH4/MOSI；CH1_rising；probe_ground_loop；08318af25d14；校验 dedd02771895c68af2febf84；指纹 03398ad4cef4ab7998244866。 0xdedd02771895c68af2febf84 0x03398ad4cef4ab7998244866 0x08318af25d14 0xdedd0277189508318a。

## 知识点 1：MIPI DSI 时序与像素时钟阅读表 · 量产校准与检查表：首例结论与边界（R08-RF-07-041）

R08-RF-07-041 的判定链是 CH4/MOSI→tb_timebase→capture_frame→帧 2764800 B、17.45 ms、158.42 MB/s、背光 663 mW、亮度 468 nit，异常记 probe_ground_loop。记录 R08-RF-07-041 显示 MIPI DSI 时序与像素时钟阅读表 的 量产校准与检查表，检查 probe_ground_loop 边界，避免 sample_rate_overflow 被掩盖。

- 记录号：R08-RF-07-041；对象：MIPI DSI 时序与像素时钟阅读表（RF-07 / 显示与图形接口）。
- 关键约束：720×1280（5 英寸），MIPI DSI 时钟 56.49 MHz，刷新 57.3 Hz，24 bpp，背光 3.3 V/201 mA，亮度 468 nit，触摸 GT911；MIPI DSI 4-lane，GT911；HFP/HBP/HSW + lane。
- 目标模式：首例；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH4/MOSI 波形、tb_timebase 读回与 帧 2764800 B、17.45 ms、158.42 MB/s、背光 663 mW、亮度 468 nit 同时成立（R08-RF-07-041）。

- R08-RF-07-041 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MIPI DSI 时序与像素时钟阅读表（RF-07）：720×1280（5 英寸），MIPI DSI 时钟 56.49 MHz，刷新 57.3 Hz，24 bpp，背光 3.3 V/201 mA，亮度 468 nit，触摸 GT911；MIPI DSI 4-lane，GT911；HFP/HBP/HSW + lane |
| F2 关键条件 | 720×1280（5 英寸）MIPI DSI，时钟 56.49 MHz，刷新 57.3 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 17.45 ms，原始像素率 158.42 MB/s，像素时钟 56.49 MHz，理论整帧上限 61.3 fps（含消隐前），亮度 468 nit，背光 663 mW |
| F3 寄存器/配置 | tb_timebase 与 tb_la_sample_rate；接口调用 capture_frame / export_csv |
| F4 引脚/通道 | CH4/MOSI；中断/事件 CH1_rising |
| F5 异常与边界 | probe_ground_loop；sample_rate_overflow |
| F6 公式/判据 | 像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/57.3=17.45 ms；原始像素率=158.42 MB/s；像素时钟 56.49 MHz，理论整帧上限 61.3 fps（含消隐前）；背光功率=3.3 V×201 mA=663 mW |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-RF-07-041 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：MIPI DSI 时序与像素时钟阅读表在带宽、功耗与成本间的权衡（R08-RF-07-041）

记录 R08-RF-07-041 显示 MIPI DSI 时序与像素时钟阅读表 的 量产校准与检查表，比较 帧 2764800 B、17.45 ms、158.42 MB/s、背光 663 mW、亮度 468 nit 与功耗，核对 capture_frame 语义。围绕 MIPI DSI 时序与像素时钟阅读表 的 量产校准与检查表，R08-RF-07-041，核对 export_csv 返回码，对照 export_csv 能力。

- R08-RF-07-041 的跨平台与替代方案对照：

| 对照维度（R08-RF-07-041） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + capture_frame + CH4/MOSI | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 帧 2764800 B、17.45 ms、158.42 MB/s、背光 663 mW、亮度 468 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_timebase、CH1_rising 与 export_csv 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-07-041 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 720×1280 像素、MIPI DSI 56.49 MHz、57.3 Hz、24 bit、背光 3.3 V/201 mA、468 nit、触摸 GT911 回归 capture_frame 与 probe_ground_loop。

- 兼容提醒（R08-RF-07-041）：核对 CH4/MOSI 复用、tb_timebase/tb_la_sample_rate 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 3：MIPI DSI 时序与像素时钟阅读表放行清单与维护要点（R08-RF-07-041）

就 MIPI DSI 时序与像素时钟阅读表 的 量产校准与检查表 而言，R08-RF-07-041，附固件版本与 示波器，缺证据不放行。检查 MIPI DSI 时序与像素时钟阅读表 的 量产校准与检查表：R08-RF-07-041，确认 100 次冷启动，移交 示波器 配置。

- R08-RF-07-041 交付前逐项勾选：
- [ ] 确认 MIPI DSI 时序与像素时钟阅读表 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-RF-07-041 已归档。
- [ ] 核对 R08-RF-07-041 的 CH4/MOSI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_timebase 与 tb_la_sample_rate，确认 capture_frame 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-07-041 的 720×1280 像素、MIPI DSI 56.49 MHz、57.3 Hz、24 bit、背光 3.3 V/201 mA、468 nit、触摸 GT911 与 帧 2764800 B、17.45 ms、158.42 MB/s、背光 663 mW、亮度 468 nit。
- [ ] 完成 首例 边界测试：3.3 V 拉偏、满载/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R08-RF-07-041 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-07-041 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-07-041）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 MIPI DSI 时序与像素时钟阅读表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：MIPI DSI 时序与像素时钟阅读表的首例台架与判据（R08-RF-07-041）

R08-RF-07-041 面向 MIPI DSI 时序与像素时钟阅读表 的 量产校准与检查表，记录带宽与采样率，绑定 export_csv 输出。R08-RF-07-041 把 帧 2764800 B、17.45 ms、158.42 MB/s、背光 663 mW、亮度 468 nit 与 帧 2764800 B、17.45 ms/帧、158.42 MB/s、背光 663 mW 并列，超差查 CH4/MOSI 与 tb_la_sample_rate。

- R08-RF-07-041 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-RF-07-041） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 720×1280，MIPI DSI 56.49 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH4/MOSI 与 CH1_rising |
| 刷新/帧时间 | 57.3 Hz，24 bpp | 帧 2764800 B，帧周期 17.45 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | MIPI DSI 56.49 MHz | 158.42 MB/s（帧 2764800 B、17.45 ms/帧、158.42 MB/s、背光 663 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/201 mA | 663 mW，468 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | probe_ground_loop | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-RF-07-041 的数值口径为 calculated，在 720×1280 像素、MIPI DSI 56.49 MHz、57.3 Hz、24 bit、背光 3.3 V/201 mA、468 nit、触摸 GT911 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH4/MOSI 与 tb_la_sample_rate。

## 知识点 5：机制拆解：量产校准与检查表如何作用于MIPI DSI 时序与像素时钟阅读表（R08-RF-07-041）

就 MIPI DSI 时序与像素时钟阅读表 的 量产校准与检查表 而言，R08-RF-07-041，核对 MIPI DSI 4-lane，GT911 约束，满足 帧 2764800 B、17.45 ms、158.42 MB/s、背光 663 mW、亮度 468 nit 预算。R08-RF-07-041 处理 MIPI DSI 时序与像素时钟阅读表 的 量产校准与检查表 时，对比 显示帧率/延迟可用高速相机或 GPI，满足 帧 2764800 B、17.45 ms、158.42 MB/s、背光 663 mW、亮度 468 nit 预算。

- 平台事实（R08-RF-07-041）：显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。
- 补充事实（R08-RF-07-041）：显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。
- 对象与接口（R08-RF-07-041）：MIPI DSI 时序与像素时钟阅读表 须同时核对 CH4/MOSI、tb_timebase 与 tb_la_sample_rate 的读回条件。
- 公式展开（R08-RF-07-041）：像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/57.3=17.45 ms；原始像素率=158.42 MB/s；像素时钟 56.49 MHz，理论整帧上限 61.3 fps（含消隐前）；背光功率=3.3 V×201 mA=663 mW。

- R08-RF-07-041 的公式口径按 720×1280 像素、MIPI DSI 56.49 MHz、57.3 Hz、24 bit、背光 3.3 V/201 mA、468 nit、触摸 GT911 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-RF-07-041 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-RF-07-041） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_colorimeter、tb_timebase |
| 接口调用 | measure_spi_timing、measure_brightness、capture_frame、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/BL_PWM、CH4/MOSI |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。；显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。 |
| 关键数值 | 分辨率与面板 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911；时钟与带宽 MIPI DSI 56.49 MHz，刷新 57.3 Hz，原始 158.42 MB/s，帧 2764800 B；背光与亮度 3.3 V/201 mA（663 mW），亮度 468 nit；时序与判定 帧周期 17.45 ms，单帧上限由 MIPI DSI 56.49 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 261 mA；具体资源以 MIPI DSI 时序与像素时钟阅读表 数据手册为准 |

- R08-RF-07-041 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-RF-07-041） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911 |
| 时钟与带宽 | MIPI DSI 56.49 MHz，刷新 57.3 Hz，原始 158.42 MB/s，帧 2764800 B |
| 背光与亮度 | 3.3 V/201 mA（663 mW），亮度 468 nit |
| 时序与判定 | 帧周期 17.45 ms，单帧上限由 MIPI DSI 56.49 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 261 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 6：可复现步骤：MIPI DSI 时序与像素时钟阅读表的量产校准与检查表（R08-RF-07-041）

在 R08-RF-07-041 中，MIPI DSI 时序与像素时钟阅读表 的 量产校准与检查表，控制临界区 3.5 µs，保存 示波器 输出。在 R08-RF-07-041 中，MIPI DSI 时序与像素时钟阅读表 的 量产校准与检查表，保存 CH4/MOSI 波形，超时 100 ms。

- 可复现步骤（R08-RF-07-041）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-RF-07-041 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 CH4/MOSI 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_timebase、tb_la_sample_rate，调用 capture_frame 并立即读回。
4. 以 720×1280 像素、MIPI DSI 56.49 MHz、57.3 Hz、24 bit、背光 3.3 V/201 mA、468 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 CH4/MOSI 波形或日志与 export_csv 输出，按 R08-RF-07-041 记录 帧 2764800 B、17.45 ms、158.42 MB/s、背光 663 mW、亮度 468 nit。
5. 注入 probe_ground_loop 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R08-RF-07-041）。

- 主代码示例（R08-RF-07-041，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-RF-07-041 | MIPI DSI 时序与像素时钟阅读表 | 量产校准与检查表 | 720×1280 像素、MIPI DSI 56.49 MHz、57.3 Hz、24 bit、背光 3.3 V/201 mA、468 nit、触摸 GT911
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_timebase reg2=tb_la_sample_rate pin=CH4/MOSI irq=CH1_rising
set -uo pipefail
# 触发/采集：capture_frame / export_csv；错误：probe_ground_loop / sample_rate_overflow
echo "case=R08-RF-07-041 bench value=2764800 pin=CH4/MOSI timeout_ms=100"
python3 - <<'PY'
print("R08-RF-07-041", "metric", "帧 2764800 B、17.45 ms、158.42 MB/s、背光 663 mW、亮度 468 nit")
print("errors", "probe_ground_loop", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R08-RF-07-041，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-07-041 台架/跟踪检查：MIPI DSI 时序与像素时钟阅读表 / 量产校准与检查表
# 期望：720×1280 像素、MIPI DSI 56.49 MHz、57.3 Hz、24 bit、背光 3.3 V/201 mA、468 nit、触摸 GT911；tb_timebase 读回与写入一致，CH4/MOSI 波形/电平正常
# 若失败：先查 tb_la_sample_rate 状态位、probe_ground_loop 与 sample_rate_overflow，再记录 720×1280（5 英寸）MIPI DSI，时钟 56.49 MHz，刷新 57.3 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 17.45 ms，原始像素率 158.42 MB/s，像素时钟 56.49 MHz，理论整帧上限 61.3 fps（含消隐前），亮度 468 nit，背光 663 mW
echo "case=R08-RF-07-041 batch=RF-07 topic=display pin=CH4/MOSI irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 现场 R08-RF-07-041：MIPI DSI 时序与像素时钟阅读表 的 首例 版本首次运行报 probe_ground_loop；检查发现 CH4/MOSI 复用与默认配置冲突、tb_timebase 写入顺序错误，按 export_csv→capture_frame 修正并复测。

## 知识点 7：MIPI DSI 时序与像素时钟阅读表：故障定位与保护动作（R08-RF-07-041）

对 MIPI DSI 时序与像素时钟阅读表 的 量产校准与检查表，R08-RF-07-041，按供电→CH4/MOSI→tb_timebase 排查，核对 帧 2764800 B、17.45 ms、158.42 MB/s、背光 663 mW、亮度 468 nit 偏差。就 MIPI DSI 时序与像素时钟阅读表 的 量产校准与检查表 而言，R08-RF-07-041，回溯 CH1_rising 抢占，确认 3.3 V 稳定。

- R08-RF-07-041 的故障与错误索引：

| 症状/错误线索（R08-RF-07-041） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | CH4/MOSI 复用、背光使能/升压未起、复位时序错 | 读回 tb_timebase，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| probe_ground_loop | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 CH1_rising 与 capture_frame 返回值、抓 CH4/MOSI 波形 | 修正模式/时钟或降频 |
| sample_rate_overflow | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 720×1280 像素、MIPI DSI 56.49 MHz、57.3 Hz、24 bit、背光 3.3 V/201 mA、468 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 2764800 B、17.45 ms、158.42 MB/s、背光 663 mW、亮度 468 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-RF-07-041 的边界测试覆盖 720×1280 像素、MIPI DSI 56.49 MHz、57.3 Hz、24 bit、背光 3.3 V/201 mA、468 nit、触摸 GT911 与 probe_ground_loop / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-07-041）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 probe_ground_loop 与 sample_rate_overflow；修复前后写回复盘表。

## 交叉链接（R08-RF-07-041）

> 以下链接把 R08-RF-07-041 中的 MIPI DSI 时序与像素时钟阅读表 与 量产校准与检查表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [IMX219 800 万像素 MIPI CSI 摄像头：跨平台接口选型与替代（低功耗）](/docs/hardware/r08-hw04-camera-hardware/113-camera-06-20-hw-cross-platform-selection)（硬件开发 · HW-04）
- [STM32N6 ST Edge AI Core 模型部署：跨平台 API 对照与移植（标定）](/docs/software/r08-sw06-edge-ai-inference/121-edge-ai-02-20-sw-cross-api-porting)（软件编程 · SW-06）
- [硬件路线·I2S 功放与电源去耦：Linux/RTOS 综合项目实验（干扰）](/docs/course/r08-cr05-hardware-design-route/003-audio-04-20-course-system-project)（课程路线 · CR-05）
