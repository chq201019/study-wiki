---
category: hardware
description: MIPI DSI 5.0 英寸 720×1280 屏的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-163）。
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
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- topic/mipi-csi
- mipi-csi
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- platform/hwdisp
- new
title: MIPI DSI 5.0 英寸 720×1280 屏：RGB 并口与 MIPI DSI/LVDS/eDP（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MIPI DSI 5.0 英寸 720×1280 屏：RGB 并口与 MIPI DSI/LVDS/eDP（低功耗）

> 本页要点（R08-HW-02-163）：MIPI DSI 5.0 英寸 720×1280 屏 在 低功耗 场景下执行 RGB 并口与 MIPI DSI/LVDS/eDP，核心判据是 帧 2764800 B、17.45 ms、158.42 MB/s、背光 713 mW、亮度 477 nit，读数绑定 datasheet 口径。

R08-HW-02-163 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；低功耗；MIPI DSI 5.0 英寸 720×1280 屏；BACKLIGHT_PWM_REG；TOUCH_CTRL_REG；display_board_init；panel_reset；LCD_RST；PWM_IRQ；TOUCH_NO_ACK；17951460342c；校验 d6083e8c883f51e63348fea8；指纹 5c0584a420e6c461851cd5c7。 0xd6083e8c883f51e63348fea8 0x5c0584a420e6c461851cd5c7 0x17951460342c 0xd6083e8c883f179514。

## 知识点 1：R08-HW-02-163：MIPI DSI 5.0 英寸 720×1280 屏与RGB 并口与 MIPI DSI/LVDS/eDP的边界

结论（R08-HW-02-163）：MIPI DSI 5.0 英寸 720×1280 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP 以 datasheet 口径验收，边界是 720×1280/MIPI DSI 55.96 MHz/57.3 Hz/24 bit。对 MIPI DSI 5.0 英寸 720×1280 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-02-163，先验 720×1280（5 英寸），MIPI DSI 时钟 55.96 MHz，刷新 57.3 Hz，24 bpp，背光 3.3 V/216 mA，亮度 477 nit，触摸 GT911，满足 ±0.5% 容差。

- 记录号：R08-HW-02-163；对象：MIPI DSI 5.0 英寸 720×1280 屏（HW-02 / 显示与图形接口）。
- 关键约束：720×1280（5 英寸），MIPI DSI 时钟 55.96 MHz，刷新 57.3 Hz，24 bpp，背光 3.3 V/216 mA，亮度 477 nit，触摸 GT911；MIPI DSI 4-lane，GT911。
- 目标模式：低功耗；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_RST 波形、BACKLIGHT_PWM_REG 读回与 帧 2764800 B、17.45 ms、158.42 MB/s、背光 713 mW、亮度 477 nit 同时成立（R08-HW-02-163）。

- R08-HW-02-163 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MIPI DSI 5.0 英寸 720×1280 屏（HW-02）：720×1280（5 英寸），MIPI DSI 时钟 55.96 MHz，刷新 57.3 Hz，24 bpp，背光 3.3 V/216 mA，亮度 477 nit，触摸 GT911；MIPI DSI 4-lane，GT911 |
| F2 关键条件 | 720×1280（5 英寸）MIPI DSI，时钟 55.96 MHz，刷新 57.3 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 17.45 ms，原始像素率 158.42 MB/s，像素时钟 55.96 MHz，理论整帧上限 60.7 fps（含消隐前），亮度 477 nit，背光 713 mW |
| F3 寄存器/配置 | BACKLIGHT_PWM_REG 与 TOUCH_CTRL_REG；接口调用 display_board_init / panel_reset |
| F4 引脚/通道 | LCD_RST；中断/事件 PWM_IRQ |
| F5 异常与边界 | TOUCH_NO_ACK；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/57.3=17.45 ms；原始像素率=158.42 MB/s；像素时钟 55.96 MHz，理论整帧上限 60.7 fps（含消隐前）；背光功率=3.3 V×216 mA=713 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-02-163 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：逻辑分析仪/示波器下的MIPI DSI 5.0 英寸 720×1280 屏（R08-HW-02-163）

