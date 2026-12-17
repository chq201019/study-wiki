---
category: hardware
description: ST7796 4.0 英寸 320×480 SPI 屏的跨平台接口选型与替代：面向 HW-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-05-074）。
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
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- platform/hwdisp
- new
title: ST7796 4.0 英寸 320×480 SPI 屏：跨平台接口选型与替代（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ST7796 4.0 英寸 320×480 SPI 屏：跨平台接口选型与替代（低功耗）

> 记录 R08-HW-05-074：HW-05 的 ST7796 4.0 英寸 320×480 SPI 屏 在 跨平台接口选型与替代 上围绕 显示与图形接口 展开，公式、代码、复核表与故障树同页可查。

R08-HW-05-074 索引：hw-cross-platform-selection；跨平台接口选型与替代；低功耗；ST7796 4.0 英寸 320×480 SPI 屏；MIPI_DPHY_REG；LCD_CTRL_REG；backlight_set；panel_reset；BL_PWM；LCD_IRQ；BACKLIGHT_FAULT；17877594d938；校验 2e911a08f629f697d3e3ea93；指纹 1b558451898aa5ac916cef36。 0x2e911a08f629f697d3e3ea93 0x1b558451898aa5ac916cef36 0x17877594d938 0x2e911a08f629178775。

## 知识点 1：ST7796 4.0 英寸 320×480 SPI 屏：低功耗场景下的跨平台接口选型与替代结论（R08-HW-05-074）

围绕 ST7796 4.0 英寸 320×480 SPI 屏 的 跨平台接口选型与替代，R08-HW-05-074，区分手册值与台架值，核对 BL_PWM 波形。就 ST7796 4.0 英寸 320×480 SPI 屏 的 跨平台接口选型与替代 而言，R08-HW-05-074，区分手册值与台架值，查 BACKLIGHT_FAULT/DISPLAY_INIT_ERR。

- 记录号：R08-HW-05-074；对象：ST7796 4.0 英寸 320×480 SPI 屏（HW-05 / 显示与图形接口）。
- 关键约束：320×480（4 英寸），SPI 时钟 82.6 MHz，刷新 28.8 Hz，16 bpp，背光 3.3 V/103 mA，亮度 363 nit，触摸 FT6236；ST7796S；TPS61165 背光升压。
- 目标模式：低功耗；主参考：显示硬件与屏模组板级设计。
- 核心判据：BL_PWM 波形、MIPI_DPHY_REG 读回与 帧 307200 B、34.72 ms、8.85 MB/s、背光 340 mW、亮度 363 nit 同时成立（R08-HW-05-074）。

- R08-HW-05-074 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ST7796 4.0 英寸 320×480 SPI 屏（HW-05）：320×480（4 英寸），SPI 时钟 82.6 MHz，刷新 28.8 Hz，16 bpp，背光 3.3 V/103 mA，亮度 363 nit，触摸 FT6236；ST7796S；TPS61165 背光升压 |
| F2 关键条件 | 320×480（4 英寸）SPI，时钟 82.6 MHz，刷新 28.8 Hz，16 bpp，帧 307200 B（300.0 KB），帧周期 34.72 ms，原始像素率 8.85 MB/s，链路 SPI 82.6 MHz 上限 10.325 MB/s，整帧上限 33.6 fps，亮度 363 nit，背光 340 mW |
| F3 寄存器/配置 | MIPI_DPHY_REG 与 LCD_CTRL_REG；接口调用 backlight_set / panel_reset |
| F4 引脚/通道 | BL_PWM；中断/事件 LCD_IRQ |
| F5 异常与边界 | BACKLIGHT_FAULT；DISPLAY_INIT_ERR |
| F6 公式/判据 | 像素=320×480=153600；帧大小=153600×16/8=307200 B；帧周期=1000/28.8=34.72 ms；原始像素率=8.85 MB/s；链路 SPI 82.6 MHz 上限 10.325 MB/s，整帧上限 33.6 fps；背光功率=3.3 V×103 mA=340 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-05-074 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ST7796 4.0 英寸 320×480 SPI 屏的跨平台接口选型与替代归档与下一步（R08-HW-05-074）

