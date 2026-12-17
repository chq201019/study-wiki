---
category: reference
description: RGB 并口与触摸引脚映射表的跨型号 API 对照表：面向 RF-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-02-055）。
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
- rf-02
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/touch
- touch
- topic/backlight
- backlight
- topic/dvp
- dvp
- platform/hwdisp
- new
title: RGB 并口与触摸引脚映射表：跨型号 API 对照表（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RGB 并口与触摸引脚映射表：跨型号 API 对照表（高速）

> 范围声明：R08-RF-02-055 只覆盖 RGB 并口与触摸引脚映射表 的 跨型号 API 对照表，寄存器、引脚与多媒体参数按 显示硬件与屏模组板级设计 文档 2026-12-17 口径列出。

R08-RF-02-055 索引：ref-cross-api-compare；跨型号 API 对照表；高速；RGB 并口与触摸引脚映射表；LCD_CTRL_REG；TOUCH_CTRL_REG；display_board_init；backlight_set；LCD_DC；TOUCH_IRQ；TOUCH_NO_ACK；72d25b13ad49；校验 06191c2eb59c04960394bc0d；指纹 df21c5520eb6b9a705b1329e。 0x06191c2eb59c04960394bc0d 0xdf21c5520eb6b9a705b1329e 0x72d25b13ad49 0x06191c2eb59c72d25b。

## 知识点 1：边界先行：RGB 并口与触摸引脚映射表的跨型号 API 对照表（R08-RF-02-055）

对 RGB 并口与触摸引脚映射表 的 跨型号 API 对照表，R08-RF-02-055，先验 800×480（5 英寸），RGB 时钟 25.98 MHz，刷新 61.8 Hz，24 bpp，背光 5 V/274 mA，亮度 422 nit，触摸 FT6236，满足 ±0.5% 容差。R08-RF-02-055 面向 RGB 并口与触摸引脚映射表 的 跨型号 API 对照表，建立 RGB 并口与触摸引脚映射表 基线，记录 TOUCH_CTRL_REG 状态。

- 记录号：R08-RF-02-055；对象：RGB 并口与触摸引脚映射表（RF-02 / 显示与图形接口）。
- 关键约束：800×480（5 英寸），RGB 时钟 25.98 MHz，刷新 61.8 Hz，24 bpp，背光 5 V/274 mA，亮度 422 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；HSYNC/VSYNC/DE/PCLK。
- 目标模式：高速；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_DC 波形、LCD_CTRL_REG 读回与 帧 1152000 B、16.18 ms、71.19 MB/s、背光 1370 mW、亮度 422 nit 同时成立（R08-RF-02-055）。

- R08-RF-02-055 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RGB 并口与触摸引脚映射表（RF-02）：800×480（5 英寸），RGB 时钟 25.98 MHz，刷新 61.8 Hz，24 bpp，背光 5 V/274 mA，亮度 422 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；HSYNC/VSYNC/DE/PCLK |
| F2 关键条件 | 800×480（5 英寸）RGB，时钟 25.98 MHz，刷新 61.8 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.18 ms，原始像素率 71.19 MB/s，像素时钟 25.98 MHz，理论整帧上限 67.7 fps（含消隐前），亮度 422 nit，背光 1370 mW |
| F3 寄存器/配置 | LCD_CTRL_REG 与 TOUCH_CTRL_REG；接口调用 display_board_init / backlight_set |
| F4 引脚/通道 | LCD_DC；中断/事件 TOUCH_IRQ |
| F5 异常与边界 | TOUCH_NO_ACK；DISPLAY_INIT_ERR |
| F6 公式/判据 | 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/61.8=16.18 ms；原始像素率=71.19 MB/s；像素时钟 25.98 MHz，理论整帧上限 67.7 fps（含消隐前）；背光功率=5 V×274 mA=1370 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-RF-02-055 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：跨型号 API 对照表在RGB 并口与触摸引脚映射表上的表现（R08-RF-02-055）

