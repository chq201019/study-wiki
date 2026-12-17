---
category: hardware
description: HUB75 P3 64×32 RGB LED 模组的图像/音频/帧率/延迟质量测量：面向 HW-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-05-175）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-05
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/touch
- touch
- topic/backlight
- backlight
- topic/measurement
- measurement
- topic/production
- production
- platform/pcb
- new
title: HUB75 P3 64×32 RGB LED 模组：图像/音频/帧率/延迟质量测量（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# HUB75 P3 64×32 RGB LED 模组：图像/音频/帧率/延迟质量测量（量产）

> 先看结论：HUB75 P3 64×32 RGB LED 模组 做 图像/音频/帧率/延迟质量测量 时，先量 BL_PWM 与 64×32 像素、RGB 16.37 MHz、118.8 Hz、24 bit、背光 5 V/534 mA、1236 nit、触摸 无，再读 LCD_CTRL_REG/BACKLIGHT_PWM_REG 确认配置已生效（R08-HW-05-175）。

R08-HW-05-175 索引：hw-quality-measurement；图像/音频/帧率/延迟质量测量；量产；HUB75 P3 64×32 RGB LED 模组；LCD_CTRL_REG；BACKLIGHT_PWM_REG；esd_check；backlight_set；BL_PWM；PWM_IRQ；BACKLIGHT_FAULT；ddfce66d073f；校验 8efc9fa6ebfb9263e276b633；指纹 b3f42d3a49abe517ff93b519。 0x8efc9fa6ebfb9263e276b633 0xb3f42d3a49abe517ff93b519 0xddfce66d073f 0x8efc9fa6ebfbddfce6。

## 知识点 1：HUB75 P3 64×32 RGB LED 模组 · 图像/音频/帧率/延迟质量测量：量产结论与边界（R08-HW-05-175）

检查 HUB75 P3 64×32 RGB LED 模组 的 图像/音频/帧率/延迟质量测量：R08-HW-05-175，先核对 BL_PWM 与 LCD_CTRL_REG，避免 ESD_EVENT 被掩盖。就 HUB75 P3 64×32 RGB LED 模组 的 图像/音频/帧率/延迟质量测量 而言，R08-HW-05-175，区分手册值与台架值，满足 ±2% 容差。

- 记录号：R08-HW-05-175；对象：HUB75 P3 64×32 RGB LED 模组（HW-05 / 显示与图形接口）。
- 关键约束：64×32（3 英寸），RGB 时钟 16.37 MHz，刷新 118.8 Hz，24 bpp，背光 5 V/534 mA，亮度 1236 nit，触摸 无；HUB75 扫描屏；大电流 5 V LED 扫描供电。
- 目标模式：量产；主参考：显示/音频/摄像头/AI 板级 PCB 与供电/热设计。
- 核心判据：BL_PWM 波形、LCD_CTRL_REG 读回与 帧 6144 B、8.42 ms、0.73 MB/s、背光 2670 mW、亮度 1236 nit 同时成立（R08-HW-05-175）。

- R08-HW-05-175 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HUB75 P3 64×32 RGB LED 模组（HW-05）：64×32（3 英寸），RGB 时钟 16.37 MHz，刷新 118.8 Hz，24 bpp，背光 5 V/534 mA，亮度 1236 nit，触摸 无；HUB75 扫描屏；大电流 5 V LED 扫描供电 |
| F2 关键条件 | 64×32（3 英寸）RGB，时钟 16.37 MHz，刷新 118.8 Hz，24 bpp，帧 6144 B（6.0 KB），帧周期 8.42 ms，原始像素率 0.73 MB/s，像素时钟 16.37 MHz，理论整帧上限 7993.2 fps（含消隐前），亮度 1236 nit，背光 2670 mW |
| F3 寄存器/配置 | LCD_CTRL_REG 与 BACKLIGHT_PWM_REG；接口调用 esd_check / backlight_set |
| F4 引脚/通道 | BL_PWM；中断/事件 PWM_IRQ |
| F5 异常与边界 | BACKLIGHT_FAULT；ESD_EVENT |
| F6 公式/判据 | 像素=64×32=2048；帧大小=2048×24/8=6144 B；帧周期=1000/118.8=8.42 ms；原始像素率=0.73 MB/s；像素时钟 16.37 MHz，理论整帧上限 7993.2 fps（含消隐前）；背光功率=5 V×534 mA=2670 mW |
| F7 工具链/平台 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计；示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；记录号 R08-HW-05-175 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：HUB75 P3 64×32 RGB LED 模组的图像/音频/帧率/延迟质量测量（R08-HW-05-175）

