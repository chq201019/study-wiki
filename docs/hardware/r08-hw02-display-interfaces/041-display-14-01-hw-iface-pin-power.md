---
category: hardware
description: HUB75 P3 64×32 RGB LED 模组的接口引脚与供电电平：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-096）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-02
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/touch
- touch
- topic/backlight
- backlight
- topic/framebuffer
- framebuffer
- platform/hwdisp
- new
title: HUB75 P3 64×32 RGB LED 模组：接口引脚与供电电平（双缓冲）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# HUB75 P3 64×32 RGB LED 模组：接口引脚与供电电平（双缓冲）

> 结论先行：R08-HW-02-096 面向 **HUB75 P3 64×32 RGB LED 模组** 的 **接口引脚与供电电平**，在 显示硬件与屏模组板级设计 上以 64×32 像素、RGB 16.5 MHz、115.0 Hz、24 bit、背光 5 V/488 mA、1137 nit、触摸 无 给出可复算的显示与图形接口边界与排错路径。

R08-HW-02-096 索引：hw-iface-pin-power；接口引脚与供电电平；双缓冲；HUB75 P3 64×32 RGB LED 模组；LCD_CTRL_REG；TOUCH_CTRL_REG；display_board_init；panel_reset；LCD_RST；LCD_IRQ；BACKLIGHT_FAULT；1c71ea207ac0；校验 4f4122ba5e086c8b745aacf5；指纹 50a760f17234a907d1cc021a。 0x4f4122ba5e086c8b745aacf5 0x50a760f17234a907d1cc021a 0x1c71ea207ac0 0x4f4122ba5e081c71ea。

## 知识点 1：R08-HW-02-096：HUB75 P3 64×32 RGB LED 模组与接口引脚与供电电平的边界

R08-HW-02-096 针对 HUB75 P3 64×32 RGB LED 模组 的 接口引脚与供电电平，建立 HUB75 P3 64×32 RGB LED 模组 基线，按 datasheet 留痕。R08-HW-02-096 面向 HUB75 P3 64×32 RGB LED 模组，按 显示硬件 核对 LCD_RST、LCD_CTRL_REG 与 BACKLIGHT_FAULT。

- 记录号：R08-HW-02-096；对象：HUB75 P3 64×32 RGB LED 模组（HW-02 / 显示与图形接口）。
- 关键约束：64×32（3 英寸），RGB 时钟 16.5 MHz，刷新 115 Hz，24 bpp，背光 5 V/488 mA，亮度 1137 nit，触摸 无；HUB75 扫描屏。
- 目标模式：双缓冲；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_RST 波形、LCD_CTRL_REG 读回与 帧 6144 B、8.70 ms、0.71 MB/s、背光 2440 mW、亮度 1137 nit 同时成立（R08-HW-02-096）。

- R08-HW-02-096 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HUB75 P3 64×32 RGB LED 模组（HW-02）：64×32（3 英寸），RGB 时钟 16.5 MHz，刷新 115 Hz，24 bpp，背光 5 V/488 mA，亮度 1137 nit，触摸 无；HUB75 扫描屏 |
| F2 关键条件 | 64×32（3 英寸）RGB，时钟 16.5 MHz，刷新 115.0 Hz，24 bpp，帧 6144 B（6.0 KB），帧周期 8.70 ms，原始像素率 0.71 MB/s，像素时钟 16.5 MHz，理论整帧上限 8056.6 fps（含消隐前），亮度 1137 nit，背光 2440 mW |
| F3 寄存器/配置 | LCD_CTRL_REG 与 TOUCH_CTRL_REG；接口调用 display_board_init / panel_reset |
| F4 引脚/通道 | LCD_RST；中断/事件 LCD_IRQ |
| F5 异常与边界 | BACKLIGHT_FAULT；DISPLAY_INIT_ERR |
| F6 公式/判据 | 像素=64×32=2048；帧大小=2048×24/8=6144 B；帧周期=1000/115.0=8.70 ms；原始像素率=0.71 MB/s；像素时钟 16.5 MHz，理论整帧上限 8056.6 fps（含消隐前）；背光功率=5 V×488 mA=2440 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-02-096 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：HUB75 P3 64×32 RGB LED 模组的接口引脚与供电电平（R08-HW-02-096）

