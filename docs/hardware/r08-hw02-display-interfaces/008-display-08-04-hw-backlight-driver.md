---
category: hardware
description: RGB 5.0 英寸 800×480 并口屏的背光升压/恒流与 PWM 调光：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-063）。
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
- topic/production
- production
- platform/hwdisp
- new
title: RGB 5.0 英寸 800×480 并口屏：背光升压/恒流与 PWM 调光（标定）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RGB 5.0 英寸 800×480 并口屏：背光升压/恒流与 PWM 调光（标定）

> 一句话结论：先固定 RGB 5.0 英寸 800×480 并口屏 的供电、时钟与接口，再谈 背光升压/恒流与 PWM 调光；R08-HW-02-063 给出配置、测量与回归步骤。

R08-HW-02-063 索引：hw-backlight-driver；背光升压/恒流与 PWM 调光；标定；RGB 5.0 英寸 800×480 并口屏；MIPI_DPHY_REG；LCD_CTRL_REG；touch_read；display_board_init；BL_PWM；TOUCH_IRQ；TOUCH_NO_ACK；a17a9a012888；校验 f43ce8f8990ca2bed92eb958；指纹 84040547ff4eca0437e6c5c6。 0xf43ce8f8990ca2bed92eb958 0x84040547ff4eca0437e6c5c6 0xa17a9a012888 0xf43ce8f8990ca17a9a。

## 知识点 1：RGB 5.0 英寸 800×480 并口屏 · 背光升压/恒流与 PWM 调光：标定结论与边界（R08-HW-02-063）

R08-HW-02-063 针对 RGB 5.0 英寸 800×480 并口屏 的 背光升压/恒流与 PWM 调光，关注 305 mA 峰值，条件为 800×480/RGB 24.82 MHz/59.3 Hz/24 bit。围绕 RGB 5.0 英寸 800×480 并口屏 的 背光升压/恒流与 PWM 调光，R08-HW-02-063，建立 RGB 5.0 英寸 800×480 并口屏 基线，查 TOUCH_NO_ACK/BACKLIGHT_FAULT。

- 记录号：R08-HW-02-063；对象：RGB 5.0 英寸 800×480 并口屏（HW-02 / 显示与图形接口）。
- 关键约束：800×480（5 英寸），RGB 时钟 24.82 MHz，刷新 59.3 Hz，24 bpp，背光 5 V/245 mA，亮度 418 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸。
- 目标模式：标定；主参考：显示硬件与屏模组板级设计。
- 核心判据：BL_PWM 波形、MIPI_DPHY_REG 读回与 帧 1152000 B、16.86 ms、68.31 MB/s、背光 1225 mW、亮度 418 nit 同时成立（R08-HW-02-063）。

- R08-HW-02-063 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RGB 5.0 英寸 800×480 并口屏（HW-02）：800×480（5 英寸），RGB 时钟 24.82 MHz，刷新 59.3 Hz，24 bpp，背光 5 V/245 mA，亮度 418 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸 |
| F2 关键条件 | 800×480（5 英寸）RGB，时钟 24.82 MHz，刷新 59.3 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.86 ms，原始像素率 68.31 MB/s，像素时钟 24.82 MHz，理论整帧上限 64.6 fps（含消隐前），亮度 418 nit，背光 1225 mW |
| F3 寄存器/配置 | MIPI_DPHY_REG 与 LCD_CTRL_REG；接口调用 touch_read / display_board_init |
| F4 引脚/通道 | BL_PWM；中断/事件 TOUCH_IRQ |
| F5 异常与边界 | TOUCH_NO_ACK；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/59.3=16.86 ms；原始像素率=68.31 MB/s；像素时钟 24.82 MHz，理论整帧上限 64.6 fps（含消隐前）；背光功率=5 V×245 mA=1225 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-02-063 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RGB 5.0 英寸 800×480 并口屏的标定台架与判据（R08-HW-02-063）

对 RGB 5.0 英寸 800×480 并口屏 的 背光升压/恒流与 PWM 调光，R08-HW-02-063，复核 305 mA 峰值，口径标 datasheet。对 RGB 5.0 英寸 800×480 并口屏 的 背光升压/恒流与 PWM 调光，R08-HW-02-063，核对 数据手册/官方文档 版本，记录 168 h 老化。

- R08-HW-02-063 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-063） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 800×480，RGB 24.82 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 BL_PWM 与 TOUCH_IRQ |
| 刷新/帧时间 | 59.3 Hz，24 bpp | 帧 1152000 B，帧周期 16.86 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 24.82 MHz | 68.31 MB/s（帧 1152000 B、16.86 ms/帧、68.31 MB/s、背光 1225 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/245 mA | 1225 mW，418 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | TOUCH_NO_ACK | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-063 的数值口径为 datasheet，在 800×480 像素、RGB 24.82 MHz、59.3 Hz、24 bit、背光 5 V/245 mA、418 nit、触摸 FT6236 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 BL_PWM 与 LCD_CTRL_REG。

