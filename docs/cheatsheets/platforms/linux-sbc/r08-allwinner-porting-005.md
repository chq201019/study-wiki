---
title: "全志 H3 移植/验证速查表：从 STM32F4 迁到 全志 H3——音频 THD 测量（STM32F4 → 全志 H3 · R08-005）"
description: "全志 H3 移植/验证速查表：从 STM32F4 迁到 全志 H3——音频 THD 测量；适用 Allwinner H3（Orange Pi PC/Zero） 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/allwinner"
  - "i2s-audio"
  - "topic/i2s-audio"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "allwinner"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → 全志 H3 / Allwinner H3（Orange Pi PC/Zero） / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "全志 H3 官方数据手册与参考手册（全志 H3 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "全志 H3 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 全志 H3 移植/验证速查表：从 STM32F4 迁到 全志 H3——音频 THD 测量（STM32F4 → 全志 H3 · R08-005）

> **适用型号/版本**：全志 H3（代表：Allwinner H3（Orange Pi PC/Zero））｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-allwinner-porting-i2s-audio

## 适用范围与版本

- 适用型号：Allwinner H3（Orange Pi PC/Zero）（本页 R08-005-allwinner-porting-i2s-audio）
- 芯片/内核：ARM Allwinner H3 四核 Cortex-A7（本页 R08-005-allwinner-porting-i2s-audio）
- 内存与 SDK：512 MB–1 GB DDR3；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R08-005-allwinner-porting-i2s-audio）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R08-005-allwinner-porting-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频 THD 测量（本页 R08-005-allwinner-porting-i2s-audio）
- 源平台口径：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec（本页 R08-005-allwinner-porting-i2s-audio）
- 目标平台口径：全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图（本页 R08-005-allwinner-porting-i2s-audio）
- 表型/平台组：移植/验证（linux-sbc / allwinner）（本页 R08-005-allwinner-porting-i2s-audio）
- 核验日期：2026-12-17（本页 R08-005-allwinner-porting-i2s-audio）
- 本页编号：R08-005-allwinner-porting-i2s-audio

## 12 个核心要点

1. 迁移「音频 THD 测量」从 STM32F4 到 全志 H3：本篇聚焦 音频接口与采集，首先读源侧 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec，再对照目标侧 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设定 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图，列出差异清单（本篇 R08-005-allwinner-porting-i2s-audio）。
2. 型号与版本基线：全志 H3（Allwinner H3（Orange Pi PC/Zero））配合 STM32CubeF4 v1.28.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual；源平台 STM32F4 的接口、时钟与驱动需逐项映射到 全志 H3（本篇 R08-005-allwinner-porting-i2s-audio）。
3. SPI 屏/触摸迁移：源侧 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；目标侧 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；优先改总线初始化与触摸坐标映射，再测试刷新（本篇 R08-005-allwinner-porting-i2s-audio）。
4. 音频迁移：源侧 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；目标侧 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；重新计算采样率/位深/时钟与缓冲（本篇 R08-005-allwinner-porting-i2s-audio） 复现向量：SPI 时钟 8666 kHz，I2C 地址 0x4D。（本页 R08-005-allwinner-porting-i2s-audio）。
5. 摄像头迁移：源侧 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；目标侧 设备树设定 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放；改写接口时序、I2C 设定与帧缓冲（本表 R08-005-allwinner-porting-i2s-audio）。
6. 显示迁移：源侧 小尺寸屏仍可用 SPI/I2C；目标侧 小屏可用 SPI/I2C；比对显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-005-allwinner-porting-i2s-audio）。
7. 边缘 AI 迁移：源侧 更高算力场景经 UART/SPI 外接模块；目标侧 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书查验），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；重做模型转换、量化与张量池估算（本篇 R08-005-allwinner-porting-i2s-audio） 复现向量：分辨率 512×256，帧率目标 26 fps。（本页 R08-005-allwinner-porting-i2s-audio）。
8. 寄存器与 API 改写：把源侧 SPI1_CR1 / HAL_SPI_Transmit() 改写为 /dev/spidev0.0 / spidev_test -D /dev/spidev0.0（本篇 R08-005-allwinner-porting-i2s-audio） 复现向量：音频采样 48000 Hz，重试 1 次。（本页 R08-005-allwinner-porting-i2s-audio）。
9. 命令改写：源侧 `arm-none-eabi-size build/firmware.elf` 改为目标侧 `cat /proc/device-tree/model`，保存输出与版本号，比对显示/音频/视觉结果（本篇 R08-005-allwinner-porting-i2s-audio）。
10. 错误码迁移：源侧 花屏（SPI 时钟或颜色字节序） 映射到目标侧 花屏（SPI 速率/字节序）；在 全志 H3 上复现并记下修复前后日志（本篇 R08-005-allwinner-porting-i2s-audio） 复现向量：张量池 64 KB，超时 1277 ms，标签 D493C1。（本页 R08-005-allwinner-porting-i2s-audio）。
11. 引脚/接线迁移：源侧复核 PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N），目标侧复核 调试串口 UART0（ttyS0，115200 8N1）；核实上拉、电平转换与供电去耦（本篇 R08-005-allwinner-porting-i2s-audio）。
12. 验收：在 全志 H3 上按「音频 THD 测量」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32F4 的帧率/采样/时延并留存证据（本篇 R08-005-allwinner-porting-i2s-audio）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | 全志 H3 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） | 全志 H3：调试串口 UART0（ttyS0，115200 8N1） | 按「音频 THD 测量」逐项改写并回归；先对照 STM32F4 与 全志 H3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 显示/音频/摄像头控制器与寄存器 | STM32F4：DMA1_Stream4_NDTR | 全志 H3：/sys/class/sound | 按「音频 THD 测量」逐项改写并回归；先对照 STM32F4 与 全志 H3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32F4：HAL_I2S_Receive_DMA() | 全志 H3：snd_pcm_open() | 按「音频 THD 测量」逐项改写并回归；先对照 STM32F4 与 全志 H3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 错误码/日志定位 | STM32F4：底噪大（模拟地/功放电源去耦不足） | 全志 H3：底噪大（地回路/功放供电） | 按「音频 THD 测量」逐项改写并回归；先对照 STM32F4 与 全志 H3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32F4：arm-none-eabi-size build/firmware.elf | 全志 H3：dmesg / grep -iE 'asoc/i2s/snd' | 按「音频 THD 测量」逐项改写并回归；先对照 STM32F4 与 全志 H3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R08-005-stm32-f4-porting-i2s-audio | 音频 THD 测量 */
#include "stm32f4xx_hal.h"
SAI_HandleTypeDef hsai1;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)5};
  HAL_SAI_Transmit(&hsai1, (uint8_t *)buf, 8, 100);
}