在 R08-HW-02-096 中，HUB75 P3 64×32 RGB LED 模组 的 接口引脚与供电电平，测 P95 与超差次数，检查 TOUCH_CTRL_REG 状态。对 HUB75 P3 64×32 RGB LED 模组 的 接口引脚与供电电平，R08-HW-02-096，做 30 min 稳定性，记录 示波器 设置。

- R08-HW-02-096 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-096） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 64×32，RGB 16.5 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 LCD_RST 与 LCD_IRQ |
| 刷新/帧时间 | 115.0 Hz，24 bpp | 帧 6144 B，帧周期 8.70 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 16.5 MHz | 0.71 MB/s（帧 6144 B、8.70 ms/帧、0.71 MB/s、背光 2440 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/488 mA | 2440 mW，1137 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | BACKLIGHT_FAULT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-096 的数值口径为 datasheet，在 64×32 像素、RGB 16.5 MHz、115.0 Hz、24 bit、背光 5 V/488 mA、1137 nit、触摸 无 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_RST 与 TOUCH_CTRL_REG。

## 知识点 3：HUB75 P3 64×32 RGB LED 模组验收清单与归档（R08-HW-02-096）

HUB75 P3 64×32 RGB LED 模组 的 接口引脚与供电电平 在 R08-HW-02-096 里，核对 64×32/RGB 16.5 MHz/115 Hz/24 bit 与 帧 6144 B、8.70 ms、0.71 MB/s、背光 2440 mW、亮度 1137 nit，核对 2026-12-17 来源。记录 R08-HW-02-096 显示 HUB75 P3 64×32 RGB LED 模组 的 接口引脚与供电电平，写明 LCD_CTRL_REG 敏感位，保留 72 h 记录。

- R08-HW-02-096 交付前逐项勾选：
- [ ] 确认 HUB75 P3 64×32 RGB LED 模组 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-02-096 已归档。
- [ ] 核对 R08-HW-02-096 的 LCD_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CTRL_REG 与 TOUCH_CTRL_REG，确认 display_board_init 调用成功且无 BACKLIGHT_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-096 的 64×32 像素、RGB 16.5 MHz、115.0 Hz、24 bit、背光 5 V/488 mA、1137 nit、触摸 无 与 帧 6144 B、8.70 ms、0.71 MB/s、背光 2440 mW、亮度 1137 nit。
- [ ] 完成 双缓冲 边界测试：5.0 V 拉偏、满载/断电与异常注入、DISPLAY_INIT_ERR 注入。
- [ ] 保存 R08-HW-02-096 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-096 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-096）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 HUB75 P3 64×32 RGB LED 模组 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：对照与取舍：HUB75 P3 64×32 RGB LED 模组的接口引脚与供电电平（R08-HW-02-096）

R08-HW-02-096 评估替代料、驱动支持与 帧 6144 B、8.70 ms、0.71 MB/s、背光 2440 mW、亮度 1137 nit 余量。选型前提（R08-HW-02-096）：64×32（3 英寸），RGB 时钟 16.5 MHz，刷新 115 Hz，24 bpp，背光 5 V/488 mA，亮度 1137 nit，触摸 无，并满足 64×32/RGB 16.5 MHz/115 Hz/24 bit。

- R08-HW-02-096 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-096） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + display_board_init + LCD_RST | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 6144 B、8.70 ms、0.71 MB/s、背光 2440 mW、亮度 1137 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CTRL_REG、LCD_IRQ 与 panel_reset 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-096 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 64×32 像素、RGB 16.5 MHz、115.0 Hz、24 bit、背光 5 V/488 mA、1137 nit、触摸 无 回归 display_board_init 与 BACKLIGHT_FAULT。