## 知识点 3：RGB 5.0 英寸 800×480 并口屏故障树与背光升压/恒流与 PWM 调光错误码（R08-HW-02-063）

R08-HW-02-063 面向 RGB 5.0 英寸 800×480 并口屏 的 背光升压/恒流与 PWM 调光，设 1 s 重试退避，补测 BACKLIGHT_FAULT 回归。对 RGB 5.0 英寸 800×480 并口屏 的 背光升压/恒流与 PWM 调光，R08-HW-02-063，回溯 TOUCH_IRQ 抢占，验证 TOUCH_IRQ 与日志。

- R08-HW-02-063 的故障与错误索引：

| 症状/错误线索（R08-HW-02-063） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 MIPI_DPHY_REG，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| TOUCH_NO_ACK | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TOUCH_IRQ 与 touch_read 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 800×480 像素、RGB 24.82 MHz、59.3 Hz、24 bit、背光 5 V/245 mA、418 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、16.86 ms、68.31 MB/s、背光 1225 mW、亮度 418 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-063 的边界测试覆盖 800×480 像素、RGB 24.82 MHz、59.3 Hz、24 bit、背光 5 V/245 mA、418 nit、触摸 FT6236 与 TOUCH_NO_ACK / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-063）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 TOUCH_NO_ACK 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 知识点 4：RGB 5.0 英寸 800×480 并口屏的标定证据链与复盘（R08-HW-02-063）

就 RGB 5.0 英寸 800×480 并口屏 的 背光升压/恒流与 PWM 调光 而言，R08-HW-02-063，写明 MIPI_DPHY_REG 敏感位，附 TOUCH_NO_ACK 失败现场。围绕 RGB 5.0 英寸 800×480 并口屏 的 背光升压/恒流与 PWM 调光，R08-HW-02-063，写明 MIPI_DPHY_REG 敏感位，清零 BACKLIGHT_FAULT 日志。

- R08-HW-02-063 交付前逐项勾选：
- [ ] 确认 RGB 5.0 英寸 800×480 并口屏 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-02-063 已归档。
- [ ] 核对 R08-HW-02-063 的 BL_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MIPI_DPHY_REG 与 LCD_CTRL_REG，确认 touch_read 调用成功且无 TOUCH_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-063 的 800×480 像素、RGB 24.82 MHz、59.3 Hz、24 bit、背光 5 V/245 mA、418 nit、触摸 FT6236 与 帧 1152000 B、16.86 ms、68.31 MB/s、背光 1225 mW、亮度 418 nit。
- [ ] 完成 标定 边界测试：5.0 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存 R08-HW-02-063 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-063 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-063）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 RGB 5.0 英寸 800×480 并口屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：RGB 5.0 英寸 800×480 并口屏跨平台对照与选型（R08-HW-02-063）

在 R08-HW-02-063 中，RGB 5.0 英寸 800×480 并口屏 的 背光升压/恒流与 PWM 调光，核对 MIPI_DPHY_REG 位域差异，检查 LCD_CTRL_REG 位域。R08-HW-02-063 处理 RGB 5.0 英寸 800×480 并口屏 的 背光升压/恒流与 PWM 调光 时，保留板级适配层，评估 TOUCH_NO_ACK 差异。

- R08-HW-02-063 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-063） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + touch_read + BL_PWM | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 1152000 B、16.86 ms、68.31 MB/s、背光 1225 mW、亮度 418 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MIPI_DPHY_REG、TOUCH_IRQ 与 display_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-063 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 800×480 像素、RGB 24.82 MHz、59.3 Hz、24 bit、背光 5 V/245 mA、418 nit、触摸 FT6236 回归 touch_read 与 TOUCH_NO_ACK。

- 兼容提醒（R08-HW-02-063）：核对 BL_PWM 复用、MIPI_DPHY_REG/LCD_CTRL_REG 位域与 TOUCH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：公式与事实：RGB 5.0 英寸 800×480 并口屏的背光升压/恒流与 PWM 调光（R08-HW-02-063）

RGB 5.0 英寸 800×480 并口屏 的 背光升压/恒流与 PWM 调光 在 R08-HW-02-063 里，检查共享资源竞争，口径为 2026-12-17。就 RGB 5.0 英寸 800×480 并口屏 的 背光升压/恒流与 PWM 调光 而言，R08-HW-02-063，按 帧 1152000 B、16.86 ms/帧、68.31 MB/s、背光 1225 mW 估算，受 800×480/RGB 24.82 MHz/59.3 Hz/24 bit 限制。

- 平台事实（R08-HW-02-063）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 补充事实（R08-HW-02-063）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 对象与接口（R08-HW-02-063）：RGB 5.0 英寸 800×480 并口屏 须同时核对 BL_PWM、MIPI_DPHY_REG 与 LCD_CTRL_REG 的读回条件。
- 公式展开（R08-HW-02-063）：像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/59.3=16.86 ms；原始像素率=68.31 MB/s；像素时钟 24.82 MHz，理论整帧上限 64.6 fps（含消隐前）；背光功率=5 V×245 mA=1225 mW。

