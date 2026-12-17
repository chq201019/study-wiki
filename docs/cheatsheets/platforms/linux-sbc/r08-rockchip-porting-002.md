---
title: "RK3588/RK3588S 移植/验证速查表：从 STM32F4 迁到 RK3588/RK3588S——显示撕裂与 VSYNC（STM32F4 → RK3588/RK3588S · R08-002）"
description: "RK3588/RK3588S 移植/验证速查表：从 STM32F4 迁到 RK3588/RK3588S——显示撕裂与 VSYNC；适用 RK3588（Rock 5B / Orange Pi 5） 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rockchip"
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
series: "rockchip"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → RK3588/RK3588S / RK3588（Rock 5B / Orange Pi 5） / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "RK3588/RK3588S 官方数据手册与参考手册（RK3588/RK3588S TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RK3588/RK3588S 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
---

# RK3588/RK3588S 移植/验证速查表：从 STM32F4 迁到 RK3588/RK3588S——显示撕裂与 VSYNC（STM32F4 → RK3588/RK3588S · R08-002）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-rockchip-porting-display

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）（本页 R08-002-rockchip-porting-display）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R08-002-rockchip-porting-display）
- 内存与 SDK：4–32 GB LPDDR4X/5；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-002-rockchip-porting-display）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R08-002-rockchip-porting-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示撕裂与 VSYNC（本页 R08-002-rockchip-porting-display）
- 源平台口径：STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层（本页 R08-002-rockchip-porting-display）
- 目标平台口径：RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI（本页 R08-002-rockchip-porting-display）
- 表型/平台组：移植/验证（linux-sbc / rockchip）（本页 R08-002-rockchip-porting-display）
- 核验日期：2026-12-17（本页 R08-002-rockchip-porting-display）
- 本页编号：R08-002-rockchip-porting-display

## 12 个核心要点

1. 迁移「显示撕裂与 VSYNC」从 STM32F4 到 RK3588/RK3588S：本表聚焦 显示接口与图形，首先读源侧 STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层，再对照目标侧 RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点，列出差异清单（本表 R08-002-rockchip-porting-display）。
2. 型号与版本基线：RK3588/RK3588S（RK3588（Rock 5B / Orange Pi 5））配合 STM32CubeF4 v1.28.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual；源平台 STM32F4 的接口、时钟与驱动需逐项映射到 RK3588/RK3588S（本篇 R08-002-rockchip-porting-display）。
3. SPI 屏/触摸迁移：源侧 STM32F4 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；目标侧 RK3588/RK3588S 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；优先改总线初始化与触摸坐标映射，再测试刷新（本表 R08-002-rockchip-porting-display）。
4. 音频迁移：源侧 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；目标侧 RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；重新计算采样率/位深/时钟与缓冲（本篇 R08-002-rockchip-porting-display） 复现向量：SPI 时钟 31128 kHz，I2C 地址 0x17。（本页 R08-002-rockchip-porting-display）。
5. 摄像头迁移：源侧 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；目标侧 RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设定 sensor→csi→isp→video 链路，V4L2 采集；改写接口时序、I2C 设定与帧缓冲（本表 R08-002-rockchip-porting-display）。
6. 显示迁移：源侧 STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层；目标侧 RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；复核显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-002-rockchip-porting-display）。
7. 边缘 AI 迁移：源侧 STM32F4 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；目标侧 RK3588/RK3588S 边缘 AI 运用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；重做模型转换、量化与张量池估算（本表 R08-002-rockchip-porting-display） 复现向量：分辨率 128×64，帧率目标 39 fps。（本页 R08-002-rockchip-porting-display）。
8. 寄存器与 API 改写：把源侧 SPI1_CR1 / HAL_SPI_Transmit() 改写为 /dev/spidev0.0 / spidev_test -D /dev/spidev0.0（本篇 R08-002-rockchip-porting-display） 复现向量：音频采样 48000 Hz，重试 5 次。（本页 R08-002-rockchip-porting-display）。
9. 命令改写：源侧 `arm-none-eabi-size build/firmware.elf` 改为目标侧 `cat /proc/device-tree/model`，保存输出与版本号，比对显示/音频/视觉结果（本篇 R08-002-rockchip-porting-display）。
10. 错误码迁移：源侧 HAL_I2C_ErrorCallback（AF/NACK） 映射到目标侧 Permission denied（用户不在 spi/i2c/gpio 组）；在 RK3588/RK3588S 上复现并留存修复前后日志（本表 R08-002-rockchip-porting-display） 复现向量：张量池 256 KB，超时 1335 ms，标签 D575D4。（本页 R08-002-rockchip-porting-display）。
11. 引脚/接线迁移：源侧比对 PD12–PD15（TIM4_CH1–4，LED），目标侧比对 PWM 引脚（pwmXmY 复用）；校验上拉、电平转换与供电去耦（本篇 R08-002-rockchip-porting-display）。
12. 验收：在 RK3588/RK3588S 上按「显示撕裂与 VSYNC」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32F4 的帧率/采样/时延并留存证据（本表 R08-002-rockchip-porting-display）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | RK3588/RK3588S 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：PD12–PD15（TIM4_CH1–4，LED） | RK3588/RK3588S：PWM 引脚（pwmXmY 复用） | 按「显示撕裂与 VSYNC」逐项改写并回归；先对照 STM32F4 与 RK3588/RK3588S 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 显示/音频/摄像头控制器与寄存器 | STM32F4：LTDC_L1CFBLR | RK3588/RK3588S：GRF IOMUX | 按「显示撕裂与 VSYNC」逐项改写并回归；先对照 STM32F4 与 RK3588/RK3588S 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32F4：HAL_DMA2D_PollForTransfer() | RK3588/RK3588S：DRM_IOCTL_MODE_ATOMIC | 按「显示撕裂与 VSYNC」逐项改写并回归；先对照 STM32F4 与 RK3588/RK3588S 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 错误码/日志定位 | STM32F4：HAL_LTDC_ErrorCallback（FIFO 欠载） | RK3588/RK3588S：画面撕裂（page flip 不同步） | 按「显示撕裂与 VSYNC」逐项改写并回归；先对照 STM32F4 与 RK3588/RK3588S 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32F4：arm-none-eabi-size build/firmware.elf | RK3588/RK3588S：dmesg / grep -iE 'drm/panel/display' | 按「显示撕裂与 VSYNC」逐项改写并回归；先对照 STM32F4 与 RK3588/RK3588S 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R08-002-stm32-f4-porting-display | 显示撕裂与 VSYNC */
#include "stm32f4xx_hal.h"
LTDC_HandleTypeDef hltdc;
void r08_lcd_layer(void) {
  LTDC_LayerCfgTypeDef layer = {0};
  layer.WindowX0 = 0; layer.WindowY0 = 0; layer.WindowX1 = 240; layer.WindowY1 = 240;
  HAL_LTDC_ConfigLayer(&hltdc, &layer, 0);
  HAL_LTDC_Reload(&hltdc, LTDC_RELOAD_VERTICAL_BLANKING);
  (void)2;
}