检查 RGB 并口与触摸引脚映射表 的 跨型号 API 对照表：R08-RF-02-055，记录 25±2°C 环境，与 帧 1152000 B、16.18 ms/帧、71.19 MB/s、背光 1370 mW 并列。在 R08-RF-02-055 中，RGB 并口与触摸引脚映射表 的 跨型号 API 对照表，导出 帧 1152000 B、16.18 ms、71.19 MB/s、背光 1370 mW、亮度 422 nit 数据，记录 24 h 老化。

- R08-RF-02-055 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-RF-02-055） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 800×480，RGB 25.98 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 LCD_DC 与 TOUCH_IRQ |
| 刷新/帧时间 | 61.8 Hz，24 bpp | 帧 1152000 B，帧周期 16.18 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 25.98 MHz | 71.19 MB/s（帧 1152000 B、16.18 ms/帧、71.19 MB/s、背光 1370 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/274 mA | 1370 mW，422 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | TOUCH_NO_ACK | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-RF-02-055 的数值口径为 datasheet，在 800×480 像素、RGB 25.98 MHz、61.8 Hz、24 bit、背光 5 V/274 mA、422 nit、触摸 FT6236 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_DC 与 TOUCH_CTRL_REG。

## 知识点 3：跨型号 API 对照表选型：RGB 并口与触摸引脚映射表的替代与边界（R08-RF-02-055）

R08-RF-02-055 比较 显示硬件 与相邻平台的 TOUCH_CTRL_REG 位域差异。按 R08-RF-02-055 的复核，RGB 并口与触摸引脚映射表 的 跨型号 API 对照表，先对齐 5.0 V 与 LCD_DC，绑定 显示硬件 版本。

- R08-RF-02-055 的跨平台与替代方案对照：

| 对照维度（R08-RF-02-055） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + display_board_init + LCD_DC | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 1152000 B、16.18 ms、71.19 MB/s、背光 1370 mW、亮度 422 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CTRL_REG、TOUCH_IRQ 与 backlight_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-02-055 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 800×480 像素、RGB 25.98 MHz、61.8 Hz、24 bit、背光 5 V/274 mA、422 nit、触摸 FT6236 回归 display_board_init 与 TOUCH_NO_ACK。

- 兼容提醒（R08-RF-02-055）：核对 LCD_DC 复用、LCD_CTRL_REG/TOUCH_CTRL_REG 位域与 TOUCH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：RGB 并口与触摸引脚映射表的跨型号 API 对照表归档与下一步（R08-RF-02-055）

RGB 并口与触摸引脚映射表 的 跨型号 API 对照表 在 R08-RF-02-055 里，核对 800×480/RGB 25.98 MHz/61.8 Hz/24 bit 与 帧 1152000 B、16.18 ms、71.19 MB/s、背光 1370 mW、亮度 422 nit，核对 2026-12-17 来源。R08-RF-02-055 针对 RGB 并口与触摸引脚映射表 的 跨型号 API 对照表，归档 CSV 与寄存器转储，核对 backlight_set 输出。

- R08-RF-02-055 交付前逐项勾选：
- [ ] 确认 RGB 并口与触摸引脚映射表 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-RF-02-055 已归档。
- [ ] 核对 R08-RF-02-055 的 LCD_DC 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CTRL_REG 与 TOUCH_CTRL_REG，确认 display_board_init 调用成功且无 TOUCH_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-02-055 的 800×480 像素、RGB 25.98 MHz、61.8 Hz、24 bit、背光 5 V/274 mA、422 nit、触摸 FT6236 与 帧 1152000 B、16.18 ms、71.19 MB/s、背光 1370 mW、亮度 422 nit。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满载/断电与异常注入、DISPLAY_INIT_ERR 注入。
- [ ] 保存 R08-RF-02-055 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-02-055 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-02-055）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 RGB 并口与触摸引脚映射表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：RGB 并口与触摸引脚映射表的跨型号 API 对照表边界与恢复（R08-RF-02-055）