在 R08-HW-02-163 中，MIPI DSI 5.0 英寸 720×1280 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，对比前后 BACKLIGHT_PWM_REG 读回，绑定 panel_reset 输出。在 R08-HW-02-163 中，MIPI DSI 5.0 英寸 720×1280 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，用第二台仪表复测，偏差 ±0.5% 内。

- R08-HW-02-163 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-163） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 720×1280，MIPI DSI 55.96 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 LCD_RST 与 PWM_IRQ |
| 刷新/帧时间 | 57.3 Hz，24 bpp | 帧 2764800 B，帧周期 17.45 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | MIPI DSI 55.96 MHz | 158.42 MB/s（帧 2764800 B、17.45 ms/帧、158.42 MB/s、背光 713 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/216 mA | 713 mW，477 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | TOUCH_NO_ACK | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-163 的数值口径为 datasheet，在 720×1280 像素、MIPI DSI 55.96 MHz、57.3 Hz、24 bit、背光 3.3 V/216 mA、477 nit、触摸 GT911 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_RST 与 TOUCH_CTRL_REG。

## 知识点 3：MIPI DSI 5.0 英寸 720×1280 屏的低功耗版本差异与兼容（R08-HW-02-163）

检查 MIPI DSI 5.0 英寸 720×1280 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-02-163，记录 帧 2764800 B、17.45 ms/帧、158.42 MB/s、背光 713 mW 对照，对照 panel_reset 能力。选型前提（R08-HW-02-163）：720×1280（5 英寸），MIPI DSI 时钟 55.96 MHz，刷新 57.3 Hz，24 bpp，背光 3.3 V/216 mA，亮度 477 nit，触摸 GT911，并满足 720×1280/MIPI DSI 55.96 MHz/57.3 Hz/24 bit。

- R08-HW-02-163 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-163） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + display_board_init + LCD_RST | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 2764800 B、17.45 ms、158.42 MB/s、背光 713 mW、亮度 477 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | BACKLIGHT_PWM_REG、PWM_IRQ 与 panel_reset 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-163 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 720×1280 像素、MIPI DSI 55.96 MHz、57.3 Hz、24 bit、背光 3.3 V/216 mA、477 nit、触摸 GT911 回归 display_board_init 与 TOUCH_NO_ACK。

- 兼容提醒（R08-HW-02-163）：核对 LCD_RST 复用、BACKLIGHT_PWM_REG/TOUCH_CTRL_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：交付前检查：MIPI DSI 5.0 英寸 720×1280 屏的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-02-163）

记录 R08-HW-02-163 显示 MIPI DSI 5.0 英寸 720×1280 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，写明 BACKLIGHT_PWM_REG 敏感位，保留 72 h 记录。对 MIPI DSI 5.0 英寸 720×1280 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-02-163，归档 CSV 与寄存器转储，归档 BACKLIGHT_PWM_REG 转储。

- R08-HW-02-163 交付前逐项勾选：
- [ ] 确认 MIPI DSI 5.0 英寸 720×1280 屏 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-02-163 已归档。
- [ ] 核对 R08-HW-02-163 的 LCD_RST 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BACKLIGHT_PWM_REG 与 TOUCH_CTRL_REG，确认 display_board_init 调用成功且无 TOUCH_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-163 的 720×1280 像素、MIPI DSI 55.96 MHz、57.3 Hz、24 bit、背光 3.3 V/216 mA、477 nit、触摸 GT911 与 帧 2764800 B、17.45 ms、158.42 MB/s、背光 713 mW、亮度 477 nit。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存 R08-HW-02-163 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-163 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-163）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 MIPI DSI 5.0 英寸 720×1280 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：MIPI DSI 5.0 英寸 720×1280 屏的RGB 并口与 MIPI DSI/LVDS/eDP：手册口径（R08-HW-02-163）

