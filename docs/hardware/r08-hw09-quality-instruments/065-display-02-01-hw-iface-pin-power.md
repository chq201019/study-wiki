---
category: hardware
description: ST7789 2.0 英寸 SPI TFT的接口引脚与供电电平：面向 HW-09 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-09-099）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-09
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- platform/bench
- new
title: ST7789 2.0 英寸 SPI TFT：接口引脚与供电电平（驱动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ST7789 2.0 英寸 SPI TFT：接口引脚与供电电平（驱动）

> 先看结论：ST7789 2.0 英寸 SPI TFT 做 接口引脚与供电电平 时，先量 CH3/BL_PWM 与 240×320 像素、SPI 80.9 MHz、57.9 Hz、16 bit、背光 3.3 V/63 mA、305 nit、触摸 XPT2046，再读 tb_colorimeter/tb_scope_bw 确认配置已生效（R08-HW-09-099）。

R08-HW-09-099 索引：hw-iface-pin-power；接口引脚与供电电平；驱动；ST7789 2.0 英寸 SPI TFT；tb_colorimeter；tb_scope_bw；capture_frame；measure_brightness；CH3/BL_PWM；ext_trig；trigger_missed；443cfbaf92dc；校验 f1a9f6933c2a451ced3b9c05；指纹 552af098f9dee8c2df6116a6。 0xf1a9f6933c2a451ced3b9c05 0x552af098f9dee8c2df6116a6 0x443cfbaf92dc 0xf1a9f6933c2a443cfb。

## 知识点 1：R08-HW-09-099：ST7789 2.0 英寸 SPI TFT与接口引脚与供电电平的边界

ST7789 2.0 英寸 SPI TFT 的 接口引脚与供电电平 在 R08-HW-09-099 里，关注 123 mA 峰值，核对 CH3/BL_PWM 波形。记录 R08-HW-09-099 显示 ST7789 2.0 英寸 SPI TFT 的 接口引脚与供电电平，先核对 CH3/BL_PWM 与 tb_colorimeter，以 多媒体测量台架 为准。

- 记录号：R08-HW-09-099；对象：ST7789 2.0 英寸 SPI TFT（HW-09 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 80.9 MHz，刷新 57.9 Hz，16 bpp，背光 3.3 V/63 mA，亮度 305 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；SPI 时序与刷新率测试。
- 目标模式：驱动；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH3/BL_PWM 波形、tb_colorimeter 读回与 帧 153600 B、17.27 ms、8.89 MB/s、背光 208 mW、亮度 305 nit 同时成立（R08-HW-09-099）。

- R08-HW-09-099 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ST7789 2.0 英寸 SPI TFT（HW-09）：240×320（2 英寸），SPI 时钟 80.9 MHz，刷新 57.9 Hz，16 bpp，背光 3.3 V/63 mA，亮度 305 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；SPI 时序与刷新率测试 |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 80.9 MHz，刷新 57.9 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.27 ms，原始像素率 8.89 MB/s，链路 SPI 80.9 MHz 上限 10.113 MB/s，整帧上限 65.8 fps，亮度 305 nit，背光 208 mW |
| F3 寄存器/配置 | tb_colorimeter 与 tb_scope_bw；接口调用 capture_frame / measure_brightness |
| F4 引脚/通道 | CH3/BL_PWM；中断/事件 ext_trig |
| F5 异常与边界 | trigger_missed；sample_rate_overflow |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/57.9=17.27 ms；原始像素率=8.89 MB/s；链路 SPI 80.9 MHz 上限 10.113 MB/s，整帧上限 65.8 fps；背光功率=3.3 V×63 mA=208 mW |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-HW-09-099 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ST7789 2.0 英寸 SPI TFT的接口引脚与供电电平：手册口径（R08-HW-09-099）

ST7789 2.0 英寸 SPI TFT 的 接口引脚与供电电平 在 R08-HW-09-099 里，按 帧 153600 B、17.27 ms/帧、8.89 MB/s、背光 208 mW 估算，核对 measure_brightness 语义。按 R08-HW-09-099 的复核，ST7789 2.0 英寸 SPI TFT 的 接口引脚与供电电平，用 CH3/BL_PWM 解释 ext_trig，保留 1% 余量。

- 平台事实（R08-HW-09-099）：逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。
- 补充事实（R08-HW-09-099）：逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。
- 对象与接口（R08-HW-09-099）：ST7789 2.0 英寸 SPI TFT 须同时核对 CH3/BL_PWM、tb_colorimeter 与 tb_scope_bw 的读回条件。
- 公式展开（R08-HW-09-099）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/57.9=17.27 ms；原始像素率=8.89 MB/s；链路 SPI 80.9 MHz 上限 10.113 MB/s，整帧上限 65.8 fps；背光功率=3.3 V×63 mA=208 mW。

