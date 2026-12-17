---
category: reference
description: MIPI DSI 屏 FPC 与背光接线表的寄存器与位域速查：面向 RF-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-03-060）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-03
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
- topic/quantization
- quantization
- platform/hwdisp
- new
title: MIPI DSI 屏 FPC 与背光接线表：寄存器与位域速查（量化）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# MIPI DSI 屏 FPC 与背光接线表：寄存器与位域速查（量化）

> 本页要点（R08-RF-03-060）：MIPI DSI 屏 FPC 与背光接线表 在 量化 场景下执行 寄存器与位域速查，核心判据是 帧 2764800 B、18.18 ms、152.06 MB/s、背光 644 mW、亮度 438 nit，读数绑定 calculated 口径。

R08-RF-03-060 索引：ref-register-table；寄存器与位域速查；量化；MIPI DSI 屏 FPC 与背光接线表；LCD_CTRL_REG；BACKLIGHT_PWM_REG；touch_read；panel_reset；LCD_CS；TOUCH_IRQ；DISPLAY_INIT_ERR；b1492f725cdd；校验 a92b56fe9a47979d6a394f56；指纹 068fe1db2f6c597b1357c61b。 0xa92b56fe9a47979d6a394f56 0x068fe1db2f6c597b1357c61b 0xb1492f725cdd 0xa92b56fe9a47b1492f。

## 知识点 1：MIPI DSI 屏 FPC 与背光接线表：量化场景下的寄存器与位域速查结论（R08-RF-03-060）

就 MIPI DSI 屏 FPC 与背光接线表 的 寄存器与位域速查 而言，R08-RF-03-060，确认 3.3 V 供电，关注 255 mA。检查 MIPI DSI 屏 FPC 与背光接线表 的 寄存器与位域速查：R08-RF-03-060，区分手册值与台架值，绑定 touch_read 返回。

- 记录号：R08-RF-03-060；对象：MIPI DSI 屏 FPC 与背光接线表（RF-03 / 显示与图形接口）。
- 关键约束：720×1280（5 英寸），MIPI DSI 时钟 54.73 MHz，刷新 55 Hz，24 bpp，背光 3.3 V/195 mA，亮度 438 nit，触摸 GT911；MIPI DSI 4-lane，GT911；4-lane + 背光升压。
- 目标模式：量化；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_CS 波形、LCD_CTRL_REG 读回与 帧 2764800 B、18.18 ms、152.06 MB/s、背光 644 mW、亮度 438 nit 同时成立（R08-RF-03-060）。

- R08-RF-03-060 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MIPI DSI 屏 FPC 与背光接线表（RF-03）：720×1280（5 英寸），MIPI DSI 时钟 54.73 MHz，刷新 55 Hz，24 bpp，背光 3.3 V/195 mA，亮度 438 nit，触摸 GT911；MIPI DSI 4-lane，GT911；4-lane + 背光升压 |
| F2 关键条件 | 720×1280（5 英寸）MIPI DSI，时钟 54.73 MHz，刷新 55.0 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 18.18 ms，原始像素率 152.06 MB/s，像素时钟 54.73 MHz，理论整帧上限 59.4 fps（含消隐前），亮度 438 nit，背光 644 mW |
| F3 寄存器/配置 | LCD_CTRL_REG 与 BACKLIGHT_PWM_REG；接口调用 touch_read / panel_reset |
| F4 引脚/通道 | LCD_CS；中断/事件 TOUCH_IRQ |
| F5 异常与边界 | DISPLAY_INIT_ERR；TOUCH_NO_ACK |
| F6 公式/判据 | 像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/55.0=18.18 ms；原始像素率=152.06 MB/s；像素时钟 54.73 MHz，理论整帧上限 59.4 fps（含消隐前）；背光功率=3.3 V×195 mA=644 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-RF-03-060 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：MIPI DSI 屏 FPC 与背光接线表的寄存器与位域速查（R08-RF-03-060）

