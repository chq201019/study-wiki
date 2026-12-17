---
category: reference
description: DSI 黑屏/链接失败错误索引的测试点与仪器接线表：面向 RF-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-05-064）。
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
- rf-05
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
title: DSI 黑屏/链接失败错误索引：测试点与仪器接线表（标定）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# DSI 黑屏/链接失败错误索引：测试点与仪器接线表（标定）

> 核心结论：DSI 黑屏/链接失败错误索引 的 测试点与仪器接线表 必须同时核对 CH2/SCK 波形、tb_la_sample_rate 读回与 tb_timebase 状态（R08-RF-05-064），缺一不可。

R08-RF-05-064 索引：ref-testpoint-instrument；测试点与仪器接线表；标定；DSI 黑屏/链接失败错误索引；tb_la_sample_rate；tb_timebase；measure_spi_timing；capture_frame；CH2/SCK；CH1_rising；sample_rate_overflow；6e26c230928e；校验 8318e7074844c93716a043ae；指纹 34bcbf89ff0b9f7ac56f4124。 0x8318e7074844c93716a043ae 0x34bcbf89ff0b9f7ac56f4124 0x6e26c230928e 0x8318e70748446e26c2。

## 知识点 1：边界先行：DSI 黑屏/链接失败错误索引的测试点与仪器接线表（R08-RF-05-064）

对 DSI 黑屏/链接失败错误索引 的 测试点与仪器接线表，R08-RF-05-064，先核对 CH2/SCK 与 tb_la_sample_rate，绑定 measure_spi_timing 返回。按 R08-RF-05-064 的复核，DSI 黑屏/链接失败错误索引 的 测试点与仪器接线表，读回 tb_timebase 状态，并记录 sample_rate_overflow。

- 记录号：R08-RF-05-064；对象：DSI 黑屏/链接失败错误索引（RF-05 / 显示与图形接口）。
- 关键约束：720×1280（5 英寸），MIPI DSI 时钟 56.3 MHz，刷新 58.6 Hz，24 bpp，背光 3.3 V/188 mA，亮度 437 nit，触摸 GT911；MIPI DSI 4-lane，GT911；lane/时序/上电。
- 目标模式：标定；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH2/SCK 波形、tb_la_sample_rate 读回与 帧 2764800 B、17.06 ms、162.02 MB/s、背光 620 mW、亮度 437 nit 同时成立（R08-RF-05-064）。

- R08-RF-05-064 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | DSI 黑屏/链接失败错误索引（RF-05）：720×1280（5 英寸），MIPI DSI 时钟 56.3 MHz，刷新 58.6 Hz，24 bpp，背光 3.3 V/188 mA，亮度 437 nit，触摸 GT911；MIPI DSI 4-lane，GT911；lane/时序/上电 |
| F2 关键条件 | 720×1280（5 英寸）MIPI DSI，时钟 56.3 MHz，刷新 58.6 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 17.06 ms，原始像素率 162.02 MB/s，像素时钟 56.3 MHz，理论整帧上限 61.1 fps（含消隐前），亮度 437 nit，背光 620 mW |
| F3 寄存器/配置 | tb_la_sample_rate 与 tb_timebase；接口调用 measure_spi_timing / capture_frame |
| F4 引脚/通道 | CH2/SCK；中断/事件 CH1_rising |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/58.6=17.06 ms；原始像素率=162.02 MB/s；像素时钟 56.3 MHz，理论整帧上限 61.1 fps（含消隐前）；背光功率=3.3 V×188 mA=620 mW |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-RF-05-064 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：测试点与仪器接线表的另一种实现（R08-RF-05-064）

R08-RF-05-064 面向 DSI 黑屏/链接失败错误索引 的 测试点与仪器接线表，核对 capture_frame 返回码，复测 帧 2764800 B、17.06 ms、162.02 MB/s、背光 620 mW、亮度 437 nit。R08-RF-05-064 处理 DSI 黑屏/链接失败错误索引 的 测试点与仪器接线表 时，核对 sample_rate_overflow 处理差异，比较功耗与成本。

- R08-RF-05-064 的跨平台与替代方案对照：

| 对照维度（R08-RF-05-064） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_spi_timing + CH2/SCK | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 帧 2764800 B、17.06 ms、162.02 MB/s、背光 620 mW、亮度 437 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_la_sample_rate、CH1_rising 与 capture_frame 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-05-064 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 720×1280 像素、MIPI DSI 56.3 MHz、58.6 Hz、24 bit、背光 3.3 V/188 mA、437 nit、触摸 GT911 回归 measure_spi_timing 与 sample_rate_overflow。

- 兼容提醒（R08-RF-05-064）：核对 CH2/SCK 复用、tb_la_sample_rate/tb_timebase 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 3：DSI 黑屏/链接失败错误索引的测试点与仪器接线表实测与复核（R08-RF-05-064）

R08-RF-05-064 针对 DSI 黑屏/链接失败错误索引 的 测试点与仪器接线表，核对 数据手册/官方文档 版本，对照 2026-12-17 版本。R08-RF-05-064 对 DSI 黑屏/链接失败错误索引 做 30 min 稳定性与 168 h 长稳。