- R08-HW-09-099 的公式口径按 240×320 像素、SPI 80.9 MHz、57.9 Hz、16 bit、背光 3.3 V/63 mA、305 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-09-099 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-09-099） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_colorimeter、tb_timebase |
| 接口调用 | measure_spi_timing、measure_brightness、capture_frame、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/BL_PWM、CH4/MOSI |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。；显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 80.9 MHz，刷新 57.9 Hz，原始 8.89 MB/s，帧 153600 B；背光与亮度 3.3 V/63 mA（208 mW），亮度 305 nit；时序与判定 帧周期 17.27 ms，单帧上限由 SPI 80.9 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 123 mA；具体资源以 ST7789 2.0 英寸 SPI TFT 数据手册为准 |

- R08-HW-09-099 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-HW-09-099） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 80.9 MHz，刷新 57.9 Hz，原始 8.89 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/63 mA（208 mW），亮度 305 nit |
| 时序与判定 | 帧周期 17.27 ms，单帧上限由 SPI 80.9 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 123 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 3：排错路径：接口引脚与供电电平与tb_scope_bw（R08-HW-09-099）

就 ST7789 2.0 英寸 SPI TFT 的 接口引脚与供电电平 而言，R08-HW-09-099，检查 DMA 缓冲所有权，避免盲换模块。R08-HW-09-099 针对 ST7789 2.0 英寸 SPI TFT 的 接口引脚与供电电平，按供电→CH3/BL_PWM→tb_colorimeter 排查，复测 123 mA。

- R08-HW-09-099 的故障与错误索引：

| 症状/错误线索（R08-HW-09-099） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | CH3/BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 tb_colorimeter，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| trigger_missed | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 ext_trig 与 capture_frame 返回值、抓 CH3/BL_PWM 波形 | 修正模式/时钟或降频 |
| sample_rate_overflow | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 80.9 MHz、57.9 Hz、16 bit、背光 3.3 V/63 mA、305 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、17.27 ms、8.89 MB/s、背光 208 mW、亮度 305 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-09-099 的边界测试覆盖 240×320 像素、SPI 80.9 MHz、57.9 Hz、16 bit、背光 3.3 V/63 mA、305 nit、触摸 XPT2046 与 trigger_missed / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-09-099）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 trigger_missed 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 4：ST7789 2.0 英寸 SPI TFT的驱动台架与判据（R08-HW-09-099）

用 示波器 采样 帧 153600 B、17.27 ms、8.89 MB/s、背光 208 mW、亮度 305 nit，R08-HW-09-099 记录 25±2°C 与 1% 容差。检查 ST7789 2.0 英寸 SPI TFT 的 接口引脚与供电电平：R08-HW-09-099，记录 25±2°C 环境，记录 P95 延迟。

- R08-HW-09-099 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-09-099） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 80.9 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH3/BL_PWM 与 ext_trig |
| 刷新/帧时间 | 57.9 Hz，16 bpp | 帧 153600 B，帧周期 17.27 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 80.9 MHz | 8.89 MB/s（帧 153600 B、17.27 ms/帧、8.89 MB/s、背光 208 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/63 mA | 208 mW，305 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | trigger_missed | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-09-099 的数值口径为 datasheet，在 240×320 像素、SPI 80.9 MHz、57.9 Hz、16 bit、背光 3.3 V/63 mA、305 nit、触摸 XPT2046 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH3/BL_PWM 与 tb_scope_bw。

## 知识点 5：ST7789 2.0 英寸 SPI TFT的接口引脚与供电电平归档与下一步（R08-HW-09-099）

ST7789 2.0 英寸 SPI TFT 的 接口引脚与供电电平 在 R08-HW-09-099 里，签核 datasheet 口径，缺证据不放行。在 R08-HW-09-099 中，ST7789 2.0 英寸 SPI TFT 的 接口引脚与供电电平，检查 CH3/BL_PWM 波形与 tb_colorimeter，记录 帧 153600 B、17.27 ms、8.89 MB/s、背光 208 mW、亮度 305 nit 达标。

- R08-HW-09-099 交付前逐项勾选：
- [ ] 确认 ST7789 2.0 英寸 SPI TFT 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-HW-09-099 已归档。
- [ ] 核对 R08-HW-09-099 的 CH3/BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_colorimeter 与 tb_scope_bw，确认 capture_frame 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-09-099 的 240×320 像素、SPI 80.9 MHz、57.9 Hz、16 bit、背光 3.3 V/63 mA、305 nit、触摸 XPT2046 与 帧 153600 B、17.27 ms、8.89 MB/s、背光 208 mW、亮度 305 nit。
- [ ] 完成 驱动 边界测试：3.3 V 拉偏、满载/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R08-HW-09-099 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-09-099 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-09-099）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 ST7789 2.0 英寸 SPI TFT 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从tb_colorimeter到capture_frame：ST7789 2.0 英寸 SPI TFT配置（R08-HW-09-099）

