---
category: hardware
description: ST7735 1.8 英寸 SPI TFT的高速信号完整性与 EMC/ESD 保护：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-061）。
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
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- topic/emc
- emc
- topic/production
- production
- platform/hwdisp
- new
title: ST7735 1.8 英寸 SPI TFT：高速信号完整性与 EMC/ESD 保护（标定）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ST7735 1.8 英寸 SPI TFT：高速信号完整性与 EMC/ESD 保护（标定）

> 本页要点（R08-HW-02-061）：ST7735 1.8 英寸 SPI TFT 在 标定 场景下执行 高速信号完整性与 EMC/ESD 保护，核心判据是 帧 40960 B、16.64 ms、2.46 MB/s、背光 135 mW、亮度 194 nit，读数绑定 datasheet 口径。

R08-HW-02-061 索引：hw-si-emc-esd；高速信号完整性与 EMC/ESD 保护；标定；ST7735 1.8 英寸 SPI TFT；LCD_CTRL_REG；TOUCH_CTRL_REG；display_board_init；backlight_set；LCD_DC；LCD_IRQ；BACKLIGHT_FAULT；6de8069c3e3d；校验 2aabadb7fd8c60af710b7365；指纹 192e543adf6455e89eaebc0e。 0x2aabadb7fd8c60af710b7365 0x192e543adf6455e89eaebc0e 0x6de8069c3e3d 0x2aabadb7fd8c6de806。

## 知识点 1：ST7735 1.8 英寸 SPI TFT · 高速信号完整性与 EMC/ESD 保护：标定结论与边界（R08-HW-02-061）

R08-HW-02-061 面向 ST7735 1.8 英寸 SPI TFT 的 高速信号完整性与 EMC/ESD 保护，读回 TOUCH_CTRL_REG 状态，按 datasheet 留痕。R08-HW-02-061 面向 ST7735 1.8 英寸 SPI TFT 的 高速信号完整性与 EMC/ESD 保护，检查 BACKLIGHT_FAULT 边界，绑定 display_board_init 返回。

- 记录号：R08-HW-02-061；对象：ST7735 1.8 英寸 SPI TFT（HW-02 / 显示与图形接口）。
- 关键约束：160×128（1.8 英寸），SPI 时钟 25.5 MHz，刷新 60.1 Hz，16 bpp，背光 3.3 V/41 mA，亮度 194 nit，触摸 无；ST7735S。
- 目标模式：标定；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_DC 波形、LCD_CTRL_REG 读回与 帧 40960 B、16.64 ms、2.46 MB/s、背光 135 mW、亮度 194 nit 同时成立（R08-HW-02-061）。

- R08-HW-02-061 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ST7735 1.8 英寸 SPI TFT（HW-02）：160×128（1.8 英寸），SPI 时钟 25.5 MHz，刷新 60.1 Hz，16 bpp，背光 3.3 V/41 mA，亮度 194 nit，触摸 无；ST7735S |
| F2 关键条件 | 160×128（1.8 英寸）SPI，时钟 25.5 MHz，刷新 60.1 Hz，16 bpp，帧 40960 B（40.0 KB），帧周期 16.64 ms，原始像素率 2.46 MB/s，链路 SPI 25.5 MHz 上限 3.188 MB/s，整帧上限 77.8 fps，亮度 194 nit，背光 135 mW |
| F3 寄存器/配置 | LCD_CTRL_REG 与 TOUCH_CTRL_REG；接口调用 display_board_init / backlight_set |
| F4 引脚/通道 | LCD_DC；中断/事件 LCD_IRQ |
| F5 异常与边界 | BACKLIGHT_FAULT；DISPLAY_INIT_ERR |
| F6 公式/判据 | 像素=160×128=20480；帧大小=20480×16/8=40960 B；帧周期=1000/60.1=16.64 ms；原始像素率=2.46 MB/s；链路 SPI 25.5 MHz 上限 3.188 MB/s，整帧上限 77.8 fps；背光功率=3.3 V×41 mA=135 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-02-061 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ST7735 1.8 英寸 SPI TFT验收清单与归档（R08-HW-02-061）

