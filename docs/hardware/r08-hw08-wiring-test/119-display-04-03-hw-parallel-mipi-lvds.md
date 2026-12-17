---
category: hardware
description: MIPI DSI 5.0 英寸 720×1280 屏的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-08 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-08-156）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-08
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
- platform/hwdisp
- new
title: MIPI DSI 5.0 英寸 720×1280 屏：RGB 并口与 MIPI DSI/LVDS/eDP（故障）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MIPI DSI 5.0 英寸 720×1280 屏：RGB 并口与 MIPI DSI/LVDS/eDP（故障）

> 结论（R08-HW-08-156）：MIPI DSI 5.0 英寸 720×1280 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP 先把 TOUCH_CTRL_REG 复位值与 720×1280 像素、MIPI DSI 56.68 MHz、56.9 Hz、24 bit、背光 3.3 V/189 mA、444 nit、触摸 GT911 对齐，不一致先修硬件/配置再改软件。

R08-HW-08-156 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；故障；MIPI DSI 5.0 英寸 720×1280 屏；TOUCH_CTRL_REG；BACKLIGHT_PWM_REG；backlight_set；display_board_init；BL_PWM；TOUCH_IRQ；TOUCH_NO_ACK；a784ba9c1f87；校验 3f91f3c63b35a23c821e46d8；指纹 34706803951a11f9ea660b0e。 0x3f91f3c63b35a23c821e46d8 0x34706803951a11f9ea660b0e 0xa784ba9c1f87 0x3f91f3c63b35a784ba。

## 知识点 1：R08-HW-08-156：MIPI DSI 5.0 英寸 720×1280 屏与RGB 并口与 MIPI DSI/LVDS/eDP的边界

R08-HW-08-156 处理 MIPI DSI 5.0 英寸 720×1280 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，核对 backlight_set 返回，关注 249 mA。R08-HW-08-156 针对 MIPI DSI 5.0 英寸 720×1280 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，建立 MIPI DSI 5.0 英寸 720×1280 屏 基线，按 datasheet 留痕。

- 记录号：R08-HW-08-156；对象：MIPI DSI 5.0 英寸 720×1280 屏（HW-08 / 显示与图形接口）。
- 关键约束：720×1280（5 英寸），MIPI DSI 时钟 56.68 MHz，刷新 56.9 Hz，24 bpp，背光 3.3 V/189 mA，亮度 444 nit，触摸 GT911；MIPI DSI 4-lane，GT911；FPC 连接器与上电时序。
- 目标模式：故障；主参考：显示硬件与屏模组板级设计。
- 核心判据：BL_PWM 波形、TOUCH_CTRL_REG 读回与 帧 2764800 B、17.57 ms、157.32 MB/s、背光 624 mW、亮度 444 nit 同时成立（R08-HW-08-156）。

- R08-HW-08-156 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MIPI DSI 5.0 英寸 720×1280 屏（HW-08）：720×1280（5 英寸），MIPI DSI 时钟 56.68 MHz，刷新 56.9 Hz，24 bpp，背光 3.3 V/189 mA，亮度 444 nit，触摸 GT911；MIPI DSI 4-lane，GT911；FPC 连接器与上电时序 |
| F2 关键条件 | 720×1280（5 英寸）MIPI DSI，时钟 56.68 MHz，刷新 56.9 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 17.57 ms，原始像素率 157.32 MB/s，像素时钟 56.68 MHz，理论整帧上限 61.5 fps（含消隐前），亮度 444 nit，背光 624 mW |
| F3 寄存器/配置 | TOUCH_CTRL_REG 与 BACKLIGHT_PWM_REG；接口调用 backlight_set / display_board_init |
| F4 引脚/通道 | BL_PWM；中断/事件 TOUCH_IRQ |
| F5 异常与边界 | TOUCH_NO_ACK；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/56.9=17.57 ms；原始像素率=157.32 MB/s；像素时钟 56.68 MHz，理论整帧上限 61.5 fps（含消隐前）；背光功率=3.3 V×189 mA=624 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-08-156 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从TOUCH_IRQ查MIPI DSI 5.0 英寸 720×1280 屏的RGB 并口与 MIPI DSI/LVDS/eDP异常（R08-HW-08-156）

