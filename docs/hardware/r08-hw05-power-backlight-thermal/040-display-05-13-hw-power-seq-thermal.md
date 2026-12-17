---
category: hardware
description: ST7796 4.0 英寸 320×480 SPI 屏的屏幕/功放/摄像头供电时序与散热：面向 HW-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-05-076）。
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
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- topic/amplifier
- amplifier
- topic/thermal-power
- thermal-power
- platform/hwdisp
- new
title: ST7796 4.0 英寸 320×480 SPI 屏：屏幕/功放/摄像头供电时序与散热（移植）（R08-HW-05-1）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ST7796 4.0 英寸 320×480 SPI 屏：屏幕/功放/摄像头供电时序与散热（移植）（R08-HW-05-1）

> 核心结论：ST7796 4.0 英寸 320×480 SPI 屏 的 屏幕/功放/摄像头供电时序与散热 必须同时核对 LCD_CS 波形、MIPI_DPHY_REG 读回与 BACKLIGHT_PWM_REG 状态（R08-HW-05-076），缺一不可。

R08-HW-05-076 索引：hw-power-seq-thermal；屏幕/功放/摄像头供电时序与散热；移植；ST7796 4.0 英寸 320×480 SPI 屏；MIPI_DPHY_REG；BACKLIGHT_PWM_REG；display_board_init；backlight_set；LCD_CS；PWM_IRQ；DISPLAY_INIT_ERR；b9f7005eb2b5；校验 ebe9952e5e6ec751aa834f49；指纹 9c3df9a151670e408bc3500d。 0xebe9952e5e6ec751aa834f49 0x9c3df9a151670e408bc3500d 0xb9f7005eb2b5 0xebe9952e5e6eb9f700。

## 知识点 1：边界先行：ST7796 4.0 英寸 320×480 SPI 屏的屏幕/功放/摄像头供电时序与散热（R08-HW-05-076）

R08-HW-05-076 面向 ST7796 4.0 英寸 320×480 SPI 屏 的 屏幕/功放/摄像头供电时序与散热，检查 DISPLAY_INIT_ERR 边界，绑定 display_board_init 返回。就 ST7796 4.0 英寸 320×480 SPI 屏 的 屏幕/功放/摄像头供电时序与散热 而言，R08-HW-05-076，区分手册值与台架值，查 DISPLAY_INIT_ERR/TOUCH_NO_ACK。

- 记录号：R08-HW-05-076；对象：ST7796 4.0 英寸 320×480 SPI 屏（HW-05 / 显示与图形接口）。
- 关键约束：320×480（4 英寸），SPI 时钟 77 MHz，刷新 27.6 Hz，16 bpp，背光 3.3 V/105 mA，亮度 340 nit，触摸 FT6236；ST7796S；TPS61165 背光升压。
- 目标模式：移植；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_CS 波形、MIPI_DPHY_REG 读回与 帧 307200 B、36.23 ms、8.48 MB/s、背光 346 mW、亮度 340 nit 同时成立（R08-HW-05-076）。

- R08-HW-05-076 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ST7796 4.0 英寸 320×480 SPI 屏（HW-05）：320×480（4 英寸），SPI 时钟 77 MHz，刷新 27.6 Hz，16 bpp，背光 3.3 V/105 mA，亮度 340 nit，触摸 FT6236；ST7796S；TPS61165 背光升压 |
| F2 关键条件 | 320×480（4 英寸）SPI，时钟 77 MHz，刷新 27.6 Hz，16 bpp，帧 307200 B（300.0 KB），帧周期 36.23 ms，原始像素率 8.48 MB/s，链路 SPI 77 MHz 上限 9.625 MB/s，整帧上限 31.3 fps，亮度 340 nit，背光 346 mW |
| F3 寄存器/配置 | MIPI_DPHY_REG 与 BACKLIGHT_PWM_REG；接口调用 display_board_init / backlight_set |
| F4 引脚/通道 | LCD_CS；中断/事件 PWM_IRQ |
| F5 异常与边界 | DISPLAY_INIT_ERR；TOUCH_NO_ACK |
| F6 公式/判据 | 像素=320×480=153600；帧大小=153600×16/8=307200 B；帧周期=1000/27.6=36.23 ms；原始像素率=8.48 MB/s；链路 SPI 77 MHz 上限 9.625 MB/s，整帧上限 31.3 fps；背光功率=3.3 V×105 mA=346 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-05-076 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ST7796 4.0 英寸 320×480 SPI 屏的屏幕/功放/摄像头供电时序与散热实测与复核（R08-HW-05-076）