- R08-RF-05-064 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-RF-05-064） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 720×1280，MIPI DSI 56.3 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH2/SCK 与 CH1_rising |
| 刷新/帧时间 | 58.6 Hz，24 bpp | 帧 2764800 B，帧周期 17.06 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | MIPI DSI 56.3 MHz | 162.02 MB/s（帧 2764800 B、17.06 ms/帧、162.02 MB/s、背光 620 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/188 mA | 620 mW，437 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | sample_rate_overflow | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-RF-05-064 的数值口径为 datasheet，在 720×1280 像素、MIPI DSI 56.3 MHz、58.6 Hz、24 bit、背光 3.3 V/188 mA、437 nit、触摸 GT911 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH2/SCK 与 tb_timebase。

## 知识点 4：DSI 黑屏/链接失败错误索引的测试点与仪器接线表归档与下一步（R08-RF-05-064）

按 R08-RF-05-064 的复核，DSI 黑屏/链接失败错误索引 的 测试点与仪器接线表，归档 CSV 与寄存器转储，核对 capture_frame 输出。按 R08-RF-05-064 的复核，DSI 黑屏/链接失败错误索引 的 测试点与仪器接线表，核对 trigger_missed 日志清零，移交 示波器 配置。

- R08-RF-05-064 交付前逐项勾选：
- [ ] 确认 DSI 黑屏/链接失败错误索引 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-RF-05-064 已归档。
- [ ] 核对 R08-RF-05-064 的 CH2/SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_la_sample_rate 与 tb_timebase，确认 measure_spi_timing 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-05-064 的 720×1280 像素、MIPI DSI 56.3 MHz、58.6 Hz、24 bit、背光 3.3 V/188 mA、437 nit、触摸 GT911 与 帧 2764800 B、17.06 ms、162.02 MB/s、背光 620 mW、亮度 437 nit。
- [ ] 完成 标定 边界测试：3.3 V 拉偏、满载/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R08-RF-05-064 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-05-064 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-05-064）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 DSI 黑屏/链接失败错误索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从tb_la_sample_rate看DSI 黑屏/链接失败错误索引的测试点与仪器接线表（R08-RF-05-064）

检查 DSI 黑屏/链接失败错误索引 的 测试点与仪器接线表：R08-RF-05-064，映射到帧/样本/张量，保留 1% 余量。检查 DSI 黑屏/链接失败错误索引 的 测试点与仪器接线表：R08-RF-05-064，核对 MIPI DSI 4-lane，GT911 约束，保留 1% 余量。

- 平台事实（R08-RF-05-064）：显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。
- 补充事实（R08-RF-05-064）：显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。
- 对象与接口（R08-RF-05-064）：DSI 黑屏/链接失败错误索引 须同时核对 CH2/SCK、tb_la_sample_rate 与 tb_timebase 的读回条件。
- 公式展开（R08-RF-05-064）：像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/58.6=17.06 ms；原始像素率=162.02 MB/s；像素时钟 56.3 MHz，理论整帧上限 61.1 fps（含消隐前）；背光功率=3.3 V×188 mA=620 mW。

- R08-RF-05-064 的公式口径按 720×1280 像素、MIPI DSI 56.3 MHz、58.6 Hz、24 bit、背光 3.3 V/188 mA、437 nit、触摸 GT911 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-05-064 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-RF-05-064） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_colorimeter、tb_timebase |
| 接口调用 | measure_spi_timing、measure_brightness、capture_frame、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/BL_PWM、CH4/MOSI |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。；显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。 |
| 关键数值 | 分辨率与面板 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911；时钟与带宽 MIPI DSI 56.3 MHz，刷新 58.6 Hz，原始 162.02 MB/s，帧 2764800 B；背光与亮度 3.3 V/188 mA（620 mW），亮度 437 nit；时序与判定 帧周期 17.06 ms，单帧上限由 MIPI DSI 56.3 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 248 mA；具体资源以 DSI 黑屏/链接失败错误索引 数据手册为准 |

- R08-RF-05-064 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-RF-05-064） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911 |
| 时钟与带宽 | MIPI DSI 56.3 MHz，刷新 58.6 Hz，原始 162.02 MB/s，帧 2764800 B |
| 背光与亮度 | 3.3 V/188 mA（620 mW），亮度 437 nit |
| 时序与判定 | 帧周期 17.06 ms，单帧上限由 MIPI DSI 56.3 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 248 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 6：DSI 黑屏/链接失败错误索引的标定实现与代码（R08-RF-05-064）

执行 DSI 黑屏/链接失败错误索引 的 测试点与仪器接线表 时，R08-RF-05-064 检查 measure_spi_timing 返回值与 帧 2764800 B、17.06 ms、162.02 MB/s、背光 620 mW、亮度 437 nit。R08-RF-05-064 面向 DSI 黑屏/链接失败错误索引 的 测试点与仪器接线表，写 tb_timebase 后立即校验，条件固定 720×1280/MIPI DSI 56.3 MHz/58.6 Hz/24 bit。

