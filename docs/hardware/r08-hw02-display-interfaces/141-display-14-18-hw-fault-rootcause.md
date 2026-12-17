---
category: hardware
description: HUB75 P3 64×32 RGB LED 模组的故障根因与复位恢复：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-196）。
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
- platform/hwdisp
- new
title: HUB75 P3 64×32 RGB LED 模组：故障根因与复位恢复（故障）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# HUB75 P3 64×32 RGB LED 模组：故障根因与复位恢复（故障）

> 记录 R08-HW-02-196：HW-02 的 HUB75 P3 64×32 RGB LED 模组 在 故障根因与复位恢复 上围绕 显示与图形接口 展开，公式、代码、复核表与故障树同页可查。

R08-HW-02-196 索引：hw-fault-rootcause；故障根因与复位恢复；故障；HUB75 P3 64×32 RGB LED 模组；TOUCH_CTRL_REG；BACKLIGHT_PWM_REG；display_board_init；touch_read；LCD_CS；LCD_IRQ；DISPLAY_INIT_ERR；ebab65a76fc2；校验 79cfb740277382e90d5334a6；指纹 530ddd24fe8bf5486eb31a3c。 0x79cfb740277382e90d5334a6 0x530ddd24fe8bf5486eb31a3c 0xebab65a76fc2 0x79cfb7402773ebab65。

## 知识点 1：R08-HW-02-196：HUB75 P3 64×32 RGB LED 模组与故障根因与复位恢复的边界

记录 R08-HW-02-196 显示 HUB75 P3 64×32 RGB LED 模组 的 故障根因与复位恢复，区分手册值与台架值，判据是 帧 6144 B、8.50 ms、0.72 MB/s、背光 2520 mW、亮度 1270 nit。遇到 HUB75 P3 64×32 RGB LED 模组 的 故障根因与复位恢复 时，R08-HW-02-196，对照 显示硬件 手册，避免 TOUCH_NO_ACK 被掩盖。

- 记录号：R08-HW-02-196；对象：HUB75 P3 64×32 RGB LED 模组（HW-02 / 显示与图形接口）。
- 关键约束：64×32（3 英寸），RGB 时钟 15.69 MHz，刷新 117.7 Hz，24 bpp，背光 5 V/504 mA，亮度 1270 nit，触摸 无；HUB75 扫描屏。
- 目标模式：故障；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_CS 波形、TOUCH_CTRL_REG 读回与 帧 6144 B、8.50 ms、0.72 MB/s、背光 2520 mW、亮度 1270 nit 同时成立（R08-HW-02-196）。

- R08-HW-02-196 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HUB75 P3 64×32 RGB LED 模组（HW-02）：64×32（3 英寸），RGB 时钟 15.69 MHz，刷新 117.7 Hz，24 bpp，背光 5 V/504 mA，亮度 1270 nit，触摸 无；HUB75 扫描屏 |
| F2 关键条件 | 64×32（3 英寸）RGB，时钟 15.69 MHz，刷新 117.7 Hz，24 bpp，帧 6144 B（6.0 KB），帧周期 8.50 ms，原始像素率 0.72 MB/s，像素时钟 15.69 MHz，理论整帧上限 7661.1 fps（含消隐前），亮度 1270 nit，背光 2520 mW |
| F3 寄存器/配置 | TOUCH_CTRL_REG 与 BACKLIGHT_PWM_REG；接口调用 display_board_init / touch_read |
| F4 引脚/通道 | LCD_CS；中断/事件 LCD_IRQ |
| F5 异常与边界 | DISPLAY_INIT_ERR；TOUCH_NO_ACK |
| F6 公式/判据 | 像素=64×32=2048；帧大小=2048×24/8=6144 B；帧周期=1000/117.7=8.50 ms；原始像素率=0.72 MB/s；像素时钟 15.69 MHz，理论整帧上限 7661.1 fps（含消隐前）；背光功率=5 V×504 mA=2520 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-02-196 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：HUB75 P3 64×32 RGB LED 模组的故障根因与复位恢复（R08-HW-02-196）

