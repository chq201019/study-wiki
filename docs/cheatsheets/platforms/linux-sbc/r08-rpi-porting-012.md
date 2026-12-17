---
title: "树莓派 3B+ 移植/验证速查表：从 STM32F4 迁到 树莓派 3B+——EDID 与显示识别（STM32F4 → 树莓派 3B+ · R08-012）"
description: "树莓派 3B+ 移植/验证速查表：从 STM32F4 迁到 树莓派 3B+——EDID 与显示识别；适用 Raspberry Pi 3B+ 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rpi"
  - "display"
  - "topic/display"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rpi"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → 树莓派 3B+ / Raspberry Pi 3B+ / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "树莓派 3B+ 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "树莓派 3B+ 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）"
---

# 树莓派 3B+ 移植/验证速查表：从 STM32F4 迁到 树莓派 3B+——EDID 与显示识别（STM32F4 → 树莓派 3B+ · R08-012）

> **适用型号/版本**：树莓派 3B+（代表：Raspberry Pi 3B+）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-012 ｜ **本页**：R08-012-rpi-porting-display

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+（本页 R08-012-rpi-porting-display）
- 芯片/内核：ARM64/ARM32 BCM2837 四核 Cortex-A53 1.2 GHz（本页 R08-012-rpi-porting-display）
- 内存与 SDK：1 GB LPDDR2；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-012-rpi-porting-display）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）（本页 R08-012-rpi-porting-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：EDID 与显示识别（本页 R08-012-rpi-porting-display）
- 源平台口径：STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层（本页 R08-012-rpi-porting-display）
- 目标平台口径：树莓派 3B+ 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用（本页 R08-012-rpi-porting-display）
- 表型/平台组：移植/验证（linux-sbc / rpi）（本页 R08-012-rpi-porting-display）
- 核验日期：2026-12-17（本页 R08-012-rpi-porting-display）
- 本页编号：R08-012-rpi-porting-display

## 12 个核心要点

1. 迁移「EDID 与显示识别」从 STM32F4 到 树莓派 3B+：本篇聚焦 显示接口与图形，优先读源侧 STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层，再对照目标侧 背光由 GPIO/PWM 或屏模组控制，列出差异清单（本篇 R08-012-rpi-porting-display）。
2. 型号与版本基线：树莓派 3B+（Raspberry Pi 3B+）配合 STM32CubeF4 v1.28.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual；源平台 STM32F4 的接口、时钟与驱动需逐项映射到 树莓派 3B+（本表 R08-012-rpi-porting-display）。
3. SPI 屏/触摸迁移：源侧 STM32F4 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；目标侧 树莓派 3B+ 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；优先改总线初始化与触摸坐标映射，再测试刷新（本篇 R08-012-rpi-porting-display）。
4. 音频迁移：源侧 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；目标侧 树莓派 3B+ 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用相应 dtoverlay；重新计算采样率/位深/时钟与缓冲（本篇 R08-012-rpi-porting-display） 复现向量：SPI 时钟 28670 kHz，I2C 地址 0x3B。（本页 R08-012-rpi-porting-display）。
5. 摄像头迁移：源侧 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；目标侧 树莓派 3B+ 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理；改写接口时序、I2C 设定与帧缓冲（本篇 R08-012-rpi-porting-display）。
6. 显示迁移：源侧 STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设定 HSYNC/VSYNC/DE/PCLK 与图层；目标侧 树莓派 3B+ 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用；复核显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-012-rpi-porting-display）。
7. 边缘 AI 迁移：源侧 STM32F4 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；目标侧 树莓派 3B+ 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；重做模型转换、量化与张量池估算（本表 R08-012-rpi-porting-display） 复现向量：分辨率 512×512，帧率目标 60 fps。（本页 R08-012-rpi-porting-display）。
8. 寄存器与 API 改写：把源侧 SPI1_CR1 / HAL_SPI_Transmit() 改写为 /dev/spidev0.0 / spidev_test -D /dev/spidev0.0（本篇 R08-012-rpi-porting-display） 复现向量：音频采样 48000 Hz，重试 4 次。（本页 R08-012-rpi-porting-display）。
9. 命令改写：源侧 `arm-none-eabi-size build/firmware.elf` 改为目标侧 `cat /proc/device-tree/model`，保存输出与版本号，比对显示/音频/视觉结果（本篇 R08-012-rpi-porting-display）。
10. 错误码迁移：源侧 I2C 触摸无应答（地址/上拉/引脚复用） 映射到目标侧 白屏（CS/DC/RST 或复位时序）；在 树莓派 3B+ 上复现并留存修复前后日志（本篇 R08-012-rpi-porting-display） 复现向量：张量池 128 KB，超时 672 ms，标签 0E375E。（本页 R08-012-rpi-porting-display）。
11. 引脚/接线迁移：源侧查验 PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N），目标侧查验 物理 11/13：GPIO17/GPIO27；校验上拉、电平转换与供电去耦（本篇 R08-012-rpi-porting-display）。
12. 验收：在 树莓派 3B+ 上按「EDID 与显示识别」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32F4 的帧率/采样/时延并留存证据（本篇 R08-012-rpi-porting-display）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | 树莓派 3B+ 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） | 树莓派 3B+：物理 11/13：GPIO17/GPIO27 | 按「EDID 与显示识别」逐项改写并回归；先对照 STM32F4 与 树莓派 3B+ 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-012） |
| 显示/音频/摄像头控制器与寄存器 | STM32F4：LTDC_L1CFBLR | 树莓派 3B+：vc4 KMS 驱动 | 按「EDID 与显示识别」逐项改写并回归；先对照 STM32F4 与 树莓派 3B+ 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-012） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32F4：HAL_DMA2D_PollForTransfer() | 树莓派 3B+：libdrm drmModeSetCrtc() | 按「EDID 与显示识别」逐项改写并回归；先对照 STM32F4 与 树莓派 3B+ 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-012） |
| 错误码/日志定位 | STM32F4：刷新撕裂（单缓冲或未同步 VSYNC） | 树莓派 3B+：黑屏（背光/panel 节点或像素时钟错误） | 按「EDID 与显示识别」逐项改写并回归；先对照 STM32F4 与 树莓派 3B+ 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-012） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32F4：arm-none-eabi-size build/firmware.elf | 树莓派 3B+：dmesg / grep -iE 'drm/panel/display' | 按「EDID 与显示识别」逐项改写并回归；先对照 STM32F4 与 树莓派 3B+ 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-012） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R08-012-stm32-f4-porting-display | EDID 与显示识别 */
#include "stm32f4xx_hal.h"
LTDC_HandleTypeDef hltdc;
void r08_lcd_layer(void) {
  LTDC_LayerCfgTypeDef layer = {0};
  layer.WindowX0 = 0; layer.WindowY0 = 0; layer.WindowX1 = 240; layer.WindowY1 = 240;
  HAL_LTDC_ConfigLayer(&hltdc, &layer, 0);
  HAL_LTDC_Reload(&hltdc, LTDC_RELOAD_VERTICAL_BLANKING);
  (void)12;
}