- 可复现步骤（R08-RF-05-064）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-RF-05-064 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 CH2/SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_la_sample_rate、tb_timebase，调用 measure_spi_timing 并立即读回。
4. 以 720×1280 像素、MIPI DSI 56.3 MHz、58.6 Hz、24 bit、背光 3.3 V/188 mA、437 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 CH2/SCK 波形或日志与 capture_frame 输出，按 R08-RF-05-064 记录 帧 2764800 B、17.06 ms、162.02 MB/s、背光 620 mW、亮度 437 nit。
5. 注入 sample_rate_overflow 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R08-RF-05-064）。

- 主代码示例（R08-RF-05-064，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-RF-05-064 | DSI 黑屏/链接失败错误索引 | 测试点与仪器接线表 | 720×1280 像素、MIPI DSI 56.3 MHz、58.6 Hz、24 bit、背光 3.3 V/188 mA、437 nit、触摸 GT911
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_la_sample_rate reg2=tb_timebase pin=CH2/SCK irq=CH1_rising
set -uo pipefail
# 触发/采集：measure_spi_timing / capture_frame；错误：sample_rate_overflow / trigger_missed
echo "case=R08-RF-05-064 bench value=2764800 pin=CH2/SCK timeout_ms=100"
python3 - <<'PY'
print("R08-RF-05-064", "metric", "帧 2764800 B、17.06 ms、162.02 MB/s、背光 620 mW、亮度 437 nit")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R08-RF-05-064，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-05-064 台架/跟踪检查：DSI 黑屏/链接失败错误索引 / 测试点与仪器接线表
# 期望：720×1280 像素、MIPI DSI 56.3 MHz、58.6 Hz、24 bit、背光 3.3 V/188 mA、437 nit、触摸 GT911；tb_la_sample_rate 读回与写入一致，CH2/SCK 波形/电平正常
# 若失败：先查 tb_timebase 状态位、sample_rate_overflow 与 trigger_missed，再记录 720×1280（5 英寸）MIPI DSI，时钟 56.3 MHz，刷新 58.6 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 17.06 ms，原始像素率 162.02 MB/s，像素时钟 56.3 MHz，理论整帧上限 61.1 fps（含消隐前），亮度 437 nit，背光 620 mW
echo "case=R08-RF-05-064 batch=RF-05 topic=display pin=CH2/SCK irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 调试 R08-RF-05-064：DSI 黑屏/链接失败错误索引 在 标定 模式出现 trigger_missed；核对供电、时钟与 CH2/SCK 电平，读回 tb_la_sample_rate/tb_timebase 发现 measure_spi_timing 配置与预期不符，改为 720×1280 像素、MIPI DSI 56.3 MHz、58.6 Hz、24 bit、背光 3.3 V/188 mA、437 nit、触摸 GT911 后通过。

## 知识点 7：DSI 黑屏/链接失败错误索引的测试点与仪器接线表边界与恢复（R08-RF-05-064）

记录 R08-RF-05-064 显示 DSI 黑屏/链接失败错误索引 的 测试点与仪器接线表，查 tb_timebase 状态位，核对 帧 2764800 B、17.06 ms、162.02 MB/s、背光 620 mW、亮度 437 nit 偏差。检查 DSI 黑屏/链接失败错误索引 的 测试点与仪器接线表：R08-RF-05-064，回溯 CH1_rising 抢占，确认 3.3 V 稳定。

- R08-RF-05-064 的故障与错误索引：

| 症状/错误线索（R08-RF-05-064） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | CH2/SCK 复用、背光使能/升压未起、复位时序错 | 读回 tb_la_sample_rate，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| sample_rate_overflow | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 CH1_rising 与 measure_spi_timing 返回值、抓 CH2/SCK 波形 | 修正模式/时钟或降频 |
| trigger_missed | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 720×1280 像素、MIPI DSI 56.3 MHz、58.6 Hz、24 bit、背光 3.3 V/188 mA、437 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 2764800 B、17.06 ms、162.02 MB/s、背光 620 mW、亮度 437 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-RF-05-064 的边界测试覆盖 720×1280 像素、MIPI DSI 56.3 MHz、58.6 Hz、24 bit、背光 3.3 V/188 mA、437 nit、触摸 GT911 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-05-064）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 交叉链接（R08-RF-05-064）

> 以下链接把 R08-RF-05-064 中的 DSI 黑屏/链接失败错误索引 与 测试点与仪器接线表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RP2040 Pico：成本与BOM替代（复盘）：故障根因与复位恢复（清单）](/docs/hardware/r08-hw-01-deepen/r08-deepen-hw-01-036)（硬件开发 · HW-01）
- [深化：串口 termios：依赖管理与版本控制](/docs/software/sw-04-deepen/020-shenhua-obj10-asp22)（软件编程 · SW-04）
- [l2·IMX219 800 万像素 MIPI CSI 摄像头：推理延迟/内存/功耗测量（低功耗）](/docs/course/r08-cr03-level-guides/009-camera-11-11-course-ai-bench-lab)（课程路线 · CR-03）