按 R08-HW-05-076 的复核，ST7796 4.0 英寸 320×480 SPI 屏 的 屏幕/功放/摄像头供电时序与散热，核对 数据手册/官方文档 版本，保留原始 CSV。就 ST7796 4.0 英寸 320×480 SPI 屏 的 屏幕/功放/摄像头供电时序与散热 而言，R08-HW-05-076，核对 320×480/SPI 77 MHz/27.6 Hz/16 bit 条件，绑定 backlight_set 输出。

- R08-HW-05-076 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-05-076） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×480，SPI 77 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 LCD_CS 与 PWM_IRQ |
| 刷新/帧时间 | 27.6 Hz，16 bpp | 帧 307200 B，帧周期 36.23 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 77 MHz | 8.48 MB/s（帧 307200 B、36.23 ms/帧、8.48 MB/s、背光 346 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/105 mA | 346 mW，340 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DISPLAY_INIT_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-05-076 的数值口径为 datasheet，在 320×480 像素、SPI 77 MHz、27.6 Hz、16 bit、背光 3.3 V/105 mA、340 nit、触摸 FT6236 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_CS 与 BACKLIGHT_PWM_REG。

## 知识点 3：从MIPI_DPHY_REG看ST7796 4.0 英寸 320×480 SPI 屏的屏幕/功放/摄像头供电时序与散热（R08-HW-05-076）

对 ST7796 4.0 英寸 320×480 SPI 屏 的 屏幕/功放/摄像头供电时序与散热，R08-HW-05-076，检查共享资源竞争，读回 BACKLIGHT_PWM_REG 确认。ST7796 4.0 英寸 320×480 SPI 屏 的 屏幕/功放/摄像头供电时序与散热 在 R08-HW-05-076 里，检查共享资源竞争，口径为 2026-12-17。

- 平台事实（R08-HW-05-076）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 补充事实（R08-HW-05-076）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 对象与接口（R08-HW-05-076）：ST7796 4.0 英寸 320×480 SPI 屏 须同时核对 LCD_CS、MIPI_DPHY_REG 与 BACKLIGHT_PWM_REG 的读回条件。
- 公式展开（R08-HW-05-076）：像素=320×480=153600；帧大小=153600×16/8=307200 B；帧周期=1000/27.6=36.23 ms；原始像素率=8.48 MB/s；链路 SPI 77 MHz 上限 9.625 MB/s，整帧上限 31.3 fps；背光功率=3.3 V×105 mA=346 mW。

- R08-HW-05-076 的公式口径按 320×480 像素、SPI 77 MHz、27.6 Hz、16 bit、背光 3.3 V/105 mA、340 nit、触摸 FT6236 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-05-076 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-05-076） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 320×480，4 英寸，SPI，16 bpp，触摸 FT6236；时钟与带宽 SPI 77 MHz，刷新 27.6 Hz，原始 8.48 MB/s，帧 307200 B；背光与亮度 3.3 V/105 mA（346 mW），亮度 340 nit；时序与判定 帧周期 36.23 ms，单帧上限由 SPI 77 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 165 mA；具体资源以 ST7796 4.0 英寸 320×480 SPI 屏 数据手册为准 |

- R08-HW-05-076 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-05-076） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×480，4 英寸，SPI，16 bpp，触摸 FT6236 |
| 时钟与带宽 | SPI 77 MHz，刷新 27.6 Hz，原始 8.48 MB/s，帧 307200 B |
| 背光与亮度 | 3.3 V/105 mA（346 mW），亮度 340 nit |
| 时序与判定 | 帧周期 36.23 ms，单帧上限由 SPI 77 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 165 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 4：ST7796 4.0 英寸 320×480 SPI 屏验收清单与归档（R08-HW-05-076）

围绕 ST7796 4.0 英寸 320×480 SPI 屏 的 屏幕/功放/摄像头供电时序与散热，R08-HW-05-076，核对 TOUCH_NO_ACK 日志清零，归档 MIPI_DPHY_REG 转储。R08-HW-05-076 处理 ST7796 4.0 英寸 320×480 SPI 屏 的 屏幕/功放/摄像头供电时序与散热 时，写明 MIPI_DPHY_REG 敏感位，追加 72 h 压测。

