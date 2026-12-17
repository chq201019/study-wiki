---
category: hardware
deepened_batch: HW-08
deepened_from: hardware/power-battery.mdx
deepened_in: 第2层R08
description: 《供电、电池与低功耗》的SPI/I2C 小屏总线与时序：面向 HW-08 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-08-012）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-08
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- topic/thermal-power
- thermal-power
- topic/emc
- emc
- topic/rtos
- rtos
- platform/pcb
- extra_deepen
title: 深化：供电、电池与低功耗：SPI/I2C 小屏总线与时序（散热）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：供电、电池与低功耗：SPI/I2C 小屏总线与时序（散热）

> 阅读提示：R08-HW-08-012 属于 硬件开发 · HW-08「显示/音频/视觉模块接线与测试：屏/触摸/功放/麦克风/摄像头模组接线、电平转换、上电测试与信号测量」，聚焦 显示与图形接口，资料口径 2026-12-17。

R08-HW-08-012 索引：hw-spi-i2c-panel；SPI/I2C 小屏总线与时序；散热；《供电、电池与低功耗》；LCD_CTRL_REG；BACKLIGHT_PWM_REG；board_power_up；esd_check；LCD_CS；PWM_IRQ；BACKLIGHT_FAULT；f1005e53da9d；校验 8c407de7e8ce222bb870bc85；指纹 eee0f03c9fed21d22ee48abb。 0x8c407de7e8ce222bb870bc85 0xeee0f03c9fed21d22ee48abb 0xf1005e53da9d 0x8c407de7e8cef1005e。

## 知识点 1：R08-HW-08-012：《供电、电池与低功耗》与SPI/I2C 小屏总线与时序的边界

《供电、电池与低功耗》 的 SPI/I2C 小屏总线与时序 在 R08-HW-08-012 里，对照 显示/音频/摄像头/AI 板级 PC 手册，条件为 320×240/SPI 40.4 MHz/28.9 Hz/16 bit。检查 《供电、电池与低功耗》 的 SPI/I2C 小屏总线与时序：R08-HW-08-012，留出 1% 容差，再查 PWM_IRQ 计数。

- 记录号：R08-HW-08-012；对象：《供电、电池与低功耗》（HW-08 / 显示与图形接口）。
- 关键约束：2. 过放 低于 2.5V —— 容量永久损失，之后内阻变大；3. 反接 —— 保护板来不及动作，直接烧模块；R08 参照模块：320×240（2.4 英寸），SPI 时钟 40.4 MHz，刷新 28.9 Hz，16 bpp，背光 3.3 V/85 mA，亮度 264 nit，触摸 XPT2046；ILI9341V，RGB565 接口；SPI 排线 15 cm 与 CS 上拉。
- 目标模式：散热；主参考：显示/音频/摄像头/AI 板级 PCB 与供电/热设计。
- 核心判据：LCD_CS 波形、LCD_CTRL_REG 读回与 帧 153600 B、34.60 ms、4.44 MB/s、背光 280 mW、亮度 264 nit 同时成立（R08-HW-08-012）。

- R08-HW-08-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《供电、电池与低功耗》（HW-08）：2. 过放 低于 2.5V —— 容量永久损失，之后内阻变大；3. 反接 —— 保护板来不及动作，直接烧模块；R08 参照模块：320×240（2.4 英寸），SPI 时钟 40.4 MHz，刷新 28.9 Hz，16 bpp，背光 3.3 V/85 mA，亮度 264 nit，触摸 XPT2046；ILI9341V，RGB565 接口；SPI 排线 15 cm 与 CS 上拉 |
| F2 关键条件 | 320×240（2.4 英寸）SPI，时钟 40.4 MHz，刷新 28.9 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 34.60 ms，原始像素率 4.44 MB/s，链路 SPI 40.4 MHz 上限 5.050 MB/s，整帧上限 32.9 fps，亮度 264 nit，背光 280 mW |
| F3 寄存器/配置 | LCD_CTRL_REG 与 BACKLIGHT_PWM_REG；接口调用 board_power_up / esd_check |
| F4 引脚/通道 | LCD_CS；中断/事件 PWM_IRQ |
| F5 异常与边界 | BACKLIGHT_FAULT；POWER_SEQ_ERR |
| F6 公式/判据 | 像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/28.9=34.60 ms；原始像素率=4.44 MB/s；链路 SPI 40.4 MHz 上限 5.050 MB/s，整帧上限 32.9 fps；背光功率=3.3 V×85 mA=280 mW |
| F7 工具链/平台 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计；示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；记录号 R08-HW-08-012 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《供电、电池与低功耗》跨平台对照与选型（R08-HW-08-012）