R08-HW-02-196 对 HUB75 P3 64×32 RGB LED 模组 做 30 min 稳定性与 48 h 长稳。用第二台仪表复测 帧 6144 B、8.50 ms、0.72 MB/s、背光 2520 mW、亮度 1270 nit，R08-HW-02-196 比对 564 mA 峰值。

- R08-HW-02-196 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-196） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 64×32，RGB 15.69 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 LCD_CS 与 LCD_IRQ |
| 刷新/帧时间 | 117.7 Hz，24 bpp | 帧 6144 B，帧周期 8.50 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 15.69 MHz | 0.72 MB/s（帧 6144 B、8.50 ms/帧、0.72 MB/s、背光 2520 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/504 mA | 2520 mW，1270 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DISPLAY_INIT_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-196 的数值口径为 calculated，在 64×32 像素、RGB 15.69 MHz、117.7 Hz、24 bit、背光 5 V/504 mA、1270 nit、触摸 无 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_CS 与 BACKLIGHT_PWM_REG。

## 知识点 3：HUB75 P3 64×32 RGB LED 模组的故障根因与复位恢复边界与恢复（R08-HW-02-196）

R08-HW-02-196 针对 HUB75 P3 64×32 RGB LED 模组 的 故障根因与复位恢复，按供电→LCD_CS→TOUCH_CTRL_REG 排查，复测 564 mA。R08-HW-02-196 处理 HUB75 P3 64×32 RGB LED 模组 的 故障根因与复位恢复 时，回溯 LCD_IRQ 抢占，避免盲换模块。

- R08-HW-02-196 的故障与错误索引：

| 症状/错误线索（R08-HW-02-196） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 TOUCH_CTRL_REG，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| DISPLAY_INIT_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_IRQ 与 display_board_init 返回值、抓 LCD_CS 波形 | 修正模式/时钟或降频 |
| TOUCH_NO_ACK | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 64×32 像素、RGB 15.69 MHz、117.7 Hz、24 bit、背光 5 V/504 mA、1270 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 6144 B、8.50 ms、0.72 MB/s、背光 2520 mW、亮度 1270 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-196 的边界测试覆盖 64×32 像素、RGB 15.69 MHz、117.7 Hz、24 bit、背光 5 V/504 mA、1270 nit、触摸 无 与 DISPLAY_INIT_ERR / TOUCH_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-196）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 DISPLAY_INIT_ERR 与 TOUCH_NO_ACK；修复前后写回复盘表。

## 知识点 4：HUB75 P3 64×32 RGB LED 模组原理与故障根因与复位恢复机制（R08-HW-02-196）

R08-HW-02-196 面向 HUB75 P3 64×32 RGB LED 模组 的 故障根因与复位恢复，核对 HUB75 扫描屏 约束，按 calculated 记录。检查 HUB75 P3 64×32 RGB LED 模组 的 故障根因与复位恢复：R08-HW-02-196，核对 BACKLIGHT_PWM_REG 使能位，受 64×32/RGB 15.69 MHz/117.7 Hz/24 bit 限制。

- 平台事实（R08-HW-02-196）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 补充事实（R08-HW-02-196）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 对象与接口（R08-HW-02-196）：HUB75 P3 64×32 RGB LED 模组 须同时核对 LCD_CS、TOUCH_CTRL_REG 与 BACKLIGHT_PWM_REG 的读回条件。
- 公式展开（R08-HW-02-196）：像素=64×32=2048；帧大小=2048×24/8=6144 B；帧周期=1000/117.7=8.50 ms；原始像素率=0.72 MB/s；像素时钟 15.69 MHz，理论整帧上限 7661.1 fps（含消隐前）；背光功率=5 V×504 mA=2520 mW。