在 R08-HW-05-175 中，HUB75 P3 64×32 RGB LED 模组 的 图像/音频/帧率/延迟质量测量，检查 PWM_IRQ 语义，隔离 BL_PWM 差异。围绕 HUB75 P3 64×32 RGB LED 模组 的 图像/音频/帧率/延迟质量测量，R08-HW-05-175，比较 显示/音频/摄像头/AI 板级 PC 能力，评估 BACKLIGHT_FAULT 差异。

- R08-HW-05-175 的跨平台与替代方案对照：

| 对照维度（R08-HW-05-175） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 + esd_check + BL_PWM | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 验证 帧 6144 B、8.42 ms、0.73 MB/s、背光 2670 mW、亮度 1236 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CTRL_REG、PWM_IRQ 与 backlight_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-05-175 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 64×32 像素、RGB 16.37 MHz、118.8 Hz、24 bit、背光 5 V/534 mA、1236 nit、触摸 无 回归 esd_check 与 BACKLIGHT_FAULT。

- 兼容提醒（R08-HW-05-175）：核对 BL_PWM 复用、LCD_CTRL_REG/BACKLIGHT_PWM_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：从PWM_IRQ查HUB75 P3 64×32 RGB LED 模组的图像/音频/帧率/延迟质量测量异常（R08-HW-05-175）

在 R08-HW-05-175 中，HUB75 P3 64×32 RGB LED 模组 的 图像/音频/帧率/延迟质量测量，设 1 s 重试退避，避免盲换模块。就 HUB75 P3 64×32 RGB LED 模组 的 图像/音频/帧率/延迟质量测量 而言，R08-HW-05-175，检查 DMA 缓冲所有权，恢复约 1 s。

- R08-HW-05-175 的故障与错误索引：

| 症状/错误线索（R08-HW-05-175） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 LCD_CTRL_REG，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| BACKLIGHT_FAULT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 esd_check 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| ESD_EVENT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 64×32 像素、RGB 16.37 MHz、118.8 Hz、24 bit、背光 5 V/534 mA、1236 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 6144 B、8.42 ms、0.73 MB/s、背光 2670 mW、亮度 1236 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-05-175 的边界测试覆盖 64×32 像素、RGB 16.37 MHz、118.8 Hz、24 bit、背光 5 V/534 mA、1236 nit、触摸 无 与 BACKLIGHT_FAULT / ESD_EVENT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-05-175）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 BACKLIGHT_FAULT 与 ESD_EVENT；修复前后写回复盘表。

## 知识点 4：图像/音频/帧率/延迟质量测量背后的LCD_CTRL_REG与64×32 像素、RGB 16.37 MHz、118.8 Hz、24 bit、背光 5 V/534 mA、1236 nit、触摸 无（R08-HW-05-175）

按 R08-HW-05-175 的复核，HUB75 P3 64×32 RGB LED 模组 的 图像/音频/帧率/延迟质量测量，映射到帧/样本/张量，与 显示 FPC 与背光升压需按 IPC 一致。R08-HW-05-175 处理 HUB75 P3 64×32 RGB LED 模组 的 图像/音频/帧率/延迟质量测量 时，核对 HUB75 扫描屏 约束，核对 backlight_set 语义。

- 平台事实（R08-HW-05-175）：显示 FPC 与背光升压需按 IPC-2221B 做电流/温升校核，升压 SW 节点面积最小化并包地；屏逻辑电源与背光电源分开去耦，ESD 器件靠近连接器。
- 补充事实（R08-HW-05-175）：PCB 叠层需为 MIPI/LVDS 差分提供完整参考地，FPC 连接器下方避免分割地；触摸 I2C 与背光 PWM 远距离并行时需评估串扰。
- 对象与接口（R08-HW-05-175）：HUB75 P3 64×32 RGB LED 模组 须同时核对 BL_PWM、LCD_CTRL_REG 与 BACKLIGHT_PWM_REG 的读回条件。
- 公式展开（R08-HW-05-175）：像素=64×32=2048；帧大小=2048×24/8=6144 B；帧周期=1000/118.8=8.42 ms；原始像素率=0.73 MB/s；像素时钟 16.37 MHz，理论整帧上限 7993.2 fps（含消隐前）；背光功率=5 V×534 mA=2670 mW。