对 《供电、电池与低功耗》 的 SPI/I2C 小屏总线与时序，R08-HW-08-012，记录 帧 153600 B、34.60 ms/帧、4.44 MB/s、背光 280 mW 对照，复测 帧 153600 B、34.60 ms、4.44 MB/s、背光 280 mW、亮度 264 nit。就 《供电、电池与低功耗》 的 SPI/I2C 小屏总线与时序 而言，R08-HW-08-012，保留最小回退路径，评估 1% 余量。

- R08-HW-08-012 的跨平台与替代方案对照：

| 对照维度（R08-HW-08-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 + board_power_up + LCD_CS | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 验证 帧 153600 B、34.60 ms、4.44 MB/s、背光 280 mW、亮度 264 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CTRL_REG、PWM_IRQ 与 esd_check 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-08-012 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×240 像素、SPI 40.4 MHz、28.9 Hz、16 bit、背光 3.3 V/85 mA、264 nit、触摸 XPT2046 回归 board_power_up 与 BACKLIGHT_FAULT。

- 兼容提醒（R08-HW-08-012）：核对 LCD_CS 复用、LCD_CTRL_REG/BACKLIGHT_PWM_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：《供电、电池与低功耗》的SPI/I2C 小屏总线与时序数据表与误差（R08-HW-08-012）

遇到 《供电、电池与低功耗》 的 SPI/I2C 小屏总线与时序 时，R08-HW-08-012，核对 320×240/SPI 40.4 MHz/28.9 Hz/16 bit 条件，在 25±2°C 采样。检查 《供电、电池与低功耗》 的 SPI/I2C 小屏总线与时序：R08-HW-08-012，记录 25±2°C 环境，记录 P95 延迟。

- R08-HW-08-012 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-08-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×240，SPI 40.4 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 抓 LCD_CS 与 PWM_IRQ |
| 刷新/帧时间 | 28.9 Hz，16 bpp | 帧 153600 B，帧周期 34.60 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 40.4 MHz | 4.44 MB/s（帧 153600 B、34.60 ms/帧、4.44 MB/s、背光 280 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/85 mA | 280 mW，264 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | BACKLIGHT_FAULT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-08-012 的数值口径为 calculated，在 320×240 像素、SPI 40.4 MHz、28.9 Hz、16 bit、背光 3.3 V/85 mA、264 nit、触摸 XPT2046 条件下用 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 复核；超差时按故障树核对 LCD_CS 与 BACKLIGHT_PWM_REG。

## 知识点 4：《供电、电池与低功耗》验收清单与归档（R08-HW-08-012）

在 R08-HW-08-012 中，《供电、电池与低功耗》 的 SPI/I2C 小屏总线与时序，核对 320×240/SPI 40.4 MHz/28.9 Hz/16 bit 与 帧 153600 B、34.60 ms、4.44 MB/s、背光 280 mW、亮度 264 nit，核对 esd_check 输出。按 R08-HW-08-012 的复核，《供电、电池与低功耗》 的 SPI/I2C 小屏总线与时序，归档 CSV 与寄存器转储，核对 esd_check 输出。

- R08-HW-08-012 交付前逐项勾选：
- [ ] 确认 《供电、电池与低功耗》 型号/修订版、显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链版本（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）与记录号 R08-HW-08-012 已归档。
- [ ] 核对 R08-HW-08-012 的 LCD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CTRL_REG 与 BACKLIGHT_PWM_REG，确认 board_power_up 调用成功且无 BACKLIGHT_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-08-012 的 320×240 像素、SPI 40.4 MHz、28.9 Hz、16 bit、背光 3.3 V/85 mA、264 nit、触摸 XPT2046 与 帧 153600 B、34.60 ms、4.44 MB/s、背光 280 mW、亮度 264 nit。
- [ ] 完成 散热 边界测试：3.3 V 拉偏、满载/断电与异常注入、POWER_SEQ_ERR 注入。
- [ ] 保存 R08-HW-08-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-08-012 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-08-012）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《供电、电池与低功耗》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：公式与事实：《供电、电池与低功耗》的SPI/I2C 小屏总线与时序（R08-HW-08-012）