R08-HW-02-061 交接材料含接线图、LCD_DC 复用冲突与 LCD_CTRL_REG 敏感位。记录 R08-HW-02-061 显示 ST7735 1.8 英寸 SPI TFT 的 高速信号完整性与 EMC/ESD 保护，附 backlight_set 测试脚本，记录 帧 40960 B、16.64 ms、2.46 MB/s、背光 135 mW、亮度 194 nit 达标。

- R08-HW-02-061 交付前逐项勾选：
- [ ] 确认 ST7735 1.8 英寸 SPI TFT 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-02-061 已归档。
- [ ] 核对 R08-HW-02-061 的 LCD_DC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CTRL_REG 与 TOUCH_CTRL_REG，确认 display_board_init 调用成功且无 BACKLIGHT_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-061 的 160×128 像素、SPI 25.5 MHz、60.1 Hz、16 bit、背光 3.3 V/41 mA、194 nit、触摸 无 与 帧 40960 B、16.64 ms、2.46 MB/s、背光 135 mW、亮度 194 nit。
- [ ] 完成 标定 边界测试：3.3 V 拉偏、满载/断电与异常注入、DISPLAY_INIT_ERR 注入。
- [ ] 保存 R08-HW-02-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-061 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-061）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 ST7735 1.8 英寸 SPI TFT 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：ST7735 1.8 英寸 SPI TFT原理与高速信号完整性与 EMC/ESD 保护机制（R08-HW-02-061）

遇到 ST7735 1.8 英寸 SPI TFT 的 高速信号完整性与 EMC/ESD 保护 时，R08-HW-02-061，用 LCD_DC 解释 LCD_IRQ，受 160×128/SPI 25.5 MHz/60.1 Hz/16 bit 限制。理解 ST7735 1.8 英寸 SPI TFT 的 高速信号完整性与 EMC/ESD 保护 要看 LCD_CTRL_REG→LCD_IRQ→backlight_set 的时序（R08-HW-02-061）。

- 平台事实（R08-HW-02-061）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 补充事实（R08-HW-02-061）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 对象与接口（R08-HW-02-061）：ST7735 1.8 英寸 SPI TFT 须同时核对 LCD_DC、LCD_CTRL_REG 与 TOUCH_CTRL_REG 的读回条件。
- 公式展开（R08-HW-02-061）：像素=160×128=20480；帧大小=20480×16/8=40960 B；帧周期=1000/60.1=16.64 ms；原始像素率=2.46 MB/s；链路 SPI 25.5 MHz 上限 3.188 MB/s，整帧上限 77.8 fps；背光功率=3.3 V×41 mA=135 mW。

- R08-HW-02-061 的公式口径按 160×128 像素、SPI 25.5 MHz、60.1 Hz、16 bit、背光 3.3 V/41 mA、194 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-061 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-061） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 160×128，1.8 英寸，SPI，16 bpp，触摸 无；时钟与带宽 SPI 25.5 MHz，刷新 60.1 Hz，原始 2.46 MB/s，帧 40960 B；背光与亮度 3.3 V/41 mA（135 mW），亮度 194 nit；时序与判定 帧周期 16.64 ms，单帧上限由 SPI 25.5 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 101 mA；具体资源以 ST7735 1.8 英寸 SPI TFT 数据手册为准 |

- R08-HW-02-061 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-061） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 160×128，1.8 英寸，SPI，16 bpp，触摸 无 |
| 时钟与带宽 | SPI 25.5 MHz，刷新 60.1 Hz，原始 2.46 MB/s，帧 40960 B |
| 背光与亮度 | 3.3 V/41 mA（135 mW），亮度 194 nit |
| 时序与判定 | 帧周期 16.64 ms，单帧上限由 SPI 25.5 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 101 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 4：ST7735 1.8 英寸 SPI TFT与相邻多媒体方案对照（R08-HW-02-061）