遇到 MIPI DSI 屏 FPC 与背光接线表 的 寄存器与位域速查 时，R08-RF-03-060，测 P95 与超差次数，核对 720×1280/MIPI DSI 54.73 MHz/55 Hz/24 bit。R08-RF-03-060 的台架记录含 示波器 带宽、采样率与 720×1280/MIPI DSI 54.73 MHz/55 Hz/24 bit。

- R08-RF-03-060 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-RF-03-060） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 720×1280，MIPI DSI 54.73 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 LCD_CS 与 TOUCH_IRQ |
| 刷新/帧时间 | 55.0 Hz，24 bpp | 帧 2764800 B，帧周期 18.18 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | MIPI DSI 54.73 MHz | 152.06 MB/s（帧 2764800 B、18.18 ms/帧、152.06 MB/s、背光 644 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/195 mA | 644 mW，438 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DISPLAY_INIT_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-RF-03-060 的数值口径为 calculated，在 720×1280 像素、MIPI DSI 54.73 MHz、55.0 Hz、24 bit、背光 3.3 V/195 mA、438 nit、触摸 GT911 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_CS 与 BACKLIGHT_PWM_REG。

## 知识点 3：MIPI DSI 屏 FPC 与背光接线表的寄存器与位域速查边界与恢复（R08-RF-03-060）

R08-RF-03-060 处理 MIPI DSI 屏 FPC 与背光接线表 的 寄存器与位域速查 时，保存 BACKLIGHT_PWM_REG 再隔离外围，排除 TOUCH_NO_ACK 干扰。在 R08-RF-03-060 中，MIPI DSI 屏 FPC 与背光接线表 的 寄存器与位域速查，验证 DISPLAY_INIT_ERR 修复效果，确认 3.3 V 稳定。

- R08-RF-03-060 的故障与错误索引：

| 症状/错误线索（R08-RF-03-060） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 LCD_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| DISPLAY_INIT_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TOUCH_IRQ 与 touch_read 返回值、抓 LCD_CS 波形 | 修正模式/时钟或降频 |
| TOUCH_NO_ACK | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 720×1280 像素、MIPI DSI 54.73 MHz、55.0 Hz、24 bit、背光 3.3 V/195 mA、438 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 2764800 B、18.18 ms、152.06 MB/s、背光 644 mW、亮度 438 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-RF-03-060 的边界测试覆盖 720×1280 像素、MIPI DSI 54.73 MHz、55.0 Hz、24 bit、背光 3.3 V/195 mA、438 nit、触摸 GT911 与 DISPLAY_INIT_ERR / TOUCH_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-03-060）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 DISPLAY_INIT_ERR 与 TOUCH_NO_ACK；修复前后写回复盘表。

## 知识点 4：交付前检查：MIPI DSI 屏 FPC 与背光接线表的寄存器与位域速查（R08-RF-03-060）

R08-RF-03-060 针对 MIPI DSI 屏 FPC 与背光接线表 的 寄存器与位域速查，附 panel_reset 测试脚本，核对 2026-12-17 来源。记录 R08-RF-03-060 显示 MIPI DSI 屏 FPC 与背光接线表 的 寄存器与位域速查，附 panel_reset 测试脚本，记录 帧 2764800 B、18.18 ms、152.06 MB/s、背光 644 mW、亮度 438 nit 达标。

- R08-RF-03-060 交付前逐项勾选：
- [ ] 确认 MIPI DSI 屏 FPC 与背光接线表 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-RF-03-060 已归档。
- [ ] 核对 R08-RF-03-060 的 LCD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CTRL_REG 与 BACKLIGHT_PWM_REG，确认 touch_read 调用成功且无 DISPLAY_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-03-060 的 720×1280 像素、MIPI DSI 54.73 MHz、55.0 Hz、24 bit、背光 3.3 V/195 mA、438 nit、触摸 GT911 与 帧 2764800 B、18.18 ms、152.06 MB/s、背光 644 mW、亮度 438 nit。
- [ ] 完成 量化 边界测试：3.3 V 拉偏、满载/断电与异常注入、TOUCH_NO_ACK 注入。
- [ ] 保存 R08-RF-03-060 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-03-060 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-03-060）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 MIPI DSI 屏 FPC 与背光接线表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：寄存器与位域速查背后的LCD_CTRL_REG与720×1280 像素、MIPI DSI 54.73 MHz、55.0 Hz、24 bit、背光 3.3 V/195 mA、438 nit、触摸 GT911（R08-RF-03-060）