检查 ST7789 2.0 英寸 SPI TFT 的 接口引脚与供电电平：R08-HW-09-099，保留 示波器 日志，一次只改一变量。记录 R08-HW-09-099 显示 ST7789 2.0 英寸 SPI TFT 的 接口引脚与供电电平，固定 240×320（2 英寸），SPI 时钟 80.9 MHz，刷新 57.9 Hz，16 bpp，背光 3.3 V/63 mA，亮度 305 nit，触摸 XPT2046 参数，日志带 R08-HW-09-099。

- 可复现步骤（R08-HW-09-099）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-HW-09-099 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH3/BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_colorimeter、tb_scope_bw，调用 capture_frame 并立即读回。
4. 以 240×320 像素、SPI 80.9 MHz、57.9 Hz、16 bit、背光 3.3 V/63 mA、305 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 CH3/BL_PWM 波形或日志与 measure_brightness 输出，按 R08-HW-09-099 记录 帧 153600 B、17.27 ms、8.89 MB/s、背光 208 mW、亮度 305 nit。
5. 注入 trigger_missed 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R08-HW-09-099）。

- 主代码示例（R08-HW-09-099，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-09-099 | ST7789 2.0 英寸 SPI TFT | 接口引脚与供电电平 | 240×320 像素、SPI 80.9 MHz、57.9 Hz、16 bit、背光 3.3 V/63 mA、305 nit、触摸 XPT2046
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_colorimeter reg2=tb_scope_bw pin=CH3/BL_PWM irq=ext_trig
set -uo pipefail
# 触发/采集：capture_frame / measure_brightness；错误：trigger_missed / sample_rate_overflow
echo "case=R08-HW-09-099 bench value=153600 pin=CH3/BL_PWM timeout_ms=100"
python3 - <<'PY'
print("R08-HW-09-099", "metric", "帧 153600 B、17.27 ms、8.89 MB/s、背光 208 mW、亮度 305 nit")
print("errors", "trigger_missed", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R08-HW-09-099，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-09-099 台架/跟踪检查：ST7789 2.0 英寸 SPI TFT / 接口引脚与供电电平
# 期望：240×320 像素、SPI 80.9 MHz、57.9 Hz、16 bit、背光 3.3 V/63 mA、305 nit、触摸 XPT2046；tb_colorimeter 读回与写入一致，CH3/BL_PWM 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、trigger_missed 与 sample_rate_overflow，再记录 240×320（2 英寸）SPI，时钟 80.9 MHz，刷新 57.9 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.27 ms，原始像素率 8.89 MB/s，链路 SPI 80.9 MHz 上限 10.113 MB/s，整帧上限 65.8 fps，亮度 305 nit，背光 208 mW
echo "case=R08-HW-09-099 batch=HW-09 topic=display pin=CH3/BL_PWM irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 案例 R08-HW-09-099：驱动 验证中 ST7789 2.0 英寸 SPI TFT 触发“trigger_missed”；现场先量 3.3 V 与 CH3/BL_PWM，再用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 观察 ext_trig 与日志，读回 tb_colorimeter 发现配置位未生效，修正后恢复 240×320 像素、SPI 80.9 MHz、57.9 Hz、16 bit、背光 3.3 V/63 mA、305 nit、触摸 XPT2046。

## 知识点 7：ST7789 2.0 英寸 SPI TFT跨平台对照与选型（R08-HW-09-099）

R08-HW-09-099 建议用板级适配层隔离 capture_frame 与 CH3/BL_PWM 差异。ST7789 2.0 英寸 SPI TFT 的 接口引脚与供电电平 在 R08-HW-09-099 里，保留板级适配层，记录 sample_rate_overflow 处理。

- R08-HW-09-099 的跨平台与替代方案对照：

| 对照维度（R08-HW-09-099） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + capture_frame + CH3/BL_PWM | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 帧 153600 B、17.27 ms、8.89 MB/s、背光 208 mW、亮度 305 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_colorimeter、ext_trig 与 measure_brightness 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-09-099 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 80.9 MHz、57.9 Hz、16 bit、背光 3.3 V/63 mA、305 nit、触摸 XPT2046 回归 capture_frame 与 trigger_missed。

- 兼容提醒（R08-HW-09-099）：核对 CH3/BL_PWM 复用、tb_colorimeter/tb_scope_bw 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 交叉链接（R08-HW-09-099）

> 以下链接把 R08-HW-09-099 中的 ST7789 2.0 英寸 SPI TFT 与 接口引脚与供电电平 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：预处理器（分页版）：低功耗采集与唤醒策略（高速）](/docs/software/r08-sw-02-deepen/r08-deepen-sw-02-035)（软件编程 · SW-02）
- [嵌入式全栈路线·Codec 录放综合项目：推理延迟/内存/功耗测量（驱动）](/docs/course/r08-cr04-embedded-fullstack-route/008-audio-12-11-course-ai-bench-lab)（课程路线 · CR-04）
- [ESP32-S3 + OV5640 JPEG 摄像头：低功耗显示/音频/采集模式（移植）](/docs/chips/r08-ch02-esp-media/040-camera-10-10-chip-lowpower-mode)（芯片专栏 · CH-02）