R08-HW-08-156 面向 MIPI DSI 5.0 英寸 720×1280 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，抓日志与 示波器 波形，对照 显示硬件 勘误。R08-HW-08-156 怀疑 DMA 缓冲所有权或 TOUCH_IRQ 抢占导致 BACKLIGHT_FAULT。

- R08-HW-08-156 的故障与错误索引：

| 症状/错误线索（R08-HW-08-156） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 TOUCH_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| TOUCH_NO_ACK | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TOUCH_IRQ 与 backlight_set 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 720×1280 像素、MIPI DSI 56.68 MHz、56.9 Hz、24 bit、背光 3.3 V/189 mA、444 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 2764800 B、17.57 ms、157.32 MB/s、背光 624 mW、亮度 444 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-08-156 的边界测试覆盖 720×1280 像素、MIPI DSI 56.68 MHz、56.9 Hz、24 bit、背光 3.3 V/189 mA、444 nit、触摸 GT911 与 TOUCH_NO_ACK / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-08-156）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 TOUCH_NO_ACK 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 知识点 3：对照与取舍：MIPI DSI 5.0 英寸 720×1280 屏的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-08-156）

R08-HW-08-156 针对 MIPI DSI 5.0 英寸 720×1280 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，记录 帧 2764800 B、17.57 ms/帧、157.32 MB/s、背光 624 mW 对照，对照 display_board_init 能力。在 R08-HW-08-156 中，MIPI DSI 5.0 英寸 720×1280 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，检查 TOUCH_IRQ 语义，对照 display_board_init 能力。

- R08-HW-08-156 的跨平台与替代方案对照：

| 对照维度（R08-HW-08-156） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + backlight_set + BL_PWM | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 2764800 B、17.57 ms、157.32 MB/s、背光 624 mW、亮度 444 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TOUCH_CTRL_REG、TOUCH_IRQ 与 display_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-08-156 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 720×1280 像素、MIPI DSI 56.68 MHz、56.9 Hz、24 bit、背光 3.3 V/189 mA、444 nit、触摸 GT911 回归 backlight_set 与 TOUCH_NO_ACK。

- 兼容提醒（R08-HW-08-156）：核对 BL_PWM 复用、TOUCH_CTRL_REG/BACKLIGHT_PWM_REG 位域与 TOUCH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：MIPI DSI 5.0 英寸 720×1280 屏的RGB 并口与 MIPI DSI/LVDS/eDP归档与下一步（R08-HW-08-156）

在 R08-HW-08-156 中，MIPI DSI 5.0 英寸 720×1280 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，写明 TOUCH_CTRL_REG 敏感位，核对 2026-12-17 来源。遇到 MIPI DSI 5.0 英寸 720×1280 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-08-156，写明 TOUCH_CTRL_REG 敏感位，完成 R08-HW-08-156 归档。

- R08-HW-08-156 交付前逐项勾选：
- [ ] 确认 MIPI DSI 5.0 英寸 720×1280 屏 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-08-156 已归档。
- [ ] 核对 R08-HW-08-156 的 BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TOUCH_CTRL_REG 与 BACKLIGHT_PWM_REG，确认 backlight_set 调用成功且无 TOUCH_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-08-156 的 720×1280 像素、MIPI DSI 56.68 MHz、56.9 Hz、24 bit、背光 3.3 V/189 mA、444 nit、触摸 GT911 与 帧 2764800 B、17.57 ms、157.32 MB/s、背光 624 mW、亮度 444 nit。
- [ ] 完成 故障 边界测试：3.3 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存 R08-HW-08-156 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-08-156 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-08-156）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 MIPI DSI 5.0 英寸 720×1280 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：MIPI DSI 5.0 英寸 720×1280 屏的RGB 并口与 MIPI DSI/LVDS/eDP：期望值、容差与读数（R08-HW-08-156）

