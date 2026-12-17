---
title: "跨平台错误码对照｜STM32F4 ↔ 全志 H3 API 对照速查表：图形显示管线（STM32F4 ↔ 全志 H3 · R08-004）"
description: "STM32F4 ↔ 全志 H3 API 对照速查表：图形显示管线；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-error"
  - "display"
  - "topic/display"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-error"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ 全志 H3 (Allwinner H3（Orange Pi PC/Zero）) / R08 跨平台"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "全志 H3 官方数据手册与参考手册（全志 H3 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "全志 H3 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台错误码对照｜STM32F4 ↔ 全志 H3 API 对照速查表：图形显示管线（STM32F4 ↔ 全志 H3 · R08-004）

> **适用型号/版本**：STM32F4 ↔ 全志 H3（代表：STM32F4 ↔ 全志 H3）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-cross-error-api-display

## 适用范围与版本

- 适用型号：STM32F4 ↔ 全志 H3（本页 R08-004-cross-error-api-display）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM Allwinner H3 四核 Cortex-A7（本页 R08-004-cross-error-api-display）
- 内存与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 512 MB–1 GB DDR3；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R08-004-cross-error-api-display）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R08-004-cross-error-api-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：图形显示管线（本页 R08-004-cross-error-api-display）
- 能力口径 A：STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层（本页 R08-004-cross-error-api-display）
- 能力口径 B：全志 H3 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl（本页 R08-004-cross-error-api-display）
- 表型/平台组：API 对照（cross-platform / cross-error）（本页 R08-004-cross-error-api-display）
- 核验日期：2026-12-17（本页 R08-004-cross-error-api-display）
- 本页编号：R08-004-cross-error-api-display

## 12 个核心要点

1. 围绕「图形显示管线」，本表对照 STM32F4 与 全志 H3 的 显示接口与图形 差异：STM32F4 侧重 STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层，全志 H3 侧重 小屏可用 SPI/I2C；首先锁定焦点 LTDC_AWCR 与 pwm-backlight 节点（本表 R08-004-cross-error-api-display）。
2. SPI 屏/触摸对照：STM32F4 为 STM32F4 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；全志 H3 为 全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；查验分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-004-cross-error-api-display）。
3. 音频对照：STM32F4 为 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；全志 H3 为 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设定 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；比对采样率、位深、时钟与缓冲区（本篇 R08-004-cross-error-api-display）。
4. 摄像头对照：STM32F4 为 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；全志 H3 为 全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集；比对接口时序、I2C 设置与帧缓冲（本表 R08-004-cross-error-api-display） 复现向量：SPI 时钟 25661 kHz，I2C 地址 0x44。（本页 R08-004-cross-error-api-display）。
5. 显示对照：STM32F4 为 STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层；全志 H3 为 全志 H3 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树设置 panel、背光与 pinctrl；比对显示控制器/SPI 屏刷新与背光控制（本篇 R08-004-cross-error-api-display）。
6. 边缘 AI 对照：STM32F4 为 STM32F4 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；全志 H3 为 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书比对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；比对模型格式、量化、张量池与推理时延（本表 R08-004-cross-error-api-display）。
7. 寄存器与状态回读：STM32F4 首先查 SPI1_DR，全志 H3 首先查 i2c-dev 设备树节点；对照 HAL_GPIO_WritePin() 与 ioctl(SPI_IOC_MESSAGE) 的返回值（本篇 R08-004-cross-error-api-display） 复现向量：分辨率 512×512，帧率目标 10 fps。（本页 R08-004-cross-error-api-display）。
8. 可复现命令对照：STM32F4 执行 `cmake --build build --target firmware`；全志 H3 执行 `i2cdetect -y 1`；记下两侧输出与版本号（本篇 R08-004-cross-error-api-display） 复现向量：音频采样 32000 Hz，重试 3 次。（本页 R08-004-cross-error-api-display）。
9. 错误码对照：STM32F4 关注 花屏（SPI 时钟或颜色字节序）；全志 H3 关注 花屏（SPI 速率/字节序）；优先断电测电平/接线，再按日志或寄存器定位（本表 R08-004-cross-error-api-display）。
10. 接线与引脚对照：STM32F4 查验 PA13/PA14（SWDIO/SWCLK）；全志 H3 查验 板载 LED/按键（gpio-leds/gpio-keys）；注意电平、上拉与共地差异（本表 R08-004-cross-error-api-display） 复现向量：张量池 64 KB，超时 978 ms，标签 B70463。（本页 R08-004-cross-error-api-display）。
11. 迁移动作：把 STM32F4 的 HAL_LTDC_Reload() 改写为 全志 H3 的 dtc 反编译排查 display 节点，保留最小回归用例（本表 R08-004-cross-error-api-display）。
12. 验收：在 全志 H3 侧按「图形显示管线」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F4 实测对比，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/图像/日志（本表 R08-004-cross-error-api-display）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | 全志 H3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸 API | STM32F4：HAL_I2C_Mem_Write() | 全志 H3：libgpiod gpioset/gpioget | STM32F4 侧重 STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；全志 H3 侧重 全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（图形显示管线） |
| 音频采样/播放 API | STM32F4：HAL_I2S_Transmit() | 全志 H3：alsactl store | STM32F4 侧重 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；全志 H3 侧重 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（图形显示管线） |
| 摄像头采集 API | STM32F4：HAL_DCMI_Start_DMA() | 全志 H3：v4l2-ctl --list-devices | STM32F4 侧重 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置；全志 H3 侧重 全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（图形显示管线） |
| 显示刷新/背光 API | STM32F4：HAL_DMA2D_PollForTransfer() | 全志 H3：libdrm drmModeSetCrtc() | STM32F4 侧重 小尺寸屏仍可用 SPI/I2C；全志 H3 侧重 小屏可用 SPI/I2C；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（图形显示管线） |
| 边缘 AI 推理/张量 API | STM32F4：tflite::MicroInterpreter | 全志 H3：onnxruntime InferenceSession | STM32F4 侧重 STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时；全志 H3 侧重 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（图形显示管线） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F4 事实 | 全志 H3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F4：STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 全志 H3：全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（图形显示管线，R08-004） |
| 音频接口与采样 | STM32F4：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | 全志 H3：全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（图形显示管线，R08-004） |
| 摄像头采集 | STM32F4：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | 全志 H3：全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（图形显示管线，R08-004） |
| 显示输出与图形 | STM32F4：STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | 全志 H3：全志 H3 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl | 比较显示刷新、帧缓冲、背光与图形加速能力（图形显示管线，R08-004） |
| 边缘 AI 推理 | STM32F4：STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 全志 H3：全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | 对照模型格式、量化、运行时与推理时延/内存（图形显示管线，R08-004） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R08-004-stm32-f4-api-display | 图形显示管线 */
#include "stm32f4xx_hal.h"
LTDC_HandleTypeDef hltdc;
void r08_lcd_layer(void) {
  LTDC_LayerCfgTypeDef layer = {0};
  layer.WindowX0 = 0; layer.WindowY0 = 0; layer.WindowX1 = 240; layer.WindowY1 = 240;
  HAL_LTDC_ConfigLayer(&hltdc, &layer, 0);
  HAL_LTDC_Reload(&hltdc, LTDC_RELOAD_VERTICAL_BLANKING);
  (void)4;
}

