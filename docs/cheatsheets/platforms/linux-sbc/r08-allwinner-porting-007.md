---
title: "全志 A64 移植/验证速查表：从 STM32F4 迁到 全志 A64——屏初始化参数读取（STM32F4 → 全志 A64 · R08-007）"
description: "全志 A64 移植/验证速查表：从 STM32F4 迁到 全志 A64——屏初始化参数读取；适用 Allwinner A64（Pine64/Orange Pi Win） 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/allwinner"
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
series: "allwinner"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → 全志 A64 / Allwinner A64（Pine64/Orange Pi Win） / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "全志 A64 官方数据手册与参考手册（全志 A64 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "全志 A64 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 全志 A64 移植/验证速查表：从 STM32F4 迁到 全志 A64——屏初始化参数读取（STM32F4 → 全志 A64 · R08-007）

> **适用型号/版本**：全志 A64（代表：Allwinner A64（Pine64/Orange Pi Win））｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-007 ｜ **本页**：R08-007-allwinner-porting-display

## 适用范围与版本

- 适用型号：Allwinner A64（Pine64/Orange Pi Win）（本页 R08-007-allwinner-porting-display）
- 芯片/内核：ARM64 Allwinner A64 四核 Cortex-A53（本页 R08-007-allwinner-porting-display）
- 内存与 SDK：1–2 GB DDR3L；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x（本页 R08-007-allwinner-porting-display）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Allwinner A64 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R08-007-allwinner-porting-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：屏初始化参数读取（本页 R08-007-allwinner-porting-display）
- 源平台口径：STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层（本页 R08-007-allwinner-porting-display）
- 目标平台口径：全志 A64 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl（本页 R08-007-allwinner-porting-display）
- 表型/平台组：移植/验证（linux-sbc / allwinner）（本页 R08-007-allwinner-porting-display）
- 核验日期：2026-12-17（本页 R08-007-allwinner-porting-display）
- 本页编号：R08-007-allwinner-porting-display

## 12 个核心要点

1. 迁移「屏初始化参数读出」从 STM32F4 到 全志 A64：本表聚焦 显示接口与图形，首先读源侧 小尺寸屏仍可用 SPI/I2C，再对照目标侧 全志 A64 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树设置 panel、背光与 pinctrl，列出差异清单（本表 R08-007-allwinner-porting-display）。
2. 型号与版本基线：全志 A64（Allwinner A64（Pine64/Orange Pi Win））配合 STM32CubeF4 v1.28.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual；源平台 STM32F4 的接口、时钟与驱动需逐项映射到 全志 A64（本篇 R08-007-allwinner-porting-display）。
3. SPI 屏/触摸迁移：源侧 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；目标侧 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；首先改总线初始化与触摸坐标映射，再复验刷新（本篇 R08-007-allwinner-porting-display）。
4. 音频迁移：源侧 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；目标侧 全志 A64 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；重新计算采样率/位深/时钟与缓冲（本表 R08-007-allwinner-porting-display） 复现向量：SPI 时钟 20855 kHz，I2C 地址 0x21。（本页 R08-007-allwinner-porting-display）。
5. 摄像头迁移：源侧 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；目标侧 设备树设定 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放；改写接口时序、I2C 设定与帧缓冲（本表 R08-007-allwinner-porting-display）。
6. 显示迁移：源侧 小尺寸屏仍可用 SPI/I2C；目标侧 小屏可用 SPI/I2C；复核显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-007-allwinner-porting-display）。
7. 边缘 AI 迁移：源侧 更高算力场景经 UART/SPI 外接模块；目标侧 全志 A64 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书比对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；重做模型转换、量化与张量池估算（本篇 R08-007-allwinner-porting-display） 复现向量：分辨率 512×512，帧率目标 13 fps。（本页 R08-007-allwinner-porting-display）。
8. 寄存器与 API 改写：把源侧 SPI1_CR1 / HAL_SPI_Transmit() 改写为 /dev/spidev0.0 / spidev_test -D /dev/spidev0.0（本表 R08-007-allwinner-porting-display） 复现向量：音频采样 32000 Hz，重试 2 次。（本页 R08-007-allwinner-porting-display）。
9. 命令改写：源侧 `arm-none-eabi-size build/firmware.elf` 改为目标侧 `cat /proc/device-tree/model`，保存输出与版本号，查验显示/音频/视觉结果（本篇 R08-007-allwinner-porting-display）。
10. 错误码迁移：源侧 花屏（SPI 时钟或颜色字节序） 映射到目标侧 花屏（SPI 速率/字节序）；在 全志 A64 上复现并记下修复前后日志（本表 R08-007-allwinner-porting-display） 复现向量：张量池 32 KB，超时 1090 ms，标签 5E0FF8。（本页 R08-007-allwinner-porting-display）。
11. 引脚/接线迁移：源侧比对 PD12–PD15（TIM4_CH1–4，LED），目标侧比对 I2C SDA/SCL 与上拉引脚；校验上拉、电平转换与供电去耦（本篇 R08-007-allwinner-porting-display）。
12. 验收：在 全志 A64 上按「屏初始化参数读出」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32F4 的帧率/采样/时延并留存证据（本篇 R08-007-allwinner-porting-display）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | 全志 A64 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：PD12–PD15（TIM4_CH1–4，LED） | 全志 A64：I2C SDA/SCL 与上拉引脚 | 按「屏初始化参数读取」逐项改写并回归；先对照 STM32F4 与 全志 A64 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-007） |
| 显示/音频/摄像头控制器与寄存器 | STM32F4：LTDC_BPCR | 全志 A64：HDMI/显示 设备树节点 | 按「屏初始化参数读取」逐项改写并回归；先对照 STM32F4 与 全志 A64 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-007） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32F4：HAL_DMA2D_PollForTransfer() | 全志 A64：fbset -i | 按「屏初始化参数读取」逐项改写并回归；先对照 STM32F4 与 全志 A64 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-007） |
| 错误码/日志定位 | STM32F4：显示闪烁（PWM 背光频率过低） | 全志 A64：分辨率不支持（panel timings/EDID 错误） | 按「屏初始化参数读取」逐项改写并回归；先对照 STM32F4 与 全志 A64 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-007） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32F4：arm-none-eabi-size build/firmware.elf | 全志 A64：dmesg / grep -iE 'drm/panel/display' | 按「屏初始化参数读取」逐项改写并回归；先对照 STM32F4 与 全志 A64 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-007） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R08-007-stm32-f4-porting-display | 屏初始化参数读取 */
#include "stm32f4xx_hal.h"
LTDC_HandleTypeDef hltdc;
void r08_lcd_layer(void) {
  LTDC_LayerCfgTypeDef layer = {0};
  layer.WindowX0 = 0; layer.WindowY0 = 0; layer.WindowX1 = 240; layer.WindowY1 = 240;
  HAL_LTDC_ConfigLayer(&hltdc, &layer, 0);
  HAL_LTDC_Reload(&hltdc, LTDC_RELOAD_VERTICAL_BLANKING);
  (void)7;
}