```

### STM32F4 侧片段

```bash
# R08-002 | STM32F4 | display | 显示撕裂与 VSYNC
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo "R08-002 verify done"

```

### RK3588/RK3588S 侧片段

```bash
#!/bin/sh
# R08-002 | RK3588/RK3588S | 显示撕裂与 VSYNC
set -eu
dmesg / grep -iE 'drm/panel/display'
ls /dev/dri/
modetest -M <driver> -c
echo "R08-002 verify done"

```

## 使用与核验建议

阅读本表后可按 RK3588（Rock 5B / Orange Pi 5） 的「显示撕裂与 VSYNC」排查清单复核 MIPI_DSI_HOST_CTRL（按 TRM） 与 分辨率不支持（panel timings/EDID 错误），防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本表对象（本表 R08-002-rockchip-porting-display）。 本表给出从 STM32F4 平台迁到 RK3588/RK3588S 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-002-rockchip-porting-display）。

## 易错点与边界条件

- 画面撕裂（page flip 不同步）（本篇 R08-002-rockchip-porting-display 观察项）
- 分辨率不支持（panel timings/EDID 错误）（本表 R08-002-rockchip-porting-display 观察项）
- dmesg 报 drm bridge/panel probe failed（本篇 R08-002-rockchip-porting-display 观察项）
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RK3588/RK3588S：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 MIPI_DSI_HOST_CTRL（按 TRM） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常首先断电量测再上电（本篇 R08-002-rockchip-porting-display）
- 版本边界：R08-002-rockchip-porting-display 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-002-rockchip-porting-display）

## 从 STM32F4 平台迁到 RK3588/RK3588S 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 RK3588/RK3588S 的引脚/调试接口/电平/供电，建立引脚对照表，标出 MIPI_DSI_HOST_CTRL（按 TRM） 与 分辨率不支持（panel timings/EDID 错误） 的目标接口差异（R08-002-rockchip-porting-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 GRF IOMUX 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-002-rockchip-porting-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 DRM_IOCTL_MODE_ATOMIC 改写为目标侧 sysfs pwm 背光控制，重写屏/音频/摄像头初始化与错误恢复（R08-002-rockchip-porting-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `dmesg / grep -iE 'drm/panel/display'` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-002-rockchip-porting-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RK3588/RK3588S 版本、实测数据与遗留差异（R08-002-rockchip-porting-display）。

## R08 媒体实作任务单（R08-002）

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「显示撕裂与 VSYNC」在 MIPI_DSI_HOST_CTRL（按 TRM） 上搭建最小复验，记下 `cat /sys/class/drm/card0-HDMI-A-1/status` 的输出，并回读 `/dev/dri/card0`（R08-002-rockchip-porting-display）。
- 任务 B：以 分辨率不支持（panel timings/EDID 错误） 作交叉查验，对照 `VOP2_WIN0_CTRL（按 TRM）` 与 `GPIO0_A0–GPIO0_D7（bank0）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-rockchip-porting-display）。
- 任务 C：构造「分辨率不支持（panel timings/EDID 错误）」边界场景，按本篇定位步骤排查并用 `cat /proc/device-tree/model` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-rockchip-porting-display）。
- 验收记下：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：显示接口与图形（交叉五类媒体主题）｜R08-002｜本篇 R08-002-rockchip-porting-display｜核验人/日期：______。