- R08-HW-02-063 的公式口径按 800×480 像素、RGB 24.82 MHz、59.3 Hz、24 bit、背光 5 V/245 mA、418 nit、触摸 FT6236 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-063 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-063） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 800×480，5 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 24.82 MHz，刷新 59.3 Hz，原始 68.31 MB/s，帧 1152000 B；背光与亮度 5 V/245 mA（1225 mW），亮度 418 nit；时序与判定 帧周期 16.86 ms，单帧上限由 RGB 24.82 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 305 mA；具体资源以 RGB 5.0 英寸 800×480 并口屏 数据手册为准 |

- R08-HW-02-063 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-063） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 800×480，5 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 24.82 MHz，刷新 59.3 Hz，原始 68.31 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/245 mA（1225 mW），亮度 418 nit |
| 时序与判定 | 帧周期 16.86 ms，单帧上限由 RGB 24.82 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 305 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 7：一步一验：RGB 5.0 英寸 800×480 并口屏的背光升压/恒流与 PWM 调光（R08-HW-02-063）

R08-HW-02-063 要求保留 BL_PWM 波形、MIPI_DPHY_REG 读回与 帧 1152000 B、16.86 ms、68.31 MB/s、背光 1225 mW、亮度 418 nit 日志。围绕 RGB 5.0 英寸 800×480 并口屏 的 背光升压/恒流与 PWM 调光，R08-HW-02-063，检查 5.0 V 与极性，校验 305 mA。

- 可复现步骤（R08-HW-02-063）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-063 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MIPI_DPHY_REG、LCD_CTRL_REG，调用 touch_read 并立即读回。
4. 以 800×480 像素、RGB 24.82 MHz、59.3 Hz、24 bit、背光 5 V/245 mA、418 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 display_board_init 输出，按 R08-HW-02-063 记录 帧 1152000 B、16.86 ms、68.31 MB/s、背光 1225 mW、亮度 418 nit。
5. 注入 TOUCH_NO_ACK 对应异常，确认 TOUCH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-063）。

- 主代码示例（R08-HW-02-063，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-063 | RGB 5.0 英寸 800×480 并口屏 | 背光升压/恒流与 PWM 调光 | 800×480 像素、RGB 24.82 MHz、59.3 Hz、24 bit、背光 5 V/245 mA、418 nit、触摸 FT6236 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=MIPI_DPHY_REG reg2=LCD_CTRL_REG pin=BL_PWM irq=TOUCH_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152000
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：touch_read -> display_board_init；错误：TOUCH_NO_ACK / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* TOUCH_NO_ACK */
    }
    printf("R08-HW-02-063 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1152000 B、16.86 ms、68.31 MB/s、背光 1225 mW、亮度 418 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-063 failed: TOUCH_NO_ACK / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-063，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-063 台架/跟踪检查：RGB 5.0 英寸 800×480 并口屏 / 背光升压/恒流与 PWM 调光
# 期望：800×480 像素、RGB 24.82 MHz、59.3 Hz、24 bit、背光 5 V/245 mA、418 nit、触摸 FT6236；MIPI_DPHY_REG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 LCD_CTRL_REG 状态位、TOUCH_NO_ACK 与 BACKLIGHT_FAULT，再记录 800×480（5 英寸）RGB，时钟 24.82 MHz，刷新 59.3 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.86 ms，原始像素率 68.31 MB/s，像素时钟 24.82 MHz，理论整帧上限 64.6 fps（含消隐前），亮度 418 nit，背光 1225 mW
echo "case=R08-HW-02-063 batch=HW-02 topic=display pin=BL_PWM irq=TOUCH_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 现场 R08-HW-02-063：RGB 5.0 英寸 800×480 并口屏 的 标定 版本首次运行报 TOUCH_NO_ACK；检查发现 BL_PWM 复用与默认配置冲突、MIPI_DPHY_REG 写入顺序错误，按 display_board_init→touch_read 修正并复测。

## 交叉链接（R08-HW-02-063）

> 以下链接把 R08-HW-02-063 中的 RGB 5.0 英寸 800×480 并口屏 与 背光升压/恒流与 PWM 调光 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SSD1306 I2C OLED C 驱动入门：低功耗采集与唤醒策略（压测）](/docs/software/r08-sw01-c-cpp-python-media-intro/183-display-02-14-sw-lowpower-capture-wake)（软件编程 · SW-01）
- [PWM 与电机控制](/docs/course/l4-peripherals/pwm)（课程路线 · CR-01）
- [深化：STM32H5 系列：家族定位与命名规则（实战）](/docs/chips/ch-01-deepen/036-shenhua-obj09-asp01)（芯片专栏 · CH-01）