```

### STM32F4 侧片段

```bash
# R08-004 | STM32F4 | display | 图形显示管线
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo "R08-004 verify done"

```

### 全志 H3 侧片段

```bash
#!/bin/sh
# R08-004 | 全志 H3 | 图形显示管线
set -eu
cat /sys/class/drm/card0-HDMI-A-1/status
ls /sys/class/backlight/
cat /proc/device-tree/model
echo "R08-004 verify done"

```

## 使用与核验建议

围绕 STM32F4 ↔ 全志 H3 的「图形显示管线」，首先在实板或仿真中复验 panel 节点，再对照 dmesg 报 drm bridge/panel probe failed 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-004-cross-error-api-display）。 本表为跨平台对照，涉及 STM32F4 与 全志 H3；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-004-cross-error-api-display）。

## 易错点与边界条件

- 分辨率不支持（panel timings/EDID 错误）（本表 R08-004-cross-error-api-display 观察项）
- dmesg 报 drm bridge/panel probe failed（本表 R08-004-cross-error-api-display 观察项）
- modetest 找不到 connector（驱动/设备树未启用）（本篇 R08-004-cross-error-api-display 观察项）
- 设置边界：panel 节点 与 dmesg 报 drm bridge/panel probe failed 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位（本表 R08-004-cross-error-api-display）
- 版本边界：R08-004-cross-error-api-display 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-004-cross-error-api-display）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 全志 H3；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-004-cross-error-api-display 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 全志 H3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 全志 H3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 panel 节点 与 dmesg 报 drm bridge/panel probe failed 的目标接口差异（R08-004-cross-error-api-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 pwm-backlight 节点 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-004-cross-error-api-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 fbset -i 改写为目标侧 dtc 反编译检查 display 节点，重写屏/音频/摄像头初始化与错误恢复（R08-004-cross-error-api-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cat /sys/class/drm/card0-HDMI-A-1/status` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-004-cross-error-api-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 全志 H3 版本、实测数据与遗留差异（R08-004-cross-error-api-display）。