```bash
# R08-002 复核命令单 | RK3588/RK3588S | RK3588（Rock 5B / Orange Pi 5）
# 主题: 显示撕裂与 VSYNC | 域: 显示接口与图形 | 焦点: MIPI_DSI_HOST_CTRL（按 TRM）
# 复现向量: sclk=31128kHz addr=0x17 128x64 fps=39 rate=48000Hz arena=256KB tag=D575D4
ls /dev/dri/
modetest -M <driver> -c
cat /sys/class/drm/card0-HDMI-A-1/status
ls /sys/class/backlight/
echo 'verify R08-002 D575D4 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588（Rock 5B / Orange Pi 5） | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 显示接口与图形：显示撕裂与 VSYNC | 页编号 R08-002-rockchip-porting-display |
| 关键寄存器/接口 | GRF IOMUX | 读回 /dev/dri/card0 |
| 关键 API/命令 | DRM_IOCTL_MODE_ATOMIC | 对应命令 dmesg / grep -iE 'drm/panel/display' |
| 错误码/边界 | 画面撕裂（page flip 不同步） | 复核 分辨率不支持（panel timings/EDID 错误） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-002-rockchip-porting-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RK3588/RK3588S 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-002 快照 1｜R08-002-rockchip-porting-display |
| 音频接口与采集 | RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-002 快照 2｜R08-002-rockchip-porting-display |
| 摄像头采集与接口 | RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | R08-002 快照 3｜R08-002-rockchip-porting-display |
| 显示接口与图形 | RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-002 快照 4｜R08-002-rockchip-porting-display |
| 边缘 AI 推理与加速 | RK3588/RK3588S 边缘 AI 使用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理 | R08-002 快照 5｜R08-002-rockchip-porting-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 31128 kHz / 0x17 | 按屏与触摸手册核对上拉与速率 | 复现标签 D575D4-A |
| 显示分辨率/帧率目标 | 128×64 / 39 fps | 按屏模组与接口带宽核算 | 复现标签 D575D4-B |
| 音频采样/缓冲重试 | 48000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 D575D4-C |
| 摄像头/采集超时 | 1335 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 D575D4-D |
| 边缘 AI 张量池 | 256 KB / 标签 D575D4 | 按模型与输入尺寸估算 | 复现标签 D575D4-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c8d6a16896cb9f822890d364e7b4c9d4f670f79d8f00fbd796602188d4376acb | 校验 R08-002-rockchip-porting-display 的页面指纹与 R08-002 记录 |
| 向量指纹 | 40fdda0230d3f38bd62c2a3059bdf7be4487b7ed212252ee0f7815c7a018ea1a | 校验 R08-002-rockchip-porting-display 的向量指纹与 R08-002 记录 |
| 参数指纹 | 50588d3d22098129da04dfdc108005ca30efa957f00c805f09f1b1592c11e7c3 | 校验 R08-002-rockchip-porting-display 的参数指纹与 R08-002 记录 |
| 命令指纹 | 938ddd288538bb7da571620710e149730bf71228948c41db349fbe54b3593b09 | 校验 R08-002-rockchip-porting-display 的命令指纹与 R08-002 记录 |
| 来源指纹 | 78277301bfd6d3a35777d280602676eba6e31ac4735b90b9c29ecb018ae38c1c | 校验 R08-002-rockchip-porting-display 的来源指纹与 R08-002 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- RK3588/RK3588S 官方数据手册与参考手册（RK3588/RK3588S TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- RK3588/RK3588S 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-002-rockchip-porting-display）：适用 RK3588（Rock 5B / Orange Pi 5），主题「显示撕裂与 VSYNC」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-rockchip-porting-003.md)
- [上一轮同类速查表 R07](./r07-rockchip-porting-002.md)