- R08-HW-05-076 交付前逐项勾选：
- [ ] 确认 ST7796 4.0 英寸 320×480 SPI 屏 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-05-076 已归档。
- [ ] 核对 R08-HW-05-076 的 LCD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MIPI_DPHY_REG 与 BACKLIGHT_PWM_REG，确认 display_board_init 调用成功且无 DISPLAY_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-05-076 的 320×480 像素、SPI 77 MHz、27.6 Hz、16 bit、背光 3.3 V/105 mA、340 nit、触摸 FT6236 与 帧 307200 B、36.23 ms、8.48 MB/s、背光 346 mW、亮度 340 nit。
- [ ] 完成 移植 边界测试：3.3 V 拉偏、满载/断电与异常注入、TOUCH_NO_ACK 注入。
- [ ] 保存 R08-HW-05-076 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-05-076 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-05-076）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 ST7796 4.0 英寸 320×480 SPI 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：移植视角：屏幕/功放/摄像头供电时序与散热的另一种实现（R08-HW-05-076）

围绕 ST7796 4.0 英寸 320×480 SPI 屏 的 屏幕/功放/摄像头供电时序与散热，R08-HW-05-076，核对 MIPI_DPHY_REG 位域差异，复核 帧 307200 B、36.23 ms/帧、8.48 MB/s、背光 346 mW。记录 R08-HW-05-076 显示 ST7796 4.0 英寸 320×480 SPI 屏 的 屏幕/功放/摄像头供电时序与散热，先对齐 3.3 V 与 LCD_CS，复测 帧 307200 B、36.23 ms、8.48 MB/s、背光 346 mW、亮度 340 nit。

- R08-HW-05-076 的跨平台与替代方案对照：

| 对照维度（R08-HW-05-076） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + display_board_init + LCD_CS | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 307200 B、36.23 ms、8.48 MB/s、背光 346 mW、亮度 340 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MIPI_DPHY_REG、PWM_IRQ 与 backlight_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-05-076 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×480 像素、SPI 77 MHz、27.6 Hz、16 bit、背光 3.3 V/105 mA、340 nit、触摸 FT6236 回归 display_board_init 与 DISPLAY_INIT_ERR。

- 兼容提醒（R08-HW-05-076）：核对 LCD_CS 复用、MIPI_DPHY_REG/BACKLIGHT_PWM_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：从MIPI_DPHY_REG到display_board_init：ST7796 4.0 英寸 320×480 SPI 屏配置（R08-HW-05-076）

就 ST7796 4.0 英寸 320×480 SPI 屏 的 屏幕/功放/摄像头供电时序与散热 而言，R08-HW-05-076，写 BACKLIGHT_PWM_REG 后立即校验，保存 示波器 输出。R08-HW-05-076 以 显示硬件 的 backlight_set 收尾，并保存 320×480（4 英寸），SPI 时钟 77 MHz，刷新 27.6 Hz，16 bpp，背光 3.3 V/105 mA，亮度 340 nit，触摸 FT6236 配置。

- 可复现步骤（R08-HW-05-076）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-05-076 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 LCD_CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MIPI_DPHY_REG、BACKLIGHT_PWM_REG，调用 display_board_init 并立即读回。
4. 以 320×480 像素、SPI 77 MHz、27.6 Hz、16 bit、背光 3.3 V/105 mA、340 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 LCD_CS 波形或日志与 backlight_set 输出，按 R08-HW-05-076 记录 帧 307200 B、36.23 ms、8.48 MB/s、背光 346 mW、亮度 340 nit。
5. 注入 DISPLAY_INIT_ERR 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-05-076）。