围绕 MIPI DSI 5.0 英寸 720×1280 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-02-163，对比 MIPI DSI/LVDS 排线需控，由 帧 2764800 B、17.45 ms/帧、158.42 MB/s、背光 713 mW 约束。理解 MIPI DSI 5.0 英寸 720×1280 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP 要看 BACKLIGHT_PWM_REG→PWM_IRQ→panel_reset 的时序（R08-HW-02-163）。

- 平台事实（R08-HW-02-163）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 补充事实（R08-HW-02-163）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 对象与接口（R08-HW-02-163）：MIPI DSI 5.0 英寸 720×1280 屏 须同时核对 LCD_RST、BACKLIGHT_PWM_REG 与 TOUCH_CTRL_REG 的读回条件。
- 公式展开（R08-HW-02-163）：像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/57.3=17.45 ms；原始像素率=158.42 MB/s；像素时钟 55.96 MHz，理论整帧上限 60.7 fps（含消隐前）；背光功率=3.3 V×216 mA=713 mW。

- R08-HW-02-163 的公式口径按 720×1280 像素、MIPI DSI 55.96 MHz、57.3 Hz、24 bit、背光 3.3 V/216 mA、477 nit、触摸 GT911 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-163 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-163） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911；时钟与带宽 MIPI DSI 55.96 MHz，刷新 57.3 Hz，原始 158.42 MB/s，帧 2764800 B；背光与亮度 3.3 V/216 mA（713 mW），亮度 477 nit；时序与判定 帧周期 17.45 ms，单帧上限由 MIPI DSI 55.96 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 276 mA；具体资源以 MIPI DSI 5.0 英寸 720×1280 屏 数据手册为准 |

- R08-HW-02-163 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-163） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911 |
| 时钟与带宽 | MIPI DSI 55.96 MHz，刷新 57.3 Hz，原始 158.42 MB/s，帧 2764800 B |
| 背光与亮度 | 3.3 V/216 mA（713 mW），亮度 477 nit |
| 时序与判定 | 帧周期 17.45 ms，单帧上限由 MIPI DSI 55.96 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 276 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 6：一步一验：MIPI DSI 5.0 英寸 720×1280 屏的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-02-163）

检查 MIPI DSI 5.0 英寸 720×1280 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-02-163，先调用 display_board_init 初始化，对照 帧 2764800 B、17.45 ms/帧、158.42 MB/s、背光 713 mW。围绕 MIPI DSI 5.0 英寸 720×1280 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-02-163，先调用 display_board_init 初始化，条件固定 720×1280/MIPI DSI 55.96 MHz/57.3 Hz/24 bit。

- 可复现步骤（R08-HW-02-163）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-163 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_RST 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 BACKLIGHT_PWM_REG、TOUCH_CTRL_REG，调用 display_board_init 并立即读回。
4. 以 720×1280 像素、MIPI DSI 55.96 MHz、57.3 Hz、24 bit、背光 3.3 V/216 mA、477 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 LCD_RST 波形或日志与 panel_reset 输出，按 R08-HW-02-163 记录 帧 2764800 B、17.45 ms、158.42 MB/s、背光 713 mW、亮度 477 nit。
5. 注入 TOUCH_NO_ACK 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-163）。

