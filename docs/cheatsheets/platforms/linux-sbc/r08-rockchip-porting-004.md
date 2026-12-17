---
title: "RK3568 移植/验证速查表：从 STM32F4 迁到 RK3568——低功耗显示刷新策略（STM32F4 → RK3568 · R08-004）"
description: "RK3568 移植/验证速查表：从 STM32F4 迁到 RK3568——低功耗显示刷新策略；适用 RK3568 EVB 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rockchip"
  - "spi-lcd"
  - "topic/spi-lcd"
  - "round/r08"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rockchip"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → RK3568 / RK3568 EVB / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
---

# RK3568 移植/验证速查表：从 STM32F4 迁到 RK3568——低功耗显示刷新策略（STM32F4 → RK3568 · R08-004）

> **适用型号/版本**：RK3568（代表：RK3568 EVB）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-rockchip-porting-spi-lcd

## 适用范围与版本

- 适用型号：RK3568 EVB（本页 R08-004-rockchip-porting-spi-lcd）
- 芯片/内核：ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R08-004-rockchip-porting-spi-lcd）
- 内存与 SDK：1–8 GB LPDDR4/4X；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-004-rockchip-porting-spi-lcd）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R08-004-rockchip-porting-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：低功耗显示刷新策略（本页 R08-004-rockchip-porting-spi-lcd）
- 源平台口径：STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-004-rockchip-porting-spi-lcd）
- 目标平台口径：RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线（本页 R08-004-rockchip-porting-spi-lcd）
- 表型/平台组：移植/验证（linux-sbc / rockchip）（本页 R08-004-rockchip-porting-spi-lcd）
- 核验日期：2026-12-17（本页 R08-004-rockchip-porting-spi-lcd）
- 本页编号：R08-004-rockchip-porting-spi-lcd

## 12 个核心要点

1. 迁移「低功耗显示刷新策略」从 STM32F4 到 RK3568：本表聚焦 SPI/I2C 屏与触摸，首先读源侧 STM32F4 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制，再对照目标侧 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动，列出差异清单（本表 R08-004-rockchip-porting-spi-lcd）。
2. 型号与版本基线：RK3568（RK3568 EVB）配合 STM32CubeF4 v1.28.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual；源平台 STM32F4 的接口、时钟与驱动需逐项映射到 RK3568（本表 R08-004-rockchip-porting-spi-lcd）。
3. SPI 屏/触摸迁移：源侧 STM32F4 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；目标侧 RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；优先改总线初始化与触摸坐标映射，再复验刷新（本表 R08-004-rockchip-porting-spi-lcd）。
4. 音频迁移：源侧 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；目标侧 RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；重新计算采样率/位深/时钟与缓冲（本篇 R08-004-rockchip-porting-spi-lcd） 复现向量：SPI 时钟 7955 kHz，I2C 地址 0x10。（本页 R08-004-rockchip-porting-spi-lcd）。
5. 摄像头迁移：源侧 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；目标侧 RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设置 sensor→csi→isp→video 链路，V4L2 采集；改写接口时序、I2C 设置与帧缓冲（本表 R08-004-rockchip-porting-spi-lcd）。
6. 显示迁移：源侧 STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设定 HSYNC/VSYNC/DE/PCLK 与图层；目标侧 RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设定 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；比对显示控制器/SPI 屏时序、背光与分辨率（本表 R08-004-rockchip-porting-spi-lcd）。
7. 边缘 AI 迁移：源侧 STM32F4 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；目标侧 RK3568 边缘 AI 运用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；重做模型转换、量化与张量池估算（本表 R08-004-rockchip-porting-spi-lcd） 复现向量：分辨率 256×256，帧率目标 41 fps。（本页 R08-004-rockchip-porting-spi-lcd）。
8. 寄存器与 API 改写：把源侧 SPI1_CR1 / HAL_SPI_Transmit() 改写为 /dev/spidev0.0 / spidev_test -D /dev/spidev0.0（本篇 R08-004-rockchip-porting-spi-lcd） 复现向量：音频采样 22050 Hz，重试 2 次。（本页 R08-004-rockchip-porting-spi-lcd）。
9. 命令改写：源侧 `arm-none-eabi-size build/firmware.elf` 改为目标侧 `cat /proc/device-tree/model`，保存输出与版本号，复核显示/音频/视觉结果（本篇 R08-004-rockchip-porting-spi-lcd）。
10. 错误码迁移：源侧 花屏（SPI 时钟或颜色字节序） 映射到目标侧 花屏（SPI 速率/字节序）；在 RK3568 上复现并记下修复前后日志（本表 R08-004-rockchip-porting-spi-lcd） 复现向量：张量池 16 KB，超时 1647 ms，标签 8A68A0。（本页 R08-004-rockchip-porting-spi-lcd）。
11. 引脚/接线迁移：源侧比对 SWD/JTAG 调试引脚（PA13–PA15/PB3/PB4），目标侧比对 电源 3.3V/5V/GND 排针引脚；校验上拉、电平转换与供电去耦（本表 R08-004-rockchip-porting-spi-lcd）。
12. 验收：在 RK3568 上按「低功耗显示刷新策略」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32F4 的帧率/采样/时延并留存证据（本篇 R08-004-rockchip-porting-spi-lcd）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | RK3568 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：SWD/JTAG 调试引脚（PA13–PA15/PB3/PB4） | RK3568：电源 3.3V/5V/GND 排针引脚 | 按「低功耗显示刷新策略」逐项改写并回归；先对照 STM32F4 与 RK3568 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 显示/音频/摄像头控制器与寄存器 | STM32F4：TIM2_CCR1 | RK3568：pinctrl 复用节点 | 按「低功耗显示刷新策略」逐项改写并回归；先对照 STM32F4 与 RK3568 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32F4：__HAL_TIM_SET_COMPARE() | RK3568：LVGL linux fbdev/evdev 驱动 | 按「低功耗显示刷新策略」逐项改写并回归；先对照 STM32F4 与 RK3568 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 错误码/日志定位 | STM32F4：HAL_I2C_ErrorCallback（AF/NACK） | RK3568：Permission denied（用户不在 spi/i2c/gpio 组） | 按「低功耗显示刷新策略」逐项改写并回归；先对照 STM32F4 与 RK3568 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32F4：arm-none-eabi-size build/firmware.elf | RK3568：cat /proc/device-tree/model | 按「低功耗显示刷新策略」逐项改写并回归；先对照 STM32F4 与 RK3568 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R08-004-stm32-f4-porting-spi-lcd | 低功耗显示刷新策略 */
#include "stm32f4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(4 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32F4 侧片段