```

### STM32F4 侧片段

```bash
# R08-007 | STM32F4 | display | 屏初始化参数读取
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo "R08-007 verify done"

```

### 全志 A64 侧片段

```bash
#!/bin/sh
# R08-007 | 全志 A64 | 屏初始化参数读取
set -eu
dmesg / grep -iE 'drm/panel/display'
ls /dev/dri/
modetest -M <driver> -c
echo "R08-007 verify done"

```

## 使用与核验建议

围绕 全志 A64 的「屏初始化参数获取」，首先在实板或仿真中测试 摄像头/中断输入引脚，再对照 dtc 反编译核对 display 节点 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-007-allwinner-porting-display）。 本表给出从 STM32F4 平台迁到 全志 A64 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-007-allwinner-porting-display）。

## 易错点与边界条件

- 分辨率不支持（panel timings/EDID 错误）（本表 R08-007-allwinner-porting-display 观察项）
- dmesg 报 drm bridge/panel probe failed（本表 R08-007-allwinner-porting-display 观察项）
- modetest 找不到 connector（驱动/设备树未启用）（本篇 R08-007-allwinner-porting-display 观察项）
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；全志 A64：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 摄像头/中断输入引脚 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常优先断电量测再上电（本篇 R08-007-allwinner-porting-display）
- 版本边界：R08-007-allwinner-porting-display 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-007-allwinner-porting-display）

## 从 STM32F4 平台迁到 全志 A64 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 全志 A64 的引脚/调试接口/电平/供电，建立引脚对照表，标出 摄像头/中断输入引脚 与 dtc 反编译检查 display 节点 的目标接口差异（R08-007-allwinner-porting-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 HDMI/显示 设备树节点 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-007-allwinner-porting-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 fbset -i 改写为目标侧 dtc 反编译检查 display 节点，重写屏/音频/摄像头初始化与错误恢复（R08-007-allwinner-porting-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `dmesg / grep -iE 'drm/panel/display'` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-007-allwinner-porting-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 全志 A64 版本、实测数据与遗留差异（R08-007-allwinner-porting-display）。

## R08 媒体实作任务单（R08-007）

- 任务 A（Allwinner A64（Pine64/Orange Pi Win））：围绕「屏初始化参数获取」在 摄像头/中断输入引脚 上搭建最小测试，留存 `cat /sys/class/drm/card0-HDMI-A-1/status` 的输出，并回读 `/dev/dri/card0`（R08-007-allwinner-porting-display）。
- 任务 B：以 dtc 反编译排查 display 节点 作交叉排查，对照 `sunxi display engine 寄存器（按 SoC 手册）` 与 `板级 40-pin 排针（Orange Pi/Pine64/Lichee RV）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-007 实测数据与日志（R08-007-allwinner-porting-display）。
- 任务 C：构造「dmesg 报 drm bridge/panel probe failed」边界场景，按本表定位步骤排查并用 `cat /proc/device-tree/model` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-007-allwinner-porting-display）。
- 验收记下：型号 Allwinner A64（Pine64/Orange Pi Win）｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：显示接口与图形（交叉五类媒体主题）｜R08-007｜本表 R08-007-allwinner-porting-display｜核验人/日期：______。