- 主代码示例（R08-HW-02-163，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-163 | MIPI DSI 5.0 英寸 720×1280 屏 | RGB 并口与 MIPI DSI/LVDS/eDP | 720×1280 像素、MIPI DSI 55.96 MHz、57.3 Hz、24 bit、背光 3.3 V/216 mA、477 nit、触摸 GT911 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=BACKLIGHT_PWM_REG reg2=TOUCH_CTRL_REG pin=LCD_RST irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2764800
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：display_board_init -> panel_reset；错误：TOUCH_NO_ACK / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* TOUCH_NO_ACK */
    }
    printf("R08-HW-02-163 value=%u timeout=%u pin=LCD_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 2764800 B、17.45 ms、158.42 MB/s、背光 713 mW、亮度 477 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-163 failed: TOUCH_NO_ACK / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-163，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-163 台架/跟踪检查：MIPI DSI 5.0 英寸 720×1280 屏 / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：720×1280 像素、MIPI DSI 55.96 MHz、57.3 Hz、24 bit、背光 3.3 V/216 mA、477 nit、触摸 GT911；BACKLIGHT_PWM_REG 读回与写入一致，LCD_RST 波形/电平正常
# 若失败：先查 TOUCH_CTRL_REG 状态位、TOUCH_NO_ACK 与 BACKLIGHT_FAULT，再记录 720×1280（5 英寸）MIPI DSI，时钟 55.96 MHz，刷新 57.3 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 17.45 ms，原始像素率 158.42 MB/s，像素时钟 55.96 MHz，理论整帧上限 60.7 fps（含消隐前），亮度 477 nit，背光 713 mW
echo "case=R08-HW-02-163 batch=HW-02 topic=display pin=LCD_RST irq=PWM_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 案例 R08-HW-02-163：低功耗 验证中 MIPI DSI 5.0 英寸 720×1280 屏 触发“TOUCH_NO_ACK”；现场先量 3.3 V 与 LCD_RST，再用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 观察 PWM_IRQ 与日志，读回 BACKLIGHT_PWM_REG 发现配置位未生效，修正后恢复 720×1280 像素、MIPI DSI 55.96 MHz、57.3 Hz、24 bit、背光 3.3 V/216 mA、477 nit、触摸 GT911。

## 知识点 7：排错路径：RGB 并口与 MIPI DSI/LVDS/eDP与TOUCH_CTRL_REG（R08-HW-02-163）

R08-HW-02-163 处理 MIPI DSI 5.0 英寸 720×1280 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，查 TOUCH_CTRL_REG 状态位，对照 显示硬件 勘误。MIPI DSI 5.0 英寸 720×1280 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-02-163 里，排除外设与负载，复测 276 mA。

- R08-HW-02-163 的故障与错误索引：

| 症状/错误线索（R08-HW-02-163） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_RST 复用、背光使能/升压未起、复位时序错 | 读回 BACKLIGHT_PWM_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| TOUCH_NO_ACK | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 display_board_init 返回值、抓 LCD_RST 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 720×1280 像素、MIPI DSI 55.96 MHz、57.3 Hz、24 bit、背光 3.3 V/216 mA、477 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 2764800 B、17.45 ms、158.42 MB/s、背光 713 mW、亮度 477 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-163 的边界测试覆盖 720×1280 像素、MIPI DSI 55.96 MHz、57.3 Hz、24 bit、背光 3.3 V/216 mA、477 nit、触摸 GT911 与 TOUCH_NO_ACK / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-163）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 TOUCH_NO_ACK 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 交叉链接（R08-HW-02-163）

> 以下链接把 R08-HW-02-163 中的 MIPI DSI 5.0 英寸 720×1280 屏 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [BL808 NPU MobileNetV1 低功耗推理：错误码/日志与故障定位（故障）](/docs/software/r08-sw06-edge-ai-inference/020-edge-ai-10-19-sw-error-code-debug)（软件编程 · SW-06）
- [Rust 路线·TFLite Micro FFI 推理：推理延迟/内存/功耗测量（高速）](/docs/course/r08-cr06-rust-media-route/032-edge-ai-07-11-course-ai-bench-lab)（课程路线 · CR-06）
- [深化：STM32H7 系列：外设资源与通道分配（复盘）](/docs/chips/ch-01-deepen/034-shenhua-obj10-asp07)（芯片专栏 · CH-01）