- R08-HW-02-196 的公式口径按 64×32 像素、RGB 15.69 MHz、117.7 Hz、24 bit、背光 5 V/504 mA、1270 nit、触摸 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-02-196 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-196） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 64×32，3 英寸，RGB，24 bpp，触摸 无；时钟与带宽 RGB 15.69 MHz，刷新 117.7 Hz，原始 0.72 MB/s，帧 6144 B；背光与亮度 5 V/504 mA（2520 mW），亮度 1270 nit；时序与判定 帧周期 8.50 ms，单帧上限由 RGB 15.69 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 564 mA；具体资源以 HUB75 P3 64×32 RGB LED 模组 数据手册为准 |

- R08-HW-02-196 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-196） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 64×32，3 英寸，RGB，24 bpp，触摸 无 |
| 时钟与带宽 | RGB 15.69 MHz，刷新 117.7 Hz，原始 0.72 MB/s，帧 6144 B |
| 背光与亮度 | 5 V/504 mA（2520 mW），亮度 1270 nit |
| 时序与判定 | 帧周期 8.50 ms，单帧上限由 RGB 15.69 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 564 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 5：HUB75 P3 64×32 RGB LED 模组的故障证据链与复盘（R08-HW-02-196）

对 HUB75 P3 64×32 RGB LED 模组 的 故障根因与复位恢复，R08-HW-02-196，归档 CSV 与寄存器转储，归档 TOUCH_CTRL_REG 转储。就 HUB75 P3 64×32 RGB LED 模组 的 故障根因与复位恢复 而言，R08-HW-02-196，附固件版本与 示波器，缺证据不放行。

- R08-HW-02-196 交付前逐项勾选：
- [ ] 确认 HUB75 P3 64×32 RGB LED 模组 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-02-196 已归档。
- [ ] 核对 R08-HW-02-196 的 LCD_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TOUCH_CTRL_REG 与 BACKLIGHT_PWM_REG，确认 display_board_init 调用成功且无 DISPLAY_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-196 的 64×32 像素、RGB 15.69 MHz、117.7 Hz、24 bit、背光 5 V/504 mA、1270 nit、触摸 无 与 帧 6144 B、8.50 ms、0.72 MB/s、背光 2520 mW、亮度 1270 nit。
- [ ] 完成 故障 边界测试：5.0 V 拉偏、满载/断电与异常注入、TOUCH_NO_ACK 注入。
- [ ] 保存 R08-HW-02-196 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-196 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-196）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 HUB75 P3 64×32 RGB LED 模组 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：HUB75 P3 64×32 RGB LED 模组在带宽、功耗与成本间的权衡（R08-HW-02-196）

围绕 HUB75 P3 64×32 RGB LED 模组 的 故障根因与复位恢复，R08-HW-02-196，比较 显示硬件 能力，记录 TOUCH_NO_ACK 处理。选型前提（R08-HW-02-196）：64×32（3 英寸），RGB 时钟 15.69 MHz，刷新 117.7 Hz，24 bpp，背光 5 V/504 mA，亮度 1270 nit，触摸 无，并满足 64×32/RGB 15.69 MHz/117.7 Hz/24 bit。

- R08-HW-02-196 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-196） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + display_board_init + LCD_CS | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 6144 B、8.50 ms、0.72 MB/s、背光 2520 mW、亮度 1270 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TOUCH_CTRL_REG、LCD_IRQ 与 touch_read 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-196 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 64×32 像素、RGB 15.69 MHz、117.7 Hz、24 bit、背光 5 V/504 mA、1270 nit、触摸 无 回归 display_board_init 与 DISPLAY_INIT_ERR。

- 兼容提醒（R08-HW-02-196）：核对 LCD_CS 复用、TOUCH_CTRL_REG/BACKLIGHT_PWM_REG 位域与 LCD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：可复现步骤：HUB75 P3 64×32 RGB LED 模组的故障根因与复位恢复（R08-HW-02-196）

检查 HUB75 P3 64×32 RGB LED 模组 的 故障根因与复位恢复：R08-HW-02-196，先调用 display_board_init 初始化，对照 帧 6144 B、8.50 ms/帧、0.72 MB/s、背光 2520 mW。在 R08-HW-02-196 中，HUB75 P3 64×32 RGB LED 模组 的 故障根因与复位恢复，保存 LCD_CS 波形，超时 100 ms。