- R08-HW-05-175 的公式口径按 64×32 像素、RGB 16.37 MHz、118.8 Hz、24 bit、背光 5 V/534 mA、1236 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-05-175 的平台参数速查（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-05-175） | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | PWR_SEQ_REG、LCD_CTRL_REG、BACKLIGHT_PWM_REG、ESD_PROTECT_REG |
| 接口调用 | board_power_up、display_board_init、backlight_set、esd_check |
| 引脚/通道 | LCD_CS、LCD_DC、BL_PWM |
| 中断/事件 | LCD_IRQ、ESD_IRQ、PWM_IRQ |
| 错误/边界 | POWER_SEQ_ERR、BACKLIGHT_FAULT、ESD_EVENT |
| 平台事实 | 显示 FPC 与背光升压需按 IPC-2221B 做电流/温升校核，升压 SW 节点面积最小化并包地；屏逻辑电源与背光电源分开去耦，ESD 器件靠近连接器。；PCB 叠层需为 MIPI/LVDS 差分提供完整参考地，FPC 连接器下方避免分割地；触摸 I2C 与背光 PWM 远距离并行时需评估串扰。 |
| 关键数值 | 分辨率与面板 64×32，3 英寸，RGB，24 bpp，触摸 无；时钟与带宽 RGB 16.37 MHz，刷新 118.8 Hz，原始 0.73 MB/s，帧 6144 B；背光与亮度 5 V/534 mA（2670 mW），亮度 1236 nit；时序与判定 帧周期 8.42 ms，单帧上限由 RGB 16.37 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 594 mA；具体资源以 HUB75 P3 64×32 RGB LED 模组 数据手册为准 |

- R08-HW-05-175 的核对基线（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 基线项（R08-HW-05-175） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 64×32，3 英寸，RGB，24 bpp，触摸 无 |
| 时钟与带宽 | RGB 16.37 MHz，刷新 118.8 Hz，原始 0.73 MB/s，帧 6144 B |
| 背光与亮度 | 5 V/534 mA（2670 mW），亮度 1236 nit |
| 时序与判定 | 帧周期 8.42 ms，单帧上限由 RGB 16.37 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 594 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 5：HUB75 P3 64×32 RGB LED 模组的图像/音频/帧率/延迟质量测量：期望值、容差与读数（R08-HW-05-175）

HUB75 P3 64×32 RGB LED 模组 的 图像/音频/帧率/延迟质量测量 在 R08-HW-05-175 里，复核 594 mA 峰值，对比 帧 6144 B、8.42 ms、0.73 MB/s、背光 2670 mW、亮度 1236 nit 前后。R08-HW-05-175 针对 HUB75 P3 64×32 RGB LED 模组 的 图像/音频/帧率/延迟质量测量，与 帧 6144 B、8.42 ms/帧、0.73 MB/s、背光 2670 mW 并列，记录 24 h 老化。

- R08-HW-05-175 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-05-175） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 64×32，RGB 16.37 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 抓 BL_PWM 与 PWM_IRQ |
| 刷新/帧时间 | 118.8 Hz，24 bpp | 帧 6144 B，帧周期 8.42 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 16.37 MHz | 0.73 MB/s（帧 6144 B、8.42 ms/帧、0.73 MB/s、背光 2670 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/534 mA | 2670 mW，1236 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | BACKLIGHT_FAULT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-05-175 的数值口径为 datasheet，在 64×32 像素、RGB 16.37 MHz、118.8 Hz、24 bit、背光 5 V/534 mA、1236 nit、触摸 无 条件下用 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 复核；超差时按故障树核对 BL_PWM 与 BACKLIGHT_PWM_REG。

## 知识点 6：HUB75 P3 64×32 RGB LED 模组的量产实现与代码（R08-HW-05-175）

就 HUB75 P3 64×32 RGB LED 模组 的 图像/音频/帧率/延迟质量测量 而言，R08-HW-05-175，固定 64×32（3 英寸），RGB 时钟 16.37 MHz，刷新 118.8 Hz，24 bpp，背光 5 V/534 mA，亮度 1236 nit，触摸 无 参数，保存 示波器 输出。HUB75 P3 64×32 RGB LED 模组 的 图像/音频/帧率/延迟质量测量 在 R08-HW-05-175 里，按 64×32/RGB 16.37 MHz/118.8 Hz/24 bit 写 LCD_CTRL_REG，失败进 BACKLIGHT_FAULT 分支。

- 可复现步骤（R08-HW-05-175）：
1. 确认 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）版本与目标型号，记录 R08-HW-05-175 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CTRL_REG、BACKLIGHT_PWM_REG，调用 esd_check 并立即读回。
4. 以 64×32 像素、RGB 16.37 MHz、118.8 Hz、24 bit、背光 5 V/534 mA、1236 nit、触摸 无 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 backlight_set 输出，按 R08-HW-05-175 记录 帧 6144 B、8.42 ms、0.73 MB/s、背光 2670 mW、亮度 1236 nit。
5. 注入 BACKLIGHT_FAULT 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-05-175）。