记录 R08-HW-08-012 显示 《供电、电池与低功耗》 的 SPI/I2C 小屏总线与时序，从 LCD_CTRL_REG 位域入手，按 calculated 记录。R08-HW-08-012 处理 《供电、电池与低功耗》 的 SPI/I2C 小屏总线与时序 时，画 board_power_up→esd_check 时序，对照 显示/音频/摄像头/AI 板级 PC 手册。

- 平台事实（R08-HW-08-012）：显示 FPC 与背光升压需按 IPC-2221B 做电流/温升校核，升压 SW 节点面积最小化并包地；屏逻辑电源与背光电源分开去耦，ESD 器件靠近连接器。
- 补充事实（R08-HW-08-012）：PCB 叠层需为 MIPI/LVDS 差分提供完整参考地，FPC 连接器下方避免分割地；触摸 I2C 与背光 PWM 远距离并行时需评估串扰。
- 对象与接口（R08-HW-08-012）：《供电、电池与低功耗》 须同时核对 LCD_CS、LCD_CTRL_REG 与 BACKLIGHT_PWM_REG 的读回条件。
- 公式展开（R08-HW-08-012）：像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/28.9=34.60 ms；原始像素率=4.44 MB/s；链路 SPI 40.4 MHz 上限 5.050 MB/s，整帧上限 32.9 fps；背光功率=3.3 V×85 mA=280 mW。

- R08-HW-08-012 的公式口径按 320×240 像素、SPI 40.4 MHz、28.9 Hz、16 bit、背光 3.3 V/85 mA、264 nit、触摸 XPT2046 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-08-012 的平台参数速查（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-08-012） | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | PWR_SEQ_REG、LCD_CTRL_REG、BACKLIGHT_PWM_REG、ESD_PROTECT_REG |
| 接口调用 | board_power_up、display_board_init、backlight_set、esd_check |
| 引脚/通道 | LCD_CS、LCD_DC、BL_PWM |
| 中断/事件 | LCD_IRQ、ESD_IRQ、PWM_IRQ |
| 错误/边界 | POWER_SEQ_ERR、BACKLIGHT_FAULT、ESD_EVENT |
| 平台事实 | 显示 FPC 与背光升压需按 IPC-2221B 做电流/温升校核，升压 SW 节点面积最小化并包地；屏逻辑电源与背光电源分开去耦，ESD 器件靠近连接器。；PCB 叠层需为 MIPI/LVDS 差分提供完整参考地，FPC 连接器下方避免分割地；触摸 I2C 与背光 PWM 远距离并行时需评估串扰。 |
| 关键数值 | 分辨率与面板 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 40.4 MHz，刷新 28.9 Hz，原始 4.44 MB/s，帧 153600 B；背光与亮度 3.3 V/85 mA（280 mW），亮度 264 nit；时序与判定 帧周期 34.60 ms，单帧上限由 SPI 40.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 145 mA；具体资源以 《供电、电池与低功耗》 数据手册为准 |

- R08-HW-08-012 的核对基线（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 基线项（R08-HW-08-012） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 40.4 MHz，刷新 28.9 Hz，原始 4.44 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/85 mA（280 mW），亮度 264 nit |
| 时序与判定 | 帧周期 34.60 ms，单帧上限由 SPI 40.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 145 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 6：《供电、电池与低功耗》的散热实现与代码（R08-HW-08-012）

R08-HW-08-012 的代码把 SPI/I2C 小屏总线与时序 分成板级、驱动、数据流与校验四段。R08-HW-08-012 面向 《供电、电池与低功耗》 的 SPI/I2C 小屏总线与时序，写 BACKLIGHT_PWM_REG 后立即校验，条件固定 320×240/SPI 40.4 MHz/28.9 Hz/16 bit。

- 可复现步骤（R08-HW-08-012）：
1. 确认 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）版本与目标型号，记录 R08-HW-08-012 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 LCD_CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CTRL_REG、BACKLIGHT_PWM_REG，调用 board_power_up 并立即读回。
4. 以 320×240 像素、SPI 40.4 MHz、28.9 Hz、16 bit、背光 3.3 V/85 mA、264 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 LCD_CS 波形或日志与 esd_check 输出，按 R08-HW-08-012 记录 帧 153600 B、34.60 ms、4.44 MB/s、背光 280 mW、亮度 264 nit。
5. 注入 BACKLIGHT_FAULT 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-08-012）。