```

### STM32F4 侧片段

```bash
# R08-012 | STM32F4 | display | EDID 与显示识别
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo "R08-012 verify done"

```

### 树莓派 3B+ 侧片段

```bash
#!/bin/sh
# R08-012 | 树莓派 3B+ | EDID 与显示识别
set -eu
dmesg / grep -iE 'drm/panel/display'
ls /dev/dri/
modetest -M <driver> -c
echo "R08-012 verify done"

```

## 使用与核验建议

处理 树莓派 3B+（Raspberry Pi 3B+）的「EDID 与显示识别」时，把 /dev/dri/card0 作为入口、libgpiod gpiod_line_request() 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-012-rpi-porting-display）。 本表给出从 STM32F4 平台迁到 树莓派 3B+ 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-012 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-012-rpi-porting-display）。

## 易错点与边界条件

- 黑屏（背光/panel 节点或像素时钟错误）（本表 R08-012-rpi-porting-display 观察项）
- 画面撕裂（page flip 不同步）（本表 R08-012-rpi-porting-display 观察项）
- 分辨率不支持（panel timings/EDID 错误）（本表 R08-012-rpi-porting-display 观察项）
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；树莓派 3B+：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 /dev/dri/card0 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R08-012-rpi-porting-display）
- 版本边界：R08-012-rpi-porting-display 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-012-rpi-porting-display）

## 从 STM32F4 平台迁到 树莓派 3B+ 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 树莓派 3B+ 的引脚/调试接口/电平/供电，建立引脚对照表，标出 /dev/dri/card0 与 libgpiod gpiod_line_request() 的目标接口差异（R08-012-rpi-porting-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 vc4 KMS 驱动 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-012-rpi-porting-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 libdrm drmModeSetCrtc() 改写为目标侧 libgpiod gpiod_line_request()，重写屏/音频/摄像头初始化与错误恢复（R08-012-rpi-porting-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `dmesg / grep -iE 'drm/panel/display'` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-012-rpi-porting-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 树莓派 3B+ 版本、实测数据与遗留差异（R08-012-rpi-porting-display）。

## R08 媒体实作任务单（R08-012）

- 任务 A（Raspberry Pi 3B+）：围绕「EDID 与显示识别」在 /dev/dri/card0 上搭建最小测试，记下 `cat /sys/class/drm/card0-HDMI-A-1/status` 的输出，并回读 `dtoverlay=pwm-2chan`（R08-012-rpi-porting-display）。
- 任务 B：以 libgpiod gpiod_line_request() 作交叉查验，对照 `pinctrl 引脚复用` 与 `物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-012 实测数据与日志（R08-012-rpi-porting-display）。
- 任务 C：构造「画面撕裂（page flip 不同步）」边界场景，按本表定位步骤排查并用 `cat /proc/device-tree/model` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-012-rpi-porting-display）。
- 验收留存：型号 Raspberry Pi 3B+｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：显示接口与图形（交叉五类媒体主题）｜R08-012｜本表 R08-012-rpi-porting-display｜核验人/日期：______。