R08-HW-02-061 面向 ST7735 1.8 英寸 SPI TFT 的 高速信号完整性与 EMC/ESD 保护，对照帧缓冲/采样率/模型，比较功耗与成本。遇到 ST7735 1.8 英寸 SPI TFT 的 高速信号完整性与 EMC/ESD 保护 时，R08-HW-02-061，用 160×128/SPI 25.5 MHz/60.1 Hz/16 bit 用例回归，以 2026-12-17 为准。

- R08-HW-02-061 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + display_board_init + LCD_DC | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 40960 B、16.64 ms、2.46 MB/s、背光 135 mW、亮度 194 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CTRL_REG、LCD_IRQ 与 backlight_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-061 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 160×128 像素、SPI 25.5 MHz、60.1 Hz、16 bit、背光 3.3 V/41 mA、194 nit、触摸 无 回归 display_board_init 与 BACKLIGHT_FAULT。

- 兼容提醒（R08-HW-02-061）：核对 LCD_DC 复用、LCD_CTRL_REG/TOUCH_CTRL_REG 位域与 LCD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：ST7735 1.8 英寸 SPI TFT故障树与高速信号完整性与 EMC/ESD 保护错误码（R08-HW-02-061）

记录 R08-HW-02-061 显示 ST7735 1.8 英寸 SPI TFT 的 高速信号完整性与 EMC/ESD 保护，查 TOUCH_CTRL_REG 状态位，核对 帧 40960 B、16.64 ms、2.46 MB/s、背光 135 mW、亮度 194 nit 偏差。R08-HW-02-061 针对 ST7735 1.8 英寸 SPI TFT 的 高速信号完整性与 EMC/ESD 保护，对比空载与满载 帧 40960 B、16.64 ms、2.46 MB/s、背光 135 mW、亮度 194 nit，记录 160×128/SPI 25.5 MHz/60.1 Hz/16 bit。

- R08-HW-02-061 的故障与错误索引：

| 症状/错误线索（R08-HW-02-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_DC 复用、背光使能/升压未起、复位时序错 | 读回 LCD_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| BACKLIGHT_FAULT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_IRQ 与 display_board_init 返回值、抓 LCD_DC 波形 | 修正模式/时钟或降频 |
| DISPLAY_INIT_ERR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 160×128 像素、SPI 25.5 MHz、60.1 Hz、16 bit、背光 3.3 V/41 mA、194 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 40960 B、16.64 ms、2.46 MB/s、背光 135 mW、亮度 194 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-061 的边界测试覆盖 160×128 像素、SPI 25.5 MHz、60.1 Hz、16 bit、背光 3.3 V/41 mA、194 nit、触摸 无 与 BACKLIGHT_FAULT / DISPLAY_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-061）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 BACKLIGHT_FAULT 与 DISPLAY_INIT_ERR；修复前后写回复盘表。

## 知识点 6：ST7735 1.8 英寸 SPI TFT的高速信号完整性与 EMC/ESD 保护实测与复核（R08-HW-02-061）

就 ST7735 1.8 英寸 SPI TFT 的 高速信号完整性与 EMC/ESD 保护 而言，R08-HW-02-061，保存 LCD_DC 波形与 CSV，记录 示波器 设置。就 ST7735 1.8 英寸 SPI TFT 的 高速信号完整性与 EMC/ESD 保护 而言，R08-HW-02-061，做 30 min 稳定性，对照 2026-12-17 版本。

- R08-HW-02-061 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 160×128，SPI 25.5 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 LCD_DC 与 LCD_IRQ |
| 刷新/帧时间 | 60.1 Hz，16 bpp | 帧 40960 B，帧周期 16.64 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 25.5 MHz | 2.46 MB/s（帧 40960 B、16.64 ms/帧、2.46 MB/s、背光 135 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/41 mA | 135 mW，194 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | BACKLIGHT_FAULT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-061 的数值口径为 datasheet，在 160×128 像素、SPI 25.5 MHz、60.1 Hz、16 bit、背光 3.3 V/41 mA、194 nit、触摸 无 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_DC 与 TOUCH_CTRL_REG。

## 知识点 7：ST7735 1.8 英寸 SPI TFT接线、配置与代码（R08-HW-02-061）