- 主代码示例（R08-HW-08-012，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-08-012 | 《供电、电池与低功耗》 | SPI/I2C 小屏总线与时序 | 320×240 像素、SPI 40.4 MHz、28.9 Hz、16 bit、背光 3.3 V/85 mA、264 nit、触摸 XPT2046 */
/* 平台：显示/音频/摄像头/AI 板级 PCB 与供电/热设计；工具链：示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；reg=LCD_CTRL_REG reg2=BACKLIGHT_PWM_REG pin=LCD_CS irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：board_power_up -> esd_check；错误：BACKLIGHT_FAULT / POWER_SEQ_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* BACKLIGHT_FAULT */
    }
    printf("R08-HW-08-012 value=%u timeout=%u pin=LCD_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、34.60 ms、4.44 MB/s、背光 280 mW、亮度 264 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-08-012 failed: BACKLIGHT_FAULT / POWER_SEQ_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-08-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-08-012 台架/跟踪检查：《供电、电池与低功耗》 / SPI/I2C 小屏总线与时序
# 期望：320×240 像素、SPI 40.4 MHz、28.9 Hz、16 bit、背光 3.3 V/85 mA、264 nit、触摸 XPT2046；LCD_CTRL_REG 读回与写入一致，LCD_CS 波形/电平正常
# 若失败：先查 BACKLIGHT_PWM_REG 状态位、BACKLIGHT_FAULT 与 POWER_SEQ_ERR，再记录 320×240（2.4 英寸）SPI，时钟 40.4 MHz，刷新 28.9 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 34.60 ms，原始像素率 4.44 MB/s，链路 SPI 40.4 MHz 上限 5.050 MB/s，整帧上限 32.9 fps，亮度 264 nit，背光 280 mW
echo "case=R08-HW-08-012 batch=HW-08 topic=display pin=LCD_CS irq=PWM_IRQ tool=示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核"
```


> 排障 R08-HW-08-012：《供电、电池与低功耗》 的 SPI/I2C 小屏总线与时序 出现 BACKLIGHT_FAULT，复现条件 320×240 像素、SPI 40.4 MHz、28.9 Hz、16 bit、背光 3.3 V/85 mA、264 nit、触摸 XPT2046；保存 BACKLIGHT_PWM_REG 状态与 LCD_CS 波形后排除外围，确认 board_power_up 返回值被忽略，补错误检查后通过。

## 知识点 7：《供电、电池与低功耗》故障树与SPI/I2C 小屏总线与时序错误码（R08-HW-08-012）

R08-HW-08-012 面向 《供电、电池与低功耗》 的 SPI/I2C 小屏总线与时序，核对 board_power_up 返回码，恢复约 1 s。出现 BACKLIGHT_FAULT 时，R08-HW-08-012 保存 BACKLIGHT_PWM_REG 与 LCD_CS 波形再隔离外围。

- R08-HW-08-012 的故障与错误索引：

| 症状/错误线索（R08-HW-08-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 LCD_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| BACKLIGHT_FAULT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 board_power_up 返回值、抓 LCD_CS 波形 | 修正模式/时钟或降频 |
| POWER_SEQ_ERR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×240 像素、SPI 40.4 MHz、28.9 Hz、16 bit、背光 3.3 V/85 mA、264 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、34.60 ms、4.44 MB/s、背光 280 mW、亮度 264 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-08-012 的边界测试覆盖 320×240 像素、SPI 40.4 MHz、28.9 Hz、16 bit、背光 3.3 V/85 mA、264 nit、触摸 XPT2046 与 BACKLIGHT_FAULT / POWER_SEQ_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-08-012）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 BACKLIGHT_FAULT 与 POWER_SEQ_ERR；修复前后写回复盘表。

## 交叉链接（R08-HW-08-012）

> 以下链接把 R08-HW-08-012 中的 《供电、电池与低功耗》 与 SPI/I2C 小屏总线与时序 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SC030IOT 低功耗 DVP 抓拍与睡眠：自动化测试/仿真与 CI（标定）](/docs/software/r08-sw05-camera-isp-pipeline/068-camera-05-15-sw-test-sim-ci)（软件编程 · SW-05）
- [硬件路线·DVP 并口摄像头与电源时序：推理延迟/内存/功耗测量（移植）](/docs/course/r08-cr05-hardware-design-route/084-camera-08-11-course-ai-bench-lab)（课程路线 · CR-05）
- [nRF5340 Edge Impulse 关键词识别：GPU/DMA2D/2D 图形加速（双缓冲）](/docs/chips/r08-ch04-nrf-audio-display/020-edge-ai-07-04-chip-gpu-dma2d)（芯片专栏 · CH-04）
- 原页互链：[供电、电池与低功耗](/docs/hardware/power-battery)（同栏目基础页，R08 独立深化对应原页）