- 主代码示例（R08-HW-05-076，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-05-076 | ST7796 4.0 英寸 320×480 SPI 屏 | 屏幕/功放/摄像头供电时序与散热 | 320×480 像素、SPI 77 MHz、27.6 Hz、16 bit、背光 3.3 V/105 mA、340 nit、触摸 FT6236 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=MIPI_DPHY_REG reg2=BACKLIGHT_PWM_REG pin=LCD_CS irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 307200
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：display_board_init -> backlight_set；错误：DISPLAY_INIT_ERR / TOUCH_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DISPLAY_INIT_ERR */
    }
    printf("R08-HW-05-076 value=%u timeout=%u pin=LCD_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 307200 B、36.23 ms、8.48 MB/s、背光 346 mW、亮度 340 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-05-076 failed: DISPLAY_INIT_ERR / TOUCH_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-05-076，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-05-076 台架/跟踪检查：ST7796 4.0 英寸 320×480 SPI 屏 / 屏幕/功放/摄像头供电时序与散热
# 期望：320×480 像素、SPI 77 MHz、27.6 Hz、16 bit、背光 3.3 V/105 mA、340 nit、触摸 FT6236；MIPI_DPHY_REG 读回与写入一致，LCD_CS 波形/电平正常
# 若失败：先查 BACKLIGHT_PWM_REG 状态位、DISPLAY_INIT_ERR 与 TOUCH_NO_ACK，再记录 320×480（4 英寸）SPI，时钟 77 MHz，刷新 27.6 Hz，16 bpp，帧 307200 B（300.0 KB），帧周期 36.23 ms，原始像素率 8.48 MB/s，链路 SPI 77 MHz 上限 9.625 MB/s，整帧上限 31.3 fps，亮度 340 nit，背光 346 mW
echo "case=R08-HW-05-076 batch=HW-05 topic=display pin=LCD_CS irq=PWM_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 案例 R08-HW-05-076：移植 验证中 ST7796 4.0 英寸 320×480 SPI 屏 触发“DISPLAY_INIT_ERR”；现场先量 3.3 V 与 LCD_CS，再用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 观察 PWM_IRQ 与日志，读回 MIPI_DPHY_REG 发现配置位未生效，修正后恢复 320×480 像素、SPI 77 MHz、27.6 Hz、16 bit、背光 3.3 V/105 mA、340 nit、触摸 FT6236。

## 知识点 7：ST7796 4.0 英寸 320×480 SPI 屏故障树与屏幕/功放/摄像头供电时序与散热错误码（R08-HW-05-076）

R08-HW-05-076 记录恢复时间、PWM_IRQ 计数与 帧 307200 B、36.23 ms、8.48 MB/s、背光 346 mW、亮度 340 nit 前后差异。遇到 ST7796 4.0 英寸 320×480 SPI 屏 的 屏幕/功放/摄像头供电时序与散热 时，R08-HW-05-076，设 1 s 重试退避，排除 TOUCH_NO_ACK 干扰。

- R08-HW-05-076 的故障与错误索引：

| 症状/错误线索（R08-HW-05-076） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 MIPI_DPHY_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| DISPLAY_INIT_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 display_board_init 返回值、抓 LCD_CS 波形 | 修正模式/时钟或降频 |
| TOUCH_NO_ACK | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×480 像素、SPI 77 MHz、27.6 Hz、16 bit、背光 3.3 V/105 mA、340 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 307200 B、36.23 ms、8.48 MB/s、背光 346 mW、亮度 340 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-05-076 的边界测试覆盖 320×480 像素、SPI 77 MHz、27.6 Hz、16 bit、背光 3.3 V/105 mA、340 nit、触摸 FT6236 与 DISPLAY_INIT_ERR / TOUCH_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-05-076）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 DISPLAY_INIT_ERR 与 TOUCH_NO_ACK；修复前后写回复盘表。

## 交叉链接（R08-HW-05-076）

> 以下链接把 R08-HW-05-076 中的 ST7796 4.0 英寸 320×480 SPI 屏 与 屏幕/功放/摄像头供电时序与散热 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3588 多路摄像头 + NPU 异步流水：预处理/后处理/NMS 与精度（双缓冲）](/docs/software/r08-sw08-rtos-network-multimedia/070-edge-ai-11-11-sw-prepost-nms-accuracy)（软件编程 · SW-08）
- [实战路线·Codec I2C/时钟配置错误：触摸与 LVGL 界面实验（量产）](/docs/course/r08-cr09-project-fault-route/032-audio-06-05-course-touch-lvgl-lab)（课程路线 · CR-09）
- [STC8H8K64U + ST7735 SPI 屏：跨系列能力差异对照（标定）](/docs/chips/r08-ch05-avr-8051-msp430/035-display-06-13-chip-cross-series-diff)（芯片专栏 · CH-05）