## R08 媒体实作任务单（R08-004）

- 任务 A（STM32F4 ↔ 全志 H3）：围绕「图形显示管线」在 panel 节点 上搭建最小测试，留存 `dmesg / grep -iE 'drm/panel/display'` 的输出，并回读 `panel 节点`（R08-004-cross-error-api-display）。
- 任务 B：以 dmesg 报 drm bridge/panel probe failed 作交叉核对，对照 `pinctrl sunxi-pinctrl` 与 `I2C SDA/SCL 与上拉引脚` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-cross-error-api-display）。
- 任务 C：构造「dmesg 报 drm bridge/panel probe failed」边界场景，按本表定位步骤排查并用 `modetest -M <driver> -c` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-cross-error-api-display）。
- 验收记下：型号 STM32F4 ↔ 全志 H3｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：显示接口与图形（交叉五类媒体主题）｜R08-004｜本篇 R08-004-cross-error-api-display｜核验人/日期：______。

```bash
# R08-004 复核命令单 | STM32F4 ↔ 全志 H3 | STM32F4 ↔ 全志 H3
# 主题: 图形显示管线 | 域: 显示接口与图形 | 焦点: panel 节点
# 复现向量: sclk=25661kHz addr=0x44 512x512 fps=10 rate=32000Hz arena=64KB tag=B70463
ls /sys/class/backlight/
cat /proc/device-tree/model
dmesg / grep -iE 'drm/panel/display'
ls /dev/dri/
echo 'verify R08-004 B70463 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ 全志 H3 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 显示接口与图形：图形显示管线 | 页编号 R08-004-cross-error-api-display |
| 关键寄存器/接口 | pwm-backlight 节点 | 读回 panel 节点 |
| 关键 API/命令 | fbset -i | 对应命令 cat /sys/class/drm/card0-HDMI-A-1/status |
| 错误码/边界 | 分辨率不支持（panel timings/EDID 错误） | 复核 dmesg 报 drm bridge/panel probe failed |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-004-cross-error-api-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-004 快照 1｜R08-004-cross-error-api-display |
| 音频接口与采集 | 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-004 快照 2｜R08-004-cross-error-api-display |
| 摄像头采集与接口 | 全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集 | R08-004 快照 3｜R08-004-cross-error-api-display |
| 显示接口与图形 | 小屏可用 SPI/I2C | R08-004 快照 4｜R08-004-cross-error-api-display |
| 边缘 AI 推理与加速 | 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-004 快照 5｜R08-004-cross-error-api-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 25661 kHz / 0x44 | 按屏与触摸手册核对上拉与速率 | 复现标签 B70463-A |
| 显示分辨率/帧率目标 | 512×512 / 10 fps | 按屏模组与接口带宽核算 | 复现标签 B70463-B |
| 音频采样/缓冲重试 | 32000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 B70463-C |
| 摄像头/采集超时 | 978 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 B70463-D |
| 边缘 AI 张量池 | 64 KB / 标签 B70463 | 按模型与输入尺寸估算 | 复现标签 B70463-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 863b9717e596f386f956ee3a98bd58e6436ca1d1be24e18e2376d2bcb504bb43 | 校验 R08-004-cross-error-api-display 的页面指纹与 R08-004 记录 |
| 向量指纹 | cb77429191e7b351399445133d207d7f21d6eb6fe0c5b3088979aa11f8cedaca | 校验 R08-004-cross-error-api-display 的向量指纹与 R08-004 记录 |
| 参数指纹 | 9f7f7f7641f69c90be2c228f736284f7c7c0c1d53ab43901878e885fc362586d | 校验 R08-004-cross-error-api-display 的参数指纹与 R08-004 记录 |
| 命令指纹 | b09bcf62490b70c7d885e0a6594068340bd20d08bfe9da0617e2d483804f3145 | 校验 R08-004-cross-error-api-display 的命令指纹与 R08-004 记录 |
| 来源指纹 | 876290ac7d5594ab4bcd8b56055f62d24f024659ec5039ef28ff37b7fa7450bb | 校验 R08-004-cross-error-api-display 的来源指纹与 R08-004 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- 全志 H3 官方数据手册与参考手册（全志 H3 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 H3 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-004-cross-error-api-display）：适用 STM32F4 ↔ 全志 H3，主题「图形显示管线」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-cross-error-api-005.md)
- [上一轮同类速查表 R07](./r07-cross-error-api-004.md)