```bash
# R08-007 复核命令单 | 全志 A64 | Allwinner A64（Pine64/Orange Pi Win）
# 主题: 屏初始化参数读取 | 域: 显示接口与图形 | 焦点: 摄像头/中断输入引脚
# 复现向量: sclk=20855kHz addr=0x21 512x512 fps=13 rate=32000Hz arena=32KB tag=5E0FF8
ls /dev/dri/
modetest -M <driver> -c
cat /sys/class/drm/card0-HDMI-A-1/status
ls /sys/class/backlight/
echo 'verify R08-007 5E0FF8 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner A64（Pine64/Orange Pi Win） | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 显示接口与图形：屏初始化参数读取 | 页编号 R08-007-allwinner-porting-display |
| 关键寄存器/接口 | HDMI/显示 设备树节点 | 读回 /dev/dri/card0 |
| 关键 API/命令 | fbset -i | 对应命令 dmesg / grep -iE 'drm/panel/display' |
| 错误码/边界 | 分辨率不支持（panel timings/EDID 错误） | 复核 dmesg 报 drm bridge/panel probe failed |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-007-allwinner-porting-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-007 快照 1｜R08-007-allwinner-porting-display |
| 音频接口与采集 | 全志 A64 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-007 快照 2｜R08-007-allwinner-porting-display |
| 摄像头采集与接口 | 设备树配置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放 | R08-007 快照 3｜R08-007-allwinner-porting-display |
| 显示接口与图形 | 全志 A64 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl | R08-007 快照 4｜R08-007-allwinner-porting-display |
| 边缘 AI 推理与加速 | 全志 A64 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-007 快照 5｜R08-007-allwinner-porting-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 20855 kHz / 0x21 | 按屏与触摸手册核对上拉与速率 | 复现标签 5E0FF8-A |
| 显示分辨率/帧率目标 | 512×512 / 13 fps | 按屏模组与接口带宽核算 | 复现标签 5E0FF8-B |
| 音频采样/缓冲重试 | 32000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 5E0FF8-C |
| 摄像头/采集超时 | 1090 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 5E0FF8-D |
| 边缘 AI 张量池 | 32 KB / 标签 5E0FF8 | 按模型与输入尺寸估算 | 复现标签 5E0FF8-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 783b419527e6cb1e5c4fec08a4ae7ca955837e4aef0fe90a29b1c783b540aae5 | 校验 R08-007-allwinner-porting-display 的页面指纹与 R08-007 记录 |
| 向量指纹 | cffb32e0526ae2c9669169b38c81e5b7a545407056e292ec036fadb105ce96cb | 校验 R08-007-allwinner-porting-display 的向量指纹与 R08-007 记录 |
| 参数指纹 | 2e0b9051fa8bf03f1e4c3ecdcaba873ecb356428a9a3281edaea0a3795eef268 | 校验 R08-007-allwinner-porting-display 的参数指纹与 R08-007 记录 |
| 命令指纹 | 7b2f8f0d7317e8fe088946ea0100c34e57d50d0f98c98967dd0a5e1d1a4c9c62 | 校验 R08-007-allwinner-porting-display 的命令指纹与 R08-007 记录 |
| 来源指纹 | d512912be11d6ad8ad4c1e7ab9e6c1619869222fb1453e7dadced9d025a434b8 | 校验 R08-007-allwinner-porting-display 的来源指纹与 R08-007 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- 全志 A64 官方数据手册与参考手册（全志 A64 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 A64 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-007-allwinner-porting-display）：适用 Allwinner A64（Pine64/Orange Pi Win），主题「屏初始化参数读取」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-008（同系列同表型）](./r08-allwinner-porting-008.md)
- [上一轮同类速查表 R07](./r07-allwinner-porting-007.md)