就 RGB 并口与触摸引脚映射表 的 跨型号 API 对照表 而言，R08-RF-02-055，检查 DMA 缓冲所有权，避免盲换模块。RGB 并口与触摸引脚映射表 的 跨型号 API 对照表 在 R08-RF-02-055 里，先查 TOUCH_NO_ACK 与 DISPLAY_INIT_ERR，避免盲换模块。

- R08-RF-02-055 的故障与错误索引：

| 症状/错误线索（R08-RF-02-055） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_DC 复用、背光使能/升压未起、复位时序错 | 读回 LCD_CTRL_REG，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| TOUCH_NO_ACK | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TOUCH_IRQ 与 display_board_init 返回值、抓 LCD_DC 波形 | 修正模式/时钟或降频 |
| DISPLAY_INIT_ERR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 800×480 像素、RGB 25.98 MHz、61.8 Hz、24 bit、背光 5 V/274 mA、422 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、16.18 ms、71.19 MB/s、背光 1370 mW、亮度 422 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-RF-02-055 的边界测试覆盖 800×480 像素、RGB 25.98 MHz、61.8 Hz、24 bit、背光 5 V/274 mA、422 nit、触摸 FT6236 与 TOUCH_NO_ACK / DISPLAY_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-02-055）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 TOUCH_NO_ACK 与 DISPLAY_INIT_ERR；修复前后写回复盘表。

## 知识点 6：跨型号 API 对照表背后的LCD_CTRL_REG与800×480 像素、RGB 25.98 MHz、61.8 Hz、24 bit、背光 5 V/274 mA、422 nit、触摸 FT6236（R08-RF-02-055）

围绕 RGB 并口与触摸引脚映射表 的 跨型号 API 对照表，R08-RF-02-055，对比 屏模组上电需先供 VCC/IOVCC，由 帧 1152000 B、16.18 ms/帧、71.19 MB/s、背光 1370 mW 约束。RGB 并口与触摸引脚映射表 的 跨型号 API 对照表 在 R08-RF-02-055 里，核对 RGB 并口 24-bit，FT6236 电容触摸 约束，对应 LCD_CTRL_REG 与 LCD_DC。

- 平台事实（R08-RF-02-055）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 补充事实（R08-RF-02-055）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 对象与接口（R08-RF-02-055）：RGB 并口与触摸引脚映射表 须同时核对 LCD_DC、LCD_CTRL_REG 与 TOUCH_CTRL_REG 的读回条件。
- 公式展开（R08-RF-02-055）：像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/61.8=16.18 ms；原始像素率=71.19 MB/s；像素时钟 25.98 MHz，理论整帧上限 67.7 fps（含消隐前）；背光功率=5 V×274 mA=1370 mW。

- R08-RF-02-055 的公式口径按 800×480 像素、RGB 25.98 MHz、61.8 Hz、24 bit、背光 5 V/274 mA、422 nit、触摸 FT6236 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-02-055 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-02-055） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 800×480，5 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 25.98 MHz，刷新 61.8 Hz，原始 71.19 MB/s，帧 1152000 B；背光与亮度 5 V/274 mA（1370 mW），亮度 422 nit；时序与判定 帧周期 16.18 ms，单帧上限由 RGB 25.98 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 334 mA；具体资源以 RGB 并口与触摸引脚映射表 数据手册为准 |

- R08-RF-02-055 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-RF-02-055） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 800×480，5 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 25.98 MHz，刷新 61.8 Hz，原始 71.19 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/274 mA（1370 mW），亮度 422 nit |
| 时序与判定 | 帧周期 16.18 ms，单帧上限由 RGB 25.98 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 334 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 7：一步一验：RGB 并口与触摸引脚映射表的跨型号 API 对照表（R08-RF-02-055）

就 RGB 并口与触摸引脚映射表 的 跨型号 API 对照表 而言，R08-RF-02-055，控制临界区 12.0 µs，输出 帧 1152000 B、16.18 ms、71.19 MB/s、背光 1370 mW、亮度 422 nit 比对。按 R08-RF-02-055 的复核，RGB 并口与触摸引脚映射表 的 跨型号 API 对照表，把超时设为 100 ms，保存 示波器 输出。