```bash
# R08-004 | STM32F4 | spi-lcd | 低功耗显示刷新策略
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo "R08-004 verify done"

```

### RK3568 侧片段

```bash
#!/bin/sh
# R08-004 | RK3568 | 低功耗显示刷新策略
set -eu
cat /proc/device-tree/model
ls /dev/spidev* /dev/i2c-*
spidev_test -D /dev/spidev0.0 -v
echo "R08-004 verify done"

```

## 使用与核验建议

围绕 RK3568 的「低功耗显示刷新策略」，优先在实板或仿真中复验 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用），再对照 libgpiod gpioset/gpioget 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-004-rockchip-porting-spi-lcd）。 本表给出从 STM32F4 平台迁到 RK3568 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-004-rockchip-porting-spi-lcd）。

## 易错点与边界条件

- Permission denied（用户不在 spi/i2c/gpio 组）（本表 R08-004-rockchip-porting-spi-lcd 观察项）
- 花屏（SPI 速率/字节序）（本表 R08-004-rockchip-porting-spi-lcd 观察项）
- spidev 打开失败（overlay 未启用或权限不足）（本表 R08-004-rockchip-porting-spi-lcd 观察项）
- 复现边界：R08-004 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-004-rockchip-porting-spi-lcd）
- 版本边界：R08-004-rockchip-porting-spi-lcd 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-004-rockchip-porting-spi-lcd）

## 从 STM32F4 平台迁到 RK3568 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 RK3568 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） 与 libgpiod gpioset/gpioget 的目标接口差异（R08-004-rockchip-porting-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 pinctrl 复用节点 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-004-rockchip-porting-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 LVGL linux fbdev/evdev 驱动 改写为目标侧 spidev_test -D /dev/spidev0.0，重写屏/音频/摄像头初始化与错误恢复（R08-004-rockchip-porting-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cat /proc/device-tree/model` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-004-rockchip-porting-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RK3568 版本、实测数据与遗留差异（R08-004-rockchip-porting-spi-lcd）。