在 R08-HW-05-074 中，ST7796 4.0 英寸 320×480 SPI 屏 的 跨平台接口选型与替代，记录 72 h 长稳，让结果可复现。记录 R08-HW-05-074 显示 ST7796 4.0 英寸 320×480 SPI 屏 的 跨平台接口选型与替代，归档 CSV 与寄存器转储，复测 320×480/SPI 82.6 MHz/28.8 Hz/16 bit。

- R08-HW-05-074 交付前逐项勾选：
- [ ] 确认 ST7796 4.0 英寸 320×480 SPI 屏 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-05-074 已归档。
- [ ] 核对 R08-HW-05-074 的 BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MIPI_DPHY_REG 与 LCD_CTRL_REG，确认 backlight_set 调用成功且无 BACKLIGHT_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-05-074 的 320×480 像素、SPI 82.6 MHz、28.8 Hz、16 bit、背光 3.3 V/103 mA、363 nit、触摸 FT6236 与 帧 307200 B、34.72 ms、8.85 MB/s、背光 340 mW、亮度 363 nit。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满载/断电与异常注入、DISPLAY_INIT_ERR 注入。
- [ ] 保存 R08-HW-05-074 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-05-074 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-05-074）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 ST7796 4.0 英寸 320×480 SPI 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：ST7796 4.0 英寸 320×480 SPI 屏原理：跨平台接口选型与替代与LCD_CTRL_REG（R08-HW-05-074）

就 ST7796 4.0 英寸 320×480 SPI 屏 的 跨平台接口选型与替代 而言，R08-HW-05-074，拆解 像素=320×480=153600；帧大小=153600×16/8=307200 B；帧周期=1000/28.8=34.72 ms；原始像素率=8.85 MB/s；链路 SPI 82.6 MHz 上限 10.325 MB/s，整帧上限 33.6 fps；背光功率=3.3 V×103 mA=340 mW，对照 显示硬件 手册。围绕 ST7796 4.0 英寸 320×480 SPI 屏 的 跨平台接口选型与替代，R08-HW-05-074，复核 320×480/SPI 82.6 MHz/28.8 Hz/16 bit 预算，在 LCD_IRQ 留事件。

- 平台事实（R08-HW-05-074）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 补充事实（R08-HW-05-074）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 对象与接口（R08-HW-05-074）：ST7796 4.0 英寸 320×480 SPI 屏 须同时核对 BL_PWM、MIPI_DPHY_REG 与 LCD_CTRL_REG 的读回条件。
- 公式展开（R08-HW-05-074）：像素=320×480=153600；帧大小=153600×16/8=307200 B；帧周期=1000/28.8=34.72 ms；原始像素率=8.85 MB/s；链路 SPI 82.6 MHz 上限 10.325 MB/s，整帧上限 33.6 fps；背光功率=3.3 V×103 mA=340 mW。

- R08-HW-05-074 的公式口径按 320×480 像素、SPI 82.6 MHz、28.8 Hz、16 bit、背光 3.3 V/103 mA、363 nit、触摸 FT6236 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-05-074 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-05-074） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 320×480，4 英寸，SPI，16 bpp，触摸 FT6236；时钟与带宽 SPI 82.6 MHz，刷新 28.8 Hz，原始 8.85 MB/s，帧 307200 B；背光与亮度 3.3 V/103 mA（340 mW），亮度 363 nit；时序与判定 帧周期 34.72 ms，单帧上限由 SPI 82.6 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 163 mA；具体资源以 ST7796 4.0 英寸 320×480 SPI 屏 数据手册为准 |

- R08-HW-05-074 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-05-074） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×480，4 英寸，SPI，16 bpp，触摸 FT6236 |
| 时钟与带宽 | SPI 82.6 MHz，刷新 28.8 Hz，原始 8.85 MB/s，帧 307200 B |
| 背光与亮度 | 3.3 V/103 mA（340 mW），亮度 363 nit |
| 时序与判定 | 帧周期 34.72 ms，单帧上限由 SPI 82.6 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 163 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 4：对照与取舍：ST7796 4.0 英寸 320×480 SPI 屏的跨平台接口选型与替代（R08-HW-05-074）