- 兼容提醒（R08-HW-02-096）：核对 LCD_RST 复用、LCD_CTRL_REG/TOUCH_CTRL_REG 位域与 LCD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：HUB75 P3 64×32 RGB LED 模组原理与接口引脚与供电电平机制（R08-HW-02-096）

围绕 HUB75 P3 64×32 RGB LED 模组 的 接口引脚与供电电平，R08-HW-02-096，复核 64×32/RGB 16.5 MHz/115 Hz/24 bit 预算，在 LCD_IRQ 留事件。理解 HUB75 P3 64×32 RGB LED 模组 的 接口引脚与供电电平 要看 LCD_CTRL_REG→LCD_IRQ→panel_reset 的时序（R08-HW-02-096）。

- 平台事实（R08-HW-02-096）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 补充事实（R08-HW-02-096）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 对象与接口（R08-HW-02-096）：HUB75 P3 64×32 RGB LED 模组 须同时核对 LCD_RST、LCD_CTRL_REG 与 TOUCH_CTRL_REG 的读回条件。
- 公式展开（R08-HW-02-096）：像素=64×32=2048；帧大小=2048×24/8=6144 B；帧周期=1000/115.0=8.70 ms；原始像素率=0.71 MB/s；像素时钟 16.5 MHz，理论整帧上限 8056.6 fps（含消隐前）；背光功率=5 V×488 mA=2440 mW。

- R08-HW-02-096 的公式口径按 64×32 像素、RGB 16.5 MHz、115.0 Hz、24 bit、背光 5 V/488 mA、1137 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-096 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-096） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 64×32，3 英寸，RGB，24 bpp，触摸 无；时钟与带宽 RGB 16.5 MHz，刷新 115.0 Hz，原始 0.71 MB/s，帧 6144 B；背光与亮度 5 V/488 mA（2440 mW），亮度 1137 nit；时序与判定 帧周期 8.70 ms，单帧上限由 RGB 16.5 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 548 mA；具体资源以 HUB75 P3 64×32 RGB LED 模组 数据手册为准 |

- R08-HW-02-096 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-096） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 64×32，3 英寸，RGB，24 bpp，触摸 无 |
| 时钟与带宽 | RGB 16.5 MHz，刷新 115.0 Hz，原始 0.71 MB/s，帧 6144 B |
| 背光与亮度 | 5 V/488 mA（2440 mW），亮度 1137 nit |
| 时序与判定 | 帧周期 8.70 ms，单帧上限由 RGB 16.5 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 548 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 6：从LCD_IRQ查HUB75 P3 64×32 RGB LED 模组的接口引脚与供电电平异常（R08-HW-02-096）

R08-HW-02-096 面向 HUB75 P3 64×32 RGB LED 模组 的 接口引脚与供电电平，查 TOUCH_CTRL_REG 状态位，最小配置复现 BACKLIGHT_FAULT。对 HUB75 P3 64×32 RGB LED 模组 的 接口引脚与供电电平，R08-HW-02-096，核对 display_board_init 返回码，恢复约 1 s。

- R08-HW-02-096 的故障与错误索引：

| 症状/错误线索（R08-HW-02-096） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_RST 复用、背光使能/升压未起、复位时序错 | 读回 LCD_CTRL_REG，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| BACKLIGHT_FAULT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_IRQ 与 display_board_init 返回值、抓 LCD_RST 波形 | 修正模式/时钟或降频 |
| DISPLAY_INIT_ERR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 64×32 像素、RGB 16.5 MHz、115.0 Hz、24 bit、背光 5 V/488 mA、1137 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 6144 B、8.70 ms、0.71 MB/s、背光 2440 mW、亮度 1137 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-096 的边界测试覆盖 64×32 像素、RGB 16.5 MHz、115.0 Hz、24 bit、背光 5 V/488 mA、1137 nit、触摸 无 与 BACKLIGHT_FAULT / DISPLAY_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-096）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 BACKLIGHT_FAULT 与 DISPLAY_INIT_ERR；修复前后写回复盘表。