## R08 媒体实作任务单（R08-004）

- 任务 A（RK3568 EVB）：围绕「低功耗显示刷新策略」在 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） 上搭建最小复验，记下 `i2cdetect -y 1` 的输出，并回读 `/dev/spidev0.0`（R08-004-rockchip-porting-spi-lcd）。
- 任务 B：以 libgpiod gpioset/gpioget 作交叉核对，对照 `/dev/i2c-1` 与 `GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-rockchip-porting-spi-lcd）。
- 任务 C：构造「花屏（SPI 速率/字节序）」边界场景，按本表定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-rockchip-porting-spi-lcd）。
- 验收留存：型号 RK3568 EVB｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-004｜本篇 R08-004-rockchip-porting-spi-lcd｜核验人/日期：______。

```bash
# R08-004 复核命令单 | RK3568 | RK3568 EVB
# 主题: 低功耗显示刷新策略 | 域: SPI/I2C 屏与触摸 | 焦点: SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）
# 复现向量: sclk=7955kHz addr=0x10 256x256 fps=41 rate=22050Hz arena=16KB tag=8A68A0
ls /dev/spidev* /dev/i2c-*
spidev_test -D /dev/spidev0.0 -v
i2cdetect -y 1
gpiodetect
echo 'verify R08-004 8A68A0 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3568 EVB | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | 页编号 R08-004-rockchip-porting-spi-lcd |
| 关键寄存器/接口 | pinctrl 复用节点 | 读回 /dev/spidev0.0 |
| 关键 API/命令 | LVGL linux fbdev/evdev 驱动 | 对应命令 cat /proc/device-tree/model |
| 错误码/边界 | Permission denied（用户不在 spi/i2c/gpio 组） | 复核 花屏（SPI 速率/字节序） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-004-rockchip-porting-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-004 快照 1｜R08-004-rockchip-porting-spi-lcd |
| 音频接口与采集 | RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-004 快照 2｜R08-004-rockchip-porting-spi-lcd |
| 摄像头采集与接口 | RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | R08-004 快照 3｜R08-004-rockchip-porting-spi-lcd |
| 显示接口与图形 | RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-004 快照 4｜R08-004-rockchip-porting-spi-lcd |
| 边缘 AI 推理与加速 | RK3568 边缘 AI 使用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理 | R08-004 快照 5｜R08-004-rockchip-porting-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 7955 kHz / 0x10 | 按屏与触摸手册核对上拉与速率 | 复现标签 8A68A0-A |
| 显示分辨率/帧率目标 | 256×256 / 41 fps | 按屏模组与接口带宽核算 | 复现标签 8A68A0-B |
| 音频采样/缓冲重试 | 22050 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 8A68A0-C |
| 摄像头/采集超时 | 1647 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 8A68A0-D |
| 边缘 AI 张量池 | 16 KB / 标签 8A68A0 | 按模型与输入尺寸估算 | 复现标签 8A68A0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f2dd52366068efb25b62810cb0749a03557d55b1387a9560d5afc84a57064de6 | 校验 R08-004-rockchip-porting-spi-lcd 的页面指纹与 R08-004 记录 |
| 向量指纹 | fd6a586b47002ca57d1972dcef33c1a705d8934aa4497be935ab8c0e97bfe162 | 校验 R08-004-rockchip-porting-spi-lcd 的向量指纹与 R08-004 记录 |
| 参数指纹 | c6be95f21e06e4375dc6bc550cdfba5b7ba72de1df1644840b59031556450c85 | 校验 R08-004-rockchip-porting-spi-lcd 的参数指纹与 R08-004 记录 |
| 命令指纹 | 8c8d7d25a1f3a55be29cffc0be67cf5fb7481d7dab3d57cf3f29a3cc2537ed49 | 校验 R08-004-rockchip-porting-spi-lcd 的命令指纹与 R08-004 记录 |
| 来源指纹 | 20b21f52c58db328205bc5707b3d5e1085c485c6da6f31a2496e2e9f6e230159 | 校验 R08-004-rockchip-porting-spi-lcd 的来源指纹与 R08-004 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-004-rockchip-porting-spi-lcd）：适用 RK3568 EVB，主题「低功耗显示刷新策略」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-rockchip-porting-005.md)
- [上一轮同类速查表 R07](./r07-rockchip-porting-004.md)