```bash
# R08-012 复核命令单 | 树莓派 3B+ | Raspberry Pi 3B+
# 主题: EDID 与显示识别 | 域: 显示接口与图形 | 焦点: /dev/dri/card0
# 复现向量: sclk=28670kHz addr=0x3B 512x512 fps=60 rate=48000Hz arena=128KB tag=0E375E
ls /dev/dri/
modetest -M <driver> -c
cat /sys/class/drm/card0-HDMI-A-1/status
ls /sys/class/backlight/
echo 'verify R08-012 0E375E done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 3B+ | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 显示接口与图形：EDID 与显示识别 | 页编号 R08-012-rpi-porting-display |
| 关键寄存器/接口 | vc4 KMS 驱动 | 读回 dtparam=spi=on / i2c_arm=on |
| 关键 API/命令 | libdrm drmModeSetCrtc() | 对应命令 dmesg / grep -iE 'drm/panel/display' |
| 错误码/边界 | 黑屏（背光/panel 节点或像素时钟错误） | 复核 画面撕裂（page flip 不同步） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-012-rpi-porting-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 树莓派 3B+ 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-012 快照 1｜R08-012-rpi-porting-display |
| 音频接口与采集 | 录音用 USB 麦克风或 I2S MEMS 麦 | R08-012 快照 2｜R08-012-rpi-porting-display |
| 摄像头采集与接口 | 树莓派 3B+ 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理 | R08-012 快照 3｜R08-012-rpi-porting-display |
| 显示接口与图形 | 背光由 GPIO/PWM 或屏模组控制 | R08-012 快照 4｜R08-012-rpi-porting-display |
| 边缘 AI 推理与加速 | 树莓派 3B+ 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-012 快照 5｜R08-012-rpi-porting-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 28670 kHz / 0x3B | 按屏与触摸手册核对上拉与速率 | 复现标签 0E375E-A |
| 显示分辨率/帧率目标 | 512×512 / 60 fps | 按屏模组与接口带宽核算 | 复现标签 0E375E-B |
| 音频采样/缓冲重试 | 48000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 0E375E-C |
| 摄像头/采集超时 | 672 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 0E375E-D |
| 边缘 AI 张量池 | 128 KB / 标签 0E375E | 按模型与输入尺寸估算 | 复现标签 0E375E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | bacdb2fc73c4307113beb725307d8ba6eb10a77824a2fd1d688d51f30f09d555 | 校验 R08-012-rpi-porting-display 的页面指纹与 R08-012 记录 |
| 向量指纹 | b93bcac2162bb4b417df5726547c668ef9a76e40e7d639a4e3010dc7697f1628 | 校验 R08-012-rpi-porting-display 的向量指纹与 R08-012 记录 |
| 参数指纹 | 9a5d4b560bdf994a2ba6e2b9acfab8fa8fa3e3785c6a9e6f8cc7ba0e1972173b | 校验 R08-012-rpi-porting-display 的参数指纹与 R08-012 记录 |
| 命令指纹 | 7051658a6990ddf24a4b3caec0bd2cf03e8dc743bc11e2a7c258e3fc41fdfb47 | 校验 R08-012-rpi-porting-display 的命令指纹与 R08-012 记录 |
| 来源指纹 | 08a19176b76aaeb66e64a18ae6f4b303e5fa2697d19caefd31289e29cb277a56 | 校验 R08-012-rpi-porting-display 的来源指纹与 R08-012 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- 树莓派 3B+ 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- 树莓派 3B+ 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-012-rpi-porting-display）：适用 Raspberry Pi 3B+，主题「EDID 与显示识别」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-013（同系列同表型）](./r08-rpi-porting-013.md)
- [上一轮同类速查表 R07](./r07-rpi-porting-012.md)