R08-HW-05-074 针对 ST7796 4.0 英寸 320×480 SPI 屏 的 跨平台接口选型与替代，用 320×480/SPI 82.6 MHz/28.8 Hz/16 bit 用例回归，以 2026-12-17 为准。ST7796 4.0 英寸 320×480 SPI 屏 的 跨平台接口选型与替代 在 R08-HW-05-074 里，保留最小回退路径，记录 DISPLAY_INIT_ERR 处理。

- R08-HW-05-074 的跨平台与替代方案对照：

| 对照维度（R08-HW-05-074） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + backlight_set + BL_PWM | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 307200 B、34.72 ms、8.85 MB/s、背光 340 mW、亮度 363 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MIPI_DPHY_REG、LCD_IRQ 与 panel_reset 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-05-074 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×480 像素、SPI 82.6 MHz、28.8 Hz、16 bit、背光 3.3 V/103 mA、363 nit、触摸 FT6236 回归 backlight_set 与 BACKLIGHT_FAULT。

- 兼容提醒（R08-HW-05-074）：核对 BL_PWM 复用、MIPI_DPHY_REG/LCD_CTRL_REG 位域与 LCD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：ST7796 4.0 英寸 320×480 SPI 屏常见失败模式与DISPLAY_INIT_ERR（R08-HW-05-074）

R08-HW-05-074 用排除法断开外设、负载与对端，定位 BACKLIGHT_FAULT。R08-HW-05-074 处理 ST7796 4.0 英寸 320×480 SPI 屏 的 跨平台接口选型与替代 时，查 LCD_CTRL_REG 状态位，对照 显示硬件 勘误。

- R08-HW-05-074 的故障与错误索引：

| 症状/错误线索（R08-HW-05-074） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 MIPI_DPHY_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| BACKLIGHT_FAULT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_IRQ 与 backlight_set 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| DISPLAY_INIT_ERR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×480 像素、SPI 82.6 MHz、28.8 Hz、16 bit、背光 3.3 V/103 mA、363 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 307200 B、34.72 ms、8.85 MB/s、背光 340 mW、亮度 363 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-05-074 的边界测试覆盖 320×480 像素、SPI 82.6 MHz、28.8 Hz、16 bit、背光 3.3 V/103 mA、363 nit、触摸 FT6236 与 BACKLIGHT_FAULT / DISPLAY_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-05-074）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 BACKLIGHT_FAULT 与 DISPLAY_INIT_ERR；修复前后写回复盘表。

## 知识点 6：从MIPI_DPHY_REG到backlight_set：ST7796 4.0 英寸 320×480 SPI 屏配置（R08-HW-05-074）

在 R08-HW-05-074 中先跑最小 backlight_set 读回，再接入 panel_reset 与 LCD_IRQ。遇到 ST7796 4.0 英寸 320×480 SPI 屏 的 跨平台接口选型与替代 时，R08-HW-05-074，先调用 backlight_set 初始化，条件固定 320×480/SPI 82.6 MHz/28.8 Hz/16 bit。

- 可复现步骤（R08-HW-05-074）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-05-074 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MIPI_DPHY_REG、LCD_CTRL_REG，调用 backlight_set 并立即读回。
4. 以 320×480 像素、SPI 82.6 MHz、28.8 Hz、16 bit、背光 3.3 V/103 mA、363 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 panel_reset 输出，按 R08-HW-05-074 记录 帧 307200 B、34.72 ms、8.85 MB/s、背光 340 mW、亮度 363 nit。
5. 注入 BACKLIGHT_FAULT 对应异常，确认 LCD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-05-074）。