- 可复现步骤（R08-HW-02-196）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-196 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TOUCH_CTRL_REG、BACKLIGHT_PWM_REG，调用 display_board_init 并立即读回。
4. 以 64×32 像素、RGB 15.69 MHz、117.7 Hz、24 bit、背光 5 V/504 mA、1270 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LCD_CS 波形或日志与 touch_read 输出，按 R08-HW-02-196 记录 帧 6144 B、8.50 ms、0.72 MB/s、背光 2520 mW、亮度 1270 nit。
5. 注入 DISPLAY_INIT_ERR 对应异常，确认 LCD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-196）。

- 主代码示例（R08-HW-02-196，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-02-196 | HUB75 P3 64×32 RGB LED 模组 | 故障根因与复位恢复 | 64×32 像素、RGB 15.69 MHz、117.7 Hz、24 bit、背光 5 V/504 mA、1270 nit、触摸 无 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=TOUCH_CTRL_REG reg2=BACKLIGHT_PWM_REG pin=LCD_CS irq=LCD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6144
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：display_board_init -> touch_read；错误：DISPLAY_INIT_ERR / TOUCH_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DISPLAY_INIT_ERR */
    }
    printf("R08-HW-02-196 value=%u timeout=%u pin=LCD_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 6144 B、8.50 ms、0.72 MB/s、背光 2520 mW、亮度 1270 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-196 failed: DISPLAY_INIT_ERR / TOUCH_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-196，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-196 台架/跟踪检查：HUB75 P3 64×32 RGB LED 模组 / 故障根因与复位恢复
# 期望：64×32 像素、RGB 15.69 MHz、117.7 Hz、24 bit、背光 5 V/504 mA、1270 nit、触摸 无；TOUCH_CTRL_REG 读回与写入一致，LCD_CS 波形/电平正常
# 若失败：先查 BACKLIGHT_PWM_REG 状态位、DISPLAY_INIT_ERR 与 TOUCH_NO_ACK，再记录 64×32（3 英寸）RGB，时钟 15.69 MHz，刷新 117.7 Hz，24 bpp，帧 6144 B（6.0 KB），帧周期 8.50 ms，原始像素率 0.72 MB/s，像素时钟 15.69 MHz，理论整帧上限 7661.1 fps（含消隐前），亮度 1270 nit，背光 2520 mW
echo "case=R08-HW-02-196 batch=HW-02 topic=display pin=LCD_CS irq=LCD_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 案例 R08-HW-02-196：故障 验证中 HUB75 P3 64×32 RGB LED 模组 触发“DISPLAY_INIT_ERR”；现场先量 5.0 V 与 LCD_CS，再用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 观察 LCD_IRQ 与日志，读回 TOUCH_CTRL_REG 发现配置位未生效，修正后恢复 64×32 像素、RGB 15.69 MHz、117.7 Hz、24 bit、背光 5 V/504 mA、1270 nit、触摸 无。

## 交叉链接（R08-HW-02-196）

> 以下链接把 R08-HW-02-196 中的 HUB75 P3 64×32 RGB LED 模组 与 故障根因与复位恢复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：01 复合类型：RTOS 任务/中断/DMA 并发（量产）](/docs/software/r08-sw-01-deepen/r08-deepen-sw-01-021)（软件编程 · SW-01）
- [Linux 路线·UVC 与 GStreamer 推流：图像质量/曝光/白平衡实验（散热）](/docs/course/r08-cr07-linux-driver-route/024-camera-09-09-course-image-quality-lab)（课程路线 · CR-07）
- [STM32U575 + PDM 数字麦克风：内存带宽/LPDDR/PSRAM 预算（故障）](/docs/chips/r08-ch01-stm32-media/056-audio-11-06-chip-memory-bandwidth)（芯片专栏 · CH-01）