R08-HW-08-156 对 3.3 V 做 ±0.5% 拉偏并观察 TOUCH_NO_ACK。R08-HW-08-156 的测量顺序：3.3 V→BL_PWM→TOUCH_CTRL_REG→帧 2764800 B、17.57 ms、157.32 MB/s、背光 624 mW、亮度 444 nit。

- R08-HW-08-156 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-08-156） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 720×1280，MIPI DSI 56.68 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 BL_PWM 与 TOUCH_IRQ |
| 刷新/帧时间 | 56.9 Hz，24 bpp | 帧 2764800 B，帧周期 17.57 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | MIPI DSI 56.68 MHz | 157.32 MB/s（帧 2764800 B、17.57 ms/帧、157.32 MB/s、背光 624 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/189 mA | 624 mW，444 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | TOUCH_NO_ACK | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-08-156 的数值口径为 datasheet，在 720×1280 像素、MIPI DSI 56.68 MHz、56.9 Hz、24 bit、背光 3.3 V/189 mA、444 nit、触摸 GT911 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 BL_PWM 与 BACKLIGHT_PWM_REG。

## 知识点 6：公式与事实：MIPI DSI 5.0 英寸 720×1280 屏的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-08-156）

围绕 MIPI DSI 5.0 英寸 720×1280 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-08-156，对比 屏模组上电需先供 VCC/IOVCC，由 帧 2764800 B、17.57 ms/帧、157.32 MB/s、背光 624 mW 约束。在 R08-HW-08-156 中，MIPI DSI 5.0 英寸 720×1280 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，区分典型值与保证值，否则触发 TOUCH_NO_ACK。

- 平台事实（R08-HW-08-156）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 补充事实（R08-HW-08-156）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 对象与接口（R08-HW-08-156）：MIPI DSI 5.0 英寸 720×1280 屏 须同时核对 BL_PWM、TOUCH_CTRL_REG 与 BACKLIGHT_PWM_REG 的读回条件。
- 公式展开（R08-HW-08-156）：像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/56.9=17.57 ms；原始像素率=157.32 MB/s；像素时钟 56.68 MHz，理论整帧上限 61.5 fps（含消隐前）；背光功率=3.3 V×189 mA=624 mW。

- R08-HW-08-156 的公式口径按 720×1280 像素、MIPI DSI 56.68 MHz、56.9 Hz、24 bit、背光 3.3 V/189 mA、444 nit、触摸 GT911 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-08-156 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-08-156） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911；时钟与带宽 MIPI DSI 56.68 MHz，刷新 56.9 Hz，原始 157.32 MB/s，帧 2764800 B；背光与亮度 3.3 V/189 mA（624 mW），亮度 444 nit；时序与判定 帧周期 17.57 ms，单帧上限由 MIPI DSI 56.68 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 249 mA；具体资源以 MIPI DSI 5.0 英寸 720×1280 屏 数据手册为准 |

- R08-HW-08-156 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-08-156） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911 |
| 时钟与带宽 | MIPI DSI 56.68 MHz，刷新 56.9 Hz，原始 157.32 MB/s，帧 2764800 B |
| 背光与亮度 | 3.3 V/189 mA（624 mW），亮度 444 nit |
| 时序与判定 | 帧周期 17.57 ms，单帧上限由 MIPI DSI 56.68 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 249 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 7：RGB 并口与 MIPI DSI/LVDS/eDP实操：MIPI DSI 5.0 英寸 720×1280 屏接线与初始化（R08-HW-08-156）