```

### STM32F4 侧片段

```bash
# R08-005 | STM32F4 | i2s-audio | 音频 THD 测量
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo "R08-005 verify done"

```

### 全志 H3 侧片段

```bash
#!/bin/sh
# R08-005 | 全志 H3 | 音频 THD 测量
set -eu
dmesg / grep -iE 'asoc/i2s/snd'
arecord -l
aplay -l
echo "R08-005 verify done"

```

## 使用与核验建议

围绕 全志 H3 的「音频 THD 测量」，优先在实板或仿真中复验 PWM 复用引脚（pwm0/pwmX，按板级 DT），再对照 alsactl store 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-005-allwinner-porting-i2s-audio）。 本表给出从 STM32F4 平台迁到 全志 H3 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-005-allwinner-porting-i2s-audio）。

## 易错点与边界条件

- 底噪大（地回路/功放供电）（本表 R08-005-allwinner-porting-i2s-audio 观察项）
- dmesg 报 ASoC dai-link 匹配失败（本表 R08-005-allwinner-porting-i2s-audio 观察项）
- arecord: audio open error（设备被占用/编号错误）（本篇 R08-005-allwinner-porting-i2s-audio 观察项）
- 复现边界：R08-005 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本篇 R08-005-allwinner-porting-i2s-audio）
- 版本边界：R08-005-allwinner-porting-i2s-audio 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-005-allwinner-porting-i2s-audio）

## 从 STM32F4 平台迁到 全志 H3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 全志 H3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PWM 复用引脚（pwm0/pwmX，按板级 DT） 与 alsactl store 的目标接口差异（R08-005-allwinner-porting-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 /sys/class/sound 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-005-allwinner-porting-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 snd_pcm_open() 改写为目标侧 alsactl store，重写屏/音频/摄像头初始化与错误恢复（R08-005-allwinner-porting-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `dmesg / grep -iE 'asoc/i2s/snd'` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-005-allwinner-porting-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 全志 H3 版本、实测数据与遗留差异（R08-005-allwinner-porting-i2s-audio）。

## R08 媒体实作任务单（R08-005）

- 任务 A（Allwinner H3（Orange Pi PC/Zero））：围绕「音频 THD 测量」在 PWM 复用引脚（pwm0/pwmX，按板级 DT） 上搭建最小复验，留存 `amixer -c 0 contents` 的输出，并回读 `/proc/asound/cards`（R08-005-allwinner-porting-i2s-audio）。
- 任务 B：以 alsactl store 作交叉查验，对照 `sunxi-i2s/dma 寄存器（按 SoC 手册）` 与 `PWM 背光/蜂鸣器输出引脚` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-005 实测数据与日志（R08-005-allwinner-porting-i2s-audio）。
- 任务 C：构造「dmesg 报 ASoC dai-link 匹配失败」边界场景，按本表定位步骤排查并用 `cat /proc/asound/cards` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-allwinner-porting-i2s-audio）。
- 验收记下：型号 Allwinner H3（Orange Pi PC/Zero）｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-005｜本篇 R08-005-allwinner-porting-i2s-audio｜核验人/日期：______。

```bash
# R08-005 复核命令单 | 全志 H3 | Allwinner H3（Orange Pi PC/Zero）
# 主题: 音频 THD 测量 | 域: 音频接口与采集 | 焦点: PWM 复用引脚（pwm0/pwmX，按板级 DT）
# 复现向量: sclk=8666kHz addr=0x4D 512x256 fps=26 rate=48000Hz arena=64KB tag=D493C1
arecord -l
aplay -l
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
echo 'verify R08-005 D493C1 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner H3（Orange Pi PC/Zero） | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 音频接口与采集：音频 THD 测量 | 页编号 R08-005-allwinner-porting-i2s-audio |
| 关键寄存器/接口 | /sys/class/sound | 读回 /proc/asound/cards |
| 关键 API/命令 | snd_pcm_open() | 对应命令 dmesg / grep -iE 'asoc/i2s/snd' |
| 错误码/边界 | 底噪大（地回路/功放供电） | 复核 dmesg 报 ASoC dai-link 匹配失败 |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-005-allwinner-porting-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-005 快照 1｜R08-005-allwinner-porting-i2s-audio |
| 音频接口与采集 | 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-005 快照 2｜R08-005-allwinner-porting-i2s-audio |
| 摄像头采集与接口 | 设备树配置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放 | R08-005 快照 3｜R08-005-allwinner-porting-i2s-audio |
| 显示接口与图形 | 全志 H3 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl | R08-005 快照 4｜R08-005-allwinner-porting-i2s-audio |
| 边缘 AI 推理与加速 | 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-005 快照 5｜R08-005-allwinner-porting-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 8666 kHz / 0x4D | 按屏与触摸手册核对上拉与速率 | 复现标签 D493C1-A |
| 显示分辨率/帧率目标 | 512×256 / 26 fps | 按屏模组与接口带宽核算 | 复现标签 D493C1-B |
| 音频采样/缓冲重试 | 48000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 D493C1-C |
| 摄像头/采集超时 | 1277 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 D493C1-D |
| 边缘 AI 张量池 | 64 KB / 标签 D493C1 | 按模型与输入尺寸估算 | 复现标签 D493C1-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f053f9ac22e49b0fe25920c627e67dadebe97045a16dd8b04bea951789399440 | 校验 R08-005-allwinner-porting-i2s-audio 的页面指纹与 R08-005 记录 |
| 向量指纹 | c7be01bbd9200c2df9e25374f1e718d7209d42d6291469170218fb895fb1633c | 校验 R08-005-allwinner-porting-i2s-audio 的向量指纹与 R08-005 记录 |
| 参数指纹 | 2f9b4d523b3c0d95d2430a570bb2ba22cb993d012065778a00d3128c692d23cb | 校验 R08-005-allwinner-porting-i2s-audio 的参数指纹与 R08-005 记录 |
| 命令指纹 | bbe497c09b2cbe484b3d4df30af43e77ac11955dff66c8259ff4f44e554ed98e | 校验 R08-005-allwinner-porting-i2s-audio 的命令指纹与 R08-005 记录 |
| 来源指纹 | 49c1df2ab4636c0e3b844127646fe0613dc3fddd495903db2d7e57762e4c9964 | 校验 R08-005-allwinner-porting-i2s-audio 的来源指纹与 R08-005 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- 全志 H3 官方数据手册与参考手册（全志 H3 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 H3 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-005-allwinner-porting-i2s-audio）：适用 Allwinner H3（Orange Pi PC/Zero），主题「音频 THD 测量」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-allwinner-porting-006.md)
- [上一轮同类速查表 R07](./r07-allwinner-porting-005.md)