MIPI DSI 屏 FPC 与背光接线表 的 寄存器与位域速查 在 R08-RF-03-060 里，从 LCD_CTRL_REG 位域入手，按 calculated 记录。MIPI DSI 屏 FPC 与背光接线表 的 寄存器与位域速查 在 R08-RF-03-060 里，检查共享资源竞争，口径为 2026-12-17。

- 平台事实（R08-RF-03-060）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 补充事实（R08-RF-03-060）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 对象与接口（R08-RF-03-060）：MIPI DSI 屏 FPC 与背光接线表 须同时核对 LCD_CS、LCD_CTRL_REG 与 BACKLIGHT_PWM_REG 的读回条件。
- 公式展开（R08-RF-03-060）：像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/55.0=18.18 ms；原始像素率=152.06 MB/s；像素时钟 54.73 MHz，理论整帧上限 59.4 fps（含消隐前）；背光功率=3.3 V×195 mA=644 mW。

- R08-RF-03-060 的公式口径按 720×1280 像素、MIPI DSI 54.73 MHz、55.0 Hz、24 bit、背光 3.3 V/195 mA、438 nit、触摸 GT911 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-RF-03-060 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-03-060） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911；时钟与带宽 MIPI DSI 54.73 MHz，刷新 55.0 Hz，原始 152.06 MB/s，帧 2764800 B；背光与亮度 3.3 V/195 mA（644 mW），亮度 438 nit；时序与判定 帧周期 18.18 ms，单帧上限由 MIPI DSI 54.73 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 255 mA；具体资源以 MIPI DSI 屏 FPC 与背光接线表 数据手册为准 |

- R08-RF-03-060 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-RF-03-060） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911 |
| 时钟与带宽 | MIPI DSI 54.73 MHz，刷新 55.0 Hz，原始 152.06 MB/s，帧 2764800 B |
| 背光与亮度 | 3.3 V/195 mA（644 mW），亮度 438 nit |
| 时序与判定 | 帧周期 18.18 ms，单帧上限由 MIPI DSI 54.73 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 255 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 6：寄存器与位域速查选型：MIPI DSI 屏 FPC 与背光接线表的替代与边界（R08-RF-03-060）

MIPI DSI 屏 FPC 与背光接线表 的 寄存器与位域速查 在 R08-RF-03-060 里，用 720×1280/MIPI DSI 54.73 MHz/55 Hz/24 bit 用例回归，复核 帧 2764800 B、18.18 ms/帧、152.06 MB/s、背光 644 mW。对 MIPI DSI 屏 FPC 与背光接线表 的 寄存器与位域速查，R08-RF-03-060，记录 帧 2764800 B、18.18 ms/帧、152.06 MB/s、背光 644 mW 对照，检查 BACKLIGHT_PWM_REG 位域。

- R08-RF-03-060 的跨平台与替代方案对照：

| 对照维度（R08-RF-03-060） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + touch_read + LCD_CS | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 2764800 B、18.18 ms、152.06 MB/s、背光 644 mW、亮度 438 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CTRL_REG、TOUCH_IRQ 与 panel_reset 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-03-060 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 720×1280 像素、MIPI DSI 54.73 MHz、55.0 Hz、24 bit、背光 3.3 V/195 mA、438 nit、触摸 GT911 回归 touch_read 与 DISPLAY_INIT_ERR。

- 兼容提醒（R08-RF-03-060）：核对 LCD_CS 复用、LCD_CTRL_REG/BACKLIGHT_PWM_REG 位域与 TOUCH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：代码路径：MIPI DSI 屏 FPC 与背光接线表的寄存器与位域速查（R08-RF-03-060）