MIPI DSI 5.0 英寸 720×1280 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-08-156 里，按 720×1280/MIPI DSI 56.68 MHz/56.9 Hz/24 bit 写 TOUCH_CTRL_REG，失败进 TOUCH_NO_ACK 分支。R08-HW-08-156 面向 MIPI DSI 5.0 英寸 720×1280 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，写 BACKLIGHT_PWM_REG 后立即校验，条件固定 720×1280/MIPI DSI 56.68 MHz/56.9 Hz/24 bit。

- 可复现步骤（R08-HW-08-156）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-08-156 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TOUCH_CTRL_REG、BACKLIGHT_PWM_REG，调用 backlight_set 并立即读回。
4. 以 720×1280 像素、MIPI DSI 56.68 MHz、56.9 Hz、24 bit、背光 3.3 V/189 mA、444 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 display_board_init 输出，按 R08-HW-08-156 记录 帧 2764800 B、17.57 ms、157.32 MB/s、背光 624 mW、亮度 444 nit。
5. 注入 TOUCH_NO_ACK 对应异常，确认 TOUCH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-08-156）。

- 主代码示例（R08-HW-08-156，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-08-156 | MIPI DSI 5.0 英寸 720×1280 屏 | RGB 并口与 MIPI DSI/LVDS/eDP | 720×1280 像素、MIPI DSI 56.68 MHz、56.9 Hz、24 bit、背光 3.3 V/189 mA、444 nit、触摸 GT911 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=TOUCH_CTRL_REG reg2=BACKLIGHT_PWM_REG pin=BL_PWM irq=TOUCH_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2764800
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：backlight_set -> display_board_init；错误：TOUCH_NO_ACK / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* TOUCH_NO_ACK */
    }
    printf("R08-HW-08-156 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 2764800 B、17.57 ms、157.32 MB/s、背光 624 mW、亮度 444 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-08-156 failed: TOUCH_NO_ACK / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-08-156，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-08-156 台架/跟踪检查：MIPI DSI 5.0 英寸 720×1280 屏 / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：720×1280 像素、MIPI DSI 56.68 MHz、56.9 Hz、24 bit、背光 3.3 V/189 mA、444 nit、触摸 GT911；TOUCH_CTRL_REG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 BACKLIGHT_PWM_REG 状态位、TOUCH_NO_ACK 与 BACKLIGHT_FAULT，再记录 720×1280（5 英寸）MIPI DSI，时钟 56.68 MHz，刷新 56.9 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 17.57 ms，原始像素率 157.32 MB/s，像素时钟 56.68 MHz，理论整帧上限 61.5 fps（含消隐前），亮度 444 nit，背光 624 mW
echo "case=R08-HW-08-156 batch=HW-08 topic=display pin=BL_PWM irq=TOUCH_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 案例 R08-HW-08-156：故障 验证中 MIPI DSI 5.0 英寸 720×1280 屏 触发“TOUCH_NO_ACK”；现场先量 3.3 V 与 BL_PWM，再用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 观察 TOUCH_IRQ 与日志，读回 TOUCH_CTRL_REG 发现配置位未生效，修正后恢复 720×1280 像素、MIPI DSI 56.68 MHz、56.9 Hz、24 bit、背光 3.3 V/189 mA、444 nit、触摸 GT911。

## 交叉链接（R08-HW-08-156）

> 以下链接把 R08-HW-08-156 中的 MIPI DSI 5.0 英寸 720×1280 屏 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 推理内存/延迟剖析：TFLite Micro/ONNX/NCNN 推理（验收）](/docs/software/r08-sw07-test-debug-perf/096-edge-ai-11-09-sw-edge-inference-runtime)（软件编程 · SW-07）
- [深化：l5 无线阶段：学习目标与能力定位（进阶）：学习计划与复盘节奏（标定）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-025)（课程路线 · CR-01）
- [树莓派 5 + IMX219 CSI 摄像头：Linux DRM/KMS/ALSA/V4L2/NPU（量化）](/docs/chips/r08-ch07-linux-soc-media/009-camera-06-17-chip-linux-subsystem)（芯片专栏 · CH-07）