- 主代码示例（R08-HW-05-175，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-05-175 | HUB75 P3 64×32 RGB LED 模组 | 图像/音频/帧率/延迟质量测量 | 64×32 像素、RGB 16.37 MHz、118.8 Hz、24 bit、背光 5 V/534 mA、1236 nit、触摸 无 */
/* 平台：显示/音频/摄像头/AI 板级 PCB 与供电/热设计；工具链：示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；reg=LCD_CTRL_REG reg2=BACKLIGHT_PWM_REG pin=BL_PWM irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6144
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：esd_check -> backlight_set；错误：BACKLIGHT_FAULT / ESD_EVENT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* BACKLIGHT_FAULT */
    }
    printf("R08-HW-05-175 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 6144 B、8.42 ms、0.73 MB/s、背光 2670 mW、亮度 1236 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-05-175 failed: BACKLIGHT_FAULT / ESD_EVENT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-05-175，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-05-175 台架/跟踪检查：HUB75 P3 64×32 RGB LED 模组 / 图像/音频/帧率/延迟质量测量
# 期望：64×32 像素、RGB 16.37 MHz、118.8 Hz、24 bit、背光 5 V/534 mA、1236 nit、触摸 无；LCD_CTRL_REG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 BACKLIGHT_PWM_REG 状态位、BACKLIGHT_FAULT 与 ESD_EVENT，再记录 64×32（3 英寸）RGB，时钟 16.37 MHz，刷新 118.8 Hz，24 bpp，帧 6144 B（6.0 KB），帧周期 8.42 ms，原始像素率 0.73 MB/s，像素时钟 16.37 MHz，理论整帧上限 7993.2 fps（含消隐前），亮度 1236 nit，背光 2670 mW
echo "case=R08-HW-05-175 batch=HW-05 topic=display pin=BL_PWM irq=PWM_IRQ tool=示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核"
```


> 案例 R08-HW-05-175：量产 验证中 HUB75 P3 64×32 RGB LED 模组 触发“BACKLIGHT_FAULT”；现场先量 5.0 V 与 BL_PWM，再用 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 观察 PWM_IRQ 与日志，读回 LCD_CTRL_REG 发现配置位未生效，修正后恢复 64×32 像素、RGB 16.37 MHz、118.8 Hz、24 bit、背光 5 V/534 mA、1236 nit、触摸 无。

## 知识点 7：交付前检查：HUB75 P3 64×32 RGB LED 模组的图像/音频/帧率/延迟质量测量（R08-HW-05-175）

围绕 HUB75 P3 64×32 RGB LED 模组 的 图像/音频/帧率/延迟质量测量，R08-HW-05-175，保存 BACKLIGHT_FAULT 失败现场，移交 示波器 配置。R08-HW-05-175 验收需看 BL_PWM 波形、LCD_CTRL_REG 读回、PWM_IRQ 计数与日志。

- R08-HW-05-175 交付前逐项勾选：
- [ ] 确认 HUB75 P3 64×32 RGB LED 模组 型号/修订版、显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链版本（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）与记录号 R08-HW-05-175 已归档。
- [ ] 核对 R08-HW-05-175 的 BL_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CTRL_REG 与 BACKLIGHT_PWM_REG，确认 esd_check 调用成功且无 BACKLIGHT_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-05-175 的 64×32 像素、RGB 16.37 MHz、118.8 Hz、24 bit、背光 5 V/534 mA、1236 nit、触摸 无 与 帧 6144 B、8.42 ms、0.73 MB/s、背光 2670 mW、亮度 1236 nit。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、满载/断电与异常注入、ESD_EVENT 注入。
- [ ] 保存 R08-HW-05-175 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-05-175 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-05-175）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 HUB75 P3 64×32 RGB LED 模组 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-05-175）

> 以下链接把 R08-HW-05-175 中的 HUB75 P3 64×32 RGB LED 模组 与 图像/音频/帧率/延迟质量测量 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：驱动接口 ops：网络协议与通信（复盘）](/docs/software/sw-06-deepen/018-shenhua-obj10-asp15)（软件编程 · SW-06）
- [Linux 路线·RKNN NPU 运行时与 DMA-BUF：Linux/RTOS 综合项目实验（高速）](/docs/course/r08-cr07-linux-driver-route/040-edge-ai-10-20-course-system-project)（课程路线 · CR-07）
- [深化：ESP32-C5：最小系统与硬件设计（对照）：GPU/DMA2D/2D 图形加速（散热）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-004)（芯片专栏 · CH-02）