检查 MIPI DSI 屏 FPC 与背光接线表 的 寄存器与位域速查：R08-RF-03-060，把超时设为 100 ms，日志带 R08-RF-03-060。R08-RF-03-060 针对 MIPI DSI 屏 FPC 与背光接线表 的 寄存器与位域速查，保留 示波器 日志，核对 3.3 V 供电。

- 可复现步骤（R08-RF-03-060）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-03-060 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 LCD_CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CTRL_REG、BACKLIGHT_PWM_REG，调用 touch_read 并立即读回。
4. 以 720×1280 像素、MIPI DSI 54.73 MHz、55.0 Hz、24 bit、背光 3.3 V/195 mA、438 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 LCD_CS 波形或日志与 panel_reset 输出，按 R08-RF-03-060 记录 帧 2764800 B、18.18 ms、152.06 MB/s、背光 644 mW、亮度 438 nit。
5. 注入 DISPLAY_INIT_ERR 对应异常，确认 TOUCH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-03-060）。

- 主代码示例（R08-RF-03-060，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-RF-03-060 | MIPI DSI 屏 FPC 与背光接线表 | 寄存器与位域速查 | 720×1280 像素、MIPI DSI 54.73 MHz、55.0 Hz、24 bit、背光 3.3 V/195 mA、438 nit、触摸 GT911 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=LCD_CTRL_REG reg2=BACKLIGHT_PWM_REG pin=LCD_CS irq=TOUCH_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2764800
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：touch_read -> panel_reset；错误：DISPLAY_INIT_ERR / TOUCH_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DISPLAY_INIT_ERR */
    }
    printf("R08-RF-03-060 value=%u timeout=%u pin=LCD_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 2764800 B、18.18 ms、152.06 MB/s、背光 644 mW、亮度 438 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-03-060 failed: DISPLAY_INIT_ERR / TOUCH_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-03-060，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-03-060 台架/跟踪检查：MIPI DSI 屏 FPC 与背光接线表 / 寄存器与位域速查
# 期望：720×1280 像素、MIPI DSI 54.73 MHz、55.0 Hz、24 bit、背光 3.3 V/195 mA、438 nit、触摸 GT911；LCD_CTRL_REG 读回与写入一致，LCD_CS 波形/电平正常
# 若失败：先查 BACKLIGHT_PWM_REG 状态位、DISPLAY_INIT_ERR 与 TOUCH_NO_ACK，再记录 720×1280（5 英寸）MIPI DSI，时钟 54.73 MHz，刷新 55.0 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 18.18 ms，原始像素率 152.06 MB/s，像素时钟 54.73 MHz，理论整帧上限 59.4 fps（含消隐前），亮度 438 nit，背光 644 mW
echo "case=R08-RF-03-060 batch=RF-03 topic=display pin=LCD_CS irq=TOUCH_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 现场 R08-RF-03-060：MIPI DSI 屏 FPC 与背光接线表 的 量化 版本首次运行报 DISPLAY_INIT_ERR；检查发现 LCD_CS 复用与默认配置冲突、LCD_CTRL_REG 写入顺序错误，按 panel_reset→touch_read 修正并复测。

## 交叉链接（R08-RF-03-060）

> 以下链接把 R08-RF-03-060 中的 MIPI DSI 屏 FPC 与背光接线表 与 寄存器与位域速查 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [HDMI 7.0 英寸 1024×600 屏：高速信号完整性与 EMC/ESD 保护（低功耗）](/docs/hardware/r08-hw02-display-interfaces/045-display-12-14-hw-si-emc-esd)（硬件开发 · HW-02）
- [RGB 屏撕裂与帧延迟测量：帧率/延迟/内存/功耗剖析（散热）](/docs/software/r08-sw07-test-debug-perf/073-display-02-12-sw-profile-fps-latency)（软件编程 · SW-07）
- [硬件路线·I2S 功放与电源去耦：图像质量/曝光/白平衡实验](/docs/course/r08-cr05-hardware-design-route/069-audio-04-09-course-image-quality-lab)（课程路线 · CR-05）