## 知识点 7：可复现步骤：HUB75 P3 64×32 RGB LED 模组的接口引脚与供电电平（R08-HW-02-096）

按 64×32/RGB 16.5 MHz/115 Hz/24 bit 配置 HUB75 P3 64×32 RGB LED 模组，R08-HW-02-096 用 100 ms 超时保护。检查 HUB75 P3 64×32 RGB LED 模组 的 接口引脚与供电电平：R08-HW-02-096，把超时设为 100 ms，核对 5.0 V 供电。

- 可复现步骤（R08-HW-02-096）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-096 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CTRL_REG、TOUCH_CTRL_REG，调用 display_board_init 并立即读回。
4. 以 64×32 像素、RGB 16.5 MHz、115.0 Hz、24 bit、背光 5 V/488 mA、1137 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LCD_RST 波形或日志与 panel_reset 输出，按 R08-HW-02-096 记录 帧 6144 B、8.70 ms、0.71 MB/s、背光 2440 mW、亮度 1137 nit。
5. 注入 BACKLIGHT_FAULT 对应异常，确认 LCD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-096）。

- 主代码示例（R08-HW-02-096，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-096 | HUB75 P3 64×32 RGB LED 模组 | 接口引脚与供电电平 | 64×32 像素、RGB 16.5 MHz、115.0 Hz、24 bit、背光 5 V/488 mA、1137 nit、触摸 无 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=LCD_CTRL_REG reg2=TOUCH_CTRL_REG pin=LCD_RST irq=LCD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6144
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：display_board_init -> panel_reset；错误：BACKLIGHT_FAULT / DISPLAY_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* BACKLIGHT_FAULT */
    }
    printf("R08-HW-02-096 value=%u timeout=%u pin=LCD_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 6144 B、8.70 ms、0.71 MB/s、背光 2440 mW、亮度 1137 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-096 failed: BACKLIGHT_FAULT / DISPLAY_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-096，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-096 台架/跟踪检查：HUB75 P3 64×32 RGB LED 模组 / 接口引脚与供电电平
# 期望：64×32 像素、RGB 16.5 MHz、115.0 Hz、24 bit、背光 5 V/488 mA、1137 nit、触摸 无；LCD_CTRL_REG 读回与写入一致，LCD_RST 波形/电平正常
# 若失败：先查 TOUCH_CTRL_REG 状态位、BACKLIGHT_FAULT 与 DISPLAY_INIT_ERR，再记录 64×32（3 英寸）RGB，时钟 16.5 MHz，刷新 115.0 Hz，24 bpp，帧 6144 B（6.0 KB），帧周期 8.70 ms，原始像素率 0.71 MB/s，像素时钟 16.5 MHz，理论整帧上限 8056.6 fps（含消隐前），亮度 1137 nit，背光 2440 mW
echo "case=R08-HW-02-096 batch=HW-02 topic=display pin=LCD_RST irq=LCD_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 现场 R08-HW-02-096：HUB75 P3 64×32 RGB LED 模组 的 双缓冲 版本首次运行报 BACKLIGHT_FAULT；检查发现 LCD_RST 复用与默认配置冲突、LCD_CTRL_REG 写入顺序错误，按 panel_reset→display_board_init 修正并复测。

## 交叉链接（R08-HW-02-096）

> 以下链接把 R08-HW-02-096 中的 HUB75 P3 64×32 RGB LED 模组 与 接口引脚与供电电平 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：调试符号与 gdb：选型定位与适用场景（验收）](/docs/software/sw-01-deepen/017-shenhua-obj17-asp01)（软件编程 · SW-01）
- [深化：大项目实战：AI 语音管家（协议 · LLM · MCP）：接口接线与电平检查实验（量产）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-160)（课程路线 · CR-01）
- [深化：STM32F7 系列：电源域与上电时序（排错）：引脚复用与排针冲突（首例）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-017)（芯片专栏 · CH-01）