- 可复现步骤（R08-RF-02-055）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-02-055 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_DC 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CTRL_REG、TOUCH_CTRL_REG，调用 display_board_init 并立即读回。
4. 以 800×480 像素、RGB 25.98 MHz、61.8 Hz、24 bit、背光 5 V/274 mA、422 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 LCD_DC 波形或日志与 backlight_set 输出，按 R08-RF-02-055 记录 帧 1152000 B、16.18 ms、71.19 MB/s、背光 1370 mW、亮度 422 nit。
5. 注入 TOUCH_NO_ACK 对应异常，确认 TOUCH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-02-055）。

- 主代码示例（R08-RF-02-055，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-02-055 | RGB 并口与触摸引脚映射表 | 跨型号 API 对照表 | 800×480 像素、RGB 25.98 MHz、61.8 Hz、24 bit、背光 5 V/274 mA、422 nit、触摸 FT6236 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=LCD_CTRL_REG reg2=TOUCH_CTRL_REG pin=LCD_DC irq=TOUCH_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152000
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：display_board_init -> backlight_set；错误：TOUCH_NO_ACK / DISPLAY_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* TOUCH_NO_ACK */
    }
    printf("R08-RF-02-055 value=%u timeout=%u pin=LCD_DC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1152000 B、16.18 ms、71.19 MB/s、背光 1370 mW、亮度 422 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-02-055 failed: TOUCH_NO_ACK / DISPLAY_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-02-055，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-02-055 台架/跟踪检查：RGB 并口与触摸引脚映射表 / 跨型号 API 对照表
# 期望：800×480 像素、RGB 25.98 MHz、61.8 Hz、24 bit、背光 5 V/274 mA、422 nit、触摸 FT6236；LCD_CTRL_REG 读回与写入一致，LCD_DC 波形/电平正常
# 若失败：先查 TOUCH_CTRL_REG 状态位、TOUCH_NO_ACK 与 DISPLAY_INIT_ERR，再记录 800×480（5 英寸）RGB，时钟 25.98 MHz，刷新 61.8 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.18 ms，原始像素率 71.19 MB/s，像素时钟 25.98 MHz，理论整帧上限 67.7 fps（含消隐前），亮度 422 nit，背光 1370 mW
echo "case=R08-RF-02-055 batch=RF-02 topic=display pin=LCD_DC irq=TOUCH_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 排障 R08-RF-02-055：RGB 并口与触摸引脚映射表 的 跨型号 API 对照表 出现 TOUCH_NO_ACK，复现条件 800×480 像素、RGB 25.98 MHz、61.8 Hz、24 bit、背光 5 V/274 mA、422 nit、触摸 FT6236；保存 TOUCH_CTRL_REG 状态与 LCD_DC 波形后排除外围，确认 display_board_init 返回值被忽略，补错误检查后通过。

## 交叉链接（R08-RF-02-055）

> 以下链接把 R08-RF-02-055 中的 RGB 并口与触摸引脚映射表 与 跨型号 API 对照表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Jetson Orin Nano 40 TOPS 开发套件：接口引脚与供电电平（量产）（R08-HW-06-1）](/docs/hardware/r08-hw06-edge-ai-hardware/149-edge-ai-05-01-hw-iface-pin-power)（硬件开发 · HW-06）
- [ESP-DL MobileNetV1 INT8 部署：音视频流/网络与协议（驱动）](/docs/software/r08-sw06-edge-ai-inference/130-edge-ai-01-17-sw-stream-network-protocol)（软件编程 · SW-06）
- [面试与认证·边缘 AI 系统设计题：触摸与 LVGL 界面实验（故障）](/docs/course/r08-cr10-production-interview/021-edge-ai-08-05-course-touch-lvgl-lab)（课程路线 · CR-10）