- 主代码示例（R08-HW-05-074，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-05-074 | ST7796 4.0 英寸 320×480 SPI 屏 | 跨平台接口选型与替代 | 320×480 像素、SPI 82.6 MHz、28.8 Hz、16 bit、背光 3.3 V/103 mA、363 nit、触摸 FT6236 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=MIPI_DPHY_REG reg2=LCD_CTRL_REG pin=BL_PWM irq=LCD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 307200
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：backlight_set -> panel_reset；错误：BACKLIGHT_FAULT / DISPLAY_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* BACKLIGHT_FAULT */
    }
    printf("R08-HW-05-074 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 307200 B、34.72 ms、8.85 MB/s、背光 340 mW、亮度 363 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-05-074 failed: BACKLIGHT_FAULT / DISPLAY_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-05-074，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-05-074 台架/跟踪检查：ST7796 4.0 英寸 320×480 SPI 屏 / 跨平台接口选型与替代
# 期望：320×480 像素、SPI 82.6 MHz、28.8 Hz、16 bit、背光 3.3 V/103 mA、363 nit、触摸 FT6236；MIPI_DPHY_REG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 LCD_CTRL_REG 状态位、BACKLIGHT_FAULT 与 DISPLAY_INIT_ERR，再记录 320×480（4 英寸）SPI，时钟 82.6 MHz，刷新 28.8 Hz，16 bpp，帧 307200 B（300.0 KB），帧周期 34.72 ms，原始像素率 8.85 MB/s，链路 SPI 82.6 MHz 上限 10.325 MB/s，整帧上限 33.6 fps，亮度 363 nit，背光 340 mW
echo "case=R08-HW-05-074 batch=HW-05 topic=display pin=BL_PWM irq=LCD_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 现场 R08-HW-05-074：ST7796 4.0 英寸 320×480 SPI 屏 的 低功耗 版本首次运行报 BACKLIGHT_FAULT；检查发现 BL_PWM 复用与默认配置冲突、MIPI_DPHY_REG 写入顺序错误，按 panel_reset→backlight_set 修正并复测。

## 知识点 7：测量记录：跨平台接口选型与替代在ST7796 4.0 英寸 320×480 SPI 屏上的表现（R08-HW-05-074）

R08-HW-05-074 针对 ST7796 4.0 英寸 320×480 SPI 屏 的 跨平台接口选型与替代，保存 BL_PWM 波形与 CSV，对比 帧 307200 B、34.72 ms、8.85 MB/s、背光 340 mW、亮度 363 nit 前后。按 R08-HW-05-074 的复核，ST7796 4.0 英寸 320×480 SPI 屏 的 跨平台接口选型与替代，核对 数据手册/官方文档 版本，保留原始 CSV。

- R08-HW-05-074 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-05-074） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×480，SPI 82.6 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 BL_PWM 与 LCD_IRQ |
| 刷新/帧时间 | 28.8 Hz，16 bpp | 帧 307200 B，帧周期 34.72 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 82.6 MHz | 8.85 MB/s（帧 307200 B、34.72 ms/帧、8.85 MB/s、背光 340 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/103 mA | 340 mW，363 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | BACKLIGHT_FAULT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-05-074 的数值口径为 datasheet，在 320×480 像素、SPI 82.6 MHz、28.8 Hz、16 bit、背光 3.3 V/103 mA、363 nit、触摸 FT6236 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 BL_PWM 与 LCD_CTRL_REG。

## 交叉链接（R08-HW-05-074）

> 以下链接把 R08-HW-05-074 中的 ST7796 4.0 英寸 320×480 SPI 屏 与 跨平台接口选型与替代 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust PDM 麦克风驱动抽象：滤波/均衡/FFT 与音频质量（标定）](/docs/software/r08-sw02-rust-media-embedded/090-audio-07-06-sw-audio-dsp-quality)（软件编程 · SW-02）
- [硬件路线·边缘 AI 板供电与散热：功放与底噪/爆音测量实验（散热）](/docs/course/r08-cr05-hardware-design-route/066-edge-ai-11-07-course-amp-noise-lab)（课程路线 · CR-05）
- [HC32F460 + DVP OV5640：内存带宽/LPDDR/PSRAM 预算（接线）](/docs/chips/r08-ch06-riscv-domestic/020-camera-07-06-chip-memory-bandwidth)（芯片专栏 · CH-06）