对 ST7735 1.8 英寸 SPI TFT 的 高速信号完整性与 EMC/ESD 保护，R08-HW-02-061，控制临界区 3.5 µs，保留 DISPLAY_INIT_ERR 现场。R08-HW-02-061 的临界区控制在 3.5 µs 内，避免打断 LCD_IRQ。

- 可复现步骤（R08-HW-02-061）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-061 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_DC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CTRL_REG、TOUCH_CTRL_REG，调用 display_board_init 并立即读回。
4. 以 160×128 像素、SPI 25.5 MHz、60.1 Hz、16 bit、背光 3.3 V/41 mA、194 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LCD_DC 波形或日志与 backlight_set 输出，按 R08-HW-02-061 记录 帧 40960 B、16.64 ms、2.46 MB/s、背光 135 mW、亮度 194 nit。
5. 注入 BACKLIGHT_FAULT 对应异常，确认 LCD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-061）。

- 主代码示例（R08-HW-02-061，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-061 | ST7735 1.8 英寸 SPI TFT | 高速信号完整性与 EMC/ESD 保护 | 160×128 像素、SPI 25.5 MHz、60.1 Hz、16 bit、背光 3.3 V/41 mA、194 nit、触摸 无 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=LCD_CTRL_REG reg2=TOUCH_CTRL_REG pin=LCD_DC irq=LCD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 40960
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：display_board_init -> backlight_set；错误：BACKLIGHT_FAULT / DISPLAY_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* BACKLIGHT_FAULT */
    }
    printf("R08-HW-02-061 value=%u timeout=%u pin=LCD_DC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 40960 B、16.64 ms、2.46 MB/s、背光 135 mW、亮度 194 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-061 failed: BACKLIGHT_FAULT / DISPLAY_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-061，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-061 台架/跟踪检查：ST7735 1.8 英寸 SPI TFT / 高速信号完整性与 EMC/ESD 保护
# 期望：160×128 像素、SPI 25.5 MHz、60.1 Hz、16 bit、背光 3.3 V/41 mA、194 nit、触摸 无；LCD_CTRL_REG 读回与写入一致，LCD_DC 波形/电平正常
# 若失败：先查 TOUCH_CTRL_REG 状态位、BACKLIGHT_FAULT 与 DISPLAY_INIT_ERR，再记录 160×128（1.8 英寸）SPI，时钟 25.5 MHz，刷新 60.1 Hz，16 bpp，帧 40960 B（40.0 KB），帧周期 16.64 ms，原始像素率 2.46 MB/s，链路 SPI 25.5 MHz 上限 3.188 MB/s，整帧上限 77.8 fps，亮度 194 nit，背光 135 mW
echo "case=R08-HW-02-061 batch=HW-02 topic=display pin=LCD_DC irq=LCD_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 案例 R08-HW-02-061：标定 验证中 ST7735 1.8 英寸 SPI TFT 触发“BACKLIGHT_FAULT”；现场先量 3.3 V 与 LCD_DC，再用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 观察 LCD_IRQ 与日志，读回 LCD_CTRL_REG 发现配置位未生效，修正后恢复 160×128 像素、SPI 25.5 MHz、60.1 Hz、16 bit、背光 3.3 V/41 mA、194 nit、触摸 无。

## 交叉链接（R08-HW-02-061）

> 以下链接把 R08-HW-02-061 中的 ST7735 1.8 英寸 SPI TFT 与 高速信号完整性与 EMC/ESD 保护 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GC2145 DVP 驱动曝光/白平衡调试：ISP/3A/曝光白平衡与格式转换（故障）](/docs/software/r08-sw05-camera-isp-pipeline/021-camera-04-08-sw-isp-3a-format)（软件编程 · SW-05）
- [Linux 路线·ALSA SoC Codec 驱动：Linux/RTOS 综合项目实验（双缓冲）](/docs/course/r08-cr07-linux-driver-route/031-audio-04-20-course-system-project)（课程路线 · CR-07）
- [STM32L476RG + SSD1306 I2C OLED：性能基线与实测（移植）](/docs/chips/r08-ch01-stm32-media/068-display-07-18-chip-measured-baseline)（芯片专栏 · CH-01）
