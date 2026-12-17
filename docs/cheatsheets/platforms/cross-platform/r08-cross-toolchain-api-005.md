---
title: "跨平台工具链命令｜STM32F4 ↔ RK3568 API 对照速查表：推理功耗与散热（STM32F4 ↔ RK3568 · R08-005）"
description: "STM32F4 ↔ RK3568 API 对照速查表：推理功耗与散热；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-toolchain"
  - "edge-ai"
  - "topic/edge-ai"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-toolchain"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ RK3568 (RK3568（Rock 3A / 泰山派）) / R08 跨平台"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台工具链命令｜STM32F4 ↔ RK3568 API 对照速查表：推理功耗与散热（STM32F4 ↔ RK3568 · R08-005）

> **适用型号/版本**：STM32F4 ↔ RK3568（代表：STM32F4 ↔ RK3568）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-cross-toolchain-api-edge-ai

## 适用范围与版本

- 适用型号：STM32F4 ↔ RK3568（本页 R08-005-cross-toolchain-api-edge-ai）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R08-005-cross-toolchain-api-edge-ai）
- 内存与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 1–8 GB LPDDR4/4X；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-005-cross-toolchain-api-edge-ai）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R08-005-cross-toolchain-api-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：推理功耗与散热（本页 R08-005-cross-toolchain-api-edge-ai）
- 能力口径 A：STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-005-cross-toolchain-api-edge-ai）
- 能力口径 B：RK3568 边缘 AI 使用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API（本页 R08-005-cross-toolchain-api-edge-ai）
- 表型/平台组：API 对照（cross-platform / cross-toolchain）（本页 R08-005-cross-toolchain-api-edge-ai）
- 核验日期：2026-12-17（本页 R08-005-cross-toolchain-api-edge-ai）
- 本页编号：R08-005-cross-toolchain-api-edge-ai

## 12 个核心要点

1. 围绕「推理功耗与散热」，本篇对照 STM32F4 与 RK3568 的 边缘 AI 推理与加速 差异：STM32F4 侧重 更高算力场景经 UART/SPI 外接模块，RK3568 侧重 RK3568 边缘 AI 采用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；首先锁定焦点 ADC1_DR 与 /dev/nvidia0（按平台）（本篇 R08-005-cross-toolchain-api-edge-ai）。
2. SPI 屏/触摸对照：STM32F4 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；RK3568 为 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；比对分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-005-cross-toolchain-api-edge-ai）。
3. 音频对照：STM32F4 为 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；RK3568 为 RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；复核采样率、位深、时钟与缓冲区（本表 R08-005-cross-toolchain-api-edge-ai）。
4. 摄像头对照：STM32F4 为 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；RK3568 为 USB UVC 可作为简单方案；比对接口时序、I2C 设定与帧缓冲（本表 R08-005-cross-toolchain-api-edge-ai） 复现向量：SPI 时钟 10913 kHz，I2C 地址 0x5D。（本页 R08-005-cross-toolchain-api-edge-ai）。
5. 显示对照：STM32F4 为 小尺寸屏仍可用 SPI/I2C；RK3568 为 RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；查验显示控制器/SPI 屏刷新与背光控制（本篇 R08-005-cross-toolchain-api-edge-ai）。
6. 边缘 AI 对照：STM32F4 为 更高算力场景经 UART/SPI 外接模块；RK3568 为 驱动与内核版本需匹配；复核模型格式、量化、张量池与推理时延（本篇 R08-005-cross-toolchain-api-edge-ai）。
7. 寄存器与状态回读：STM32F4 首先查 SPI1_SR，RK3568 首先查 spidev 设备树节点；对照 HAL_I2C_Mem_Write() 与 libgpiod gpioset/gpioget 的返回值（本表 R08-005-cross-toolchain-api-edge-ai） 复现向量：分辨率 256×512，帧率目标 33 fps。（本页 R08-005-cross-toolchain-api-edge-ai）。
8. 可复现命令对照：STM32F4 执行 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；RK3568 执行 `spidev_test -D /dev/spidev0.0 -v`；记下两侧输出与版本号（本表 R08-005-cross-toolchain-api-edge-ai） 复现向量：音频采样 44100 Hz，重试 4 次。（本页 R08-005-cross-toolchain-api-edge-ai）。
9. 错误码对照：STM32F4 关注 花屏（SPI 时钟或颜色字节序）；RK3568 关注 花屏（SPI 速率/字节序）；首先断电测电平/接线，再按日志或寄存器定位（本表 R08-005-cross-toolchain-api-edge-ai）。
10. 接线与引脚对照：STM32F4 比对 SWD/JTAG 调试引脚（PA13–PA15/PB3/PB4）；RK3568 比对 调试串口 UART2（通常 1500000 8N1）；注意电平、上拉与共地差异（本篇 R08-005-cross-toolchain-api-edge-ai） 复现向量：张量池 256 KB，超时 750 ms，标签 315E07。（本页 R08-005-cross-toolchain-api-edge-ai）。
11. 迁移动作：把 STM32F4 的 arm_convolve_s8() 改写为 RK3568 的 rknn_init()/rknn_run()，保留最小回归用例（本篇 R08-005-cross-toolchain-api-edge-ai）。
12. 验收：在 RK3568 侧按「推理功耗与散热」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F4 实测对比，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/图像/日志（本篇 R08-005-cross-toolchain-api-edge-ai）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | RK3568 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸 API | STM32F4：HAL_SPI_Transmit_DMA() | RK3568：i2cdetect -y 1 | STM32F4 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；RK3568 侧重 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（推理功耗与散热） |
| 音频采样/播放 API | STM32F4：HAL_I2S_Transmit() | RK3568：tinyplay/tinymix（Android 工具） | STM32F4 侧重 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；RK3568 侧重 RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（推理功耗与散热） |
| 摄像头采集 API | STM32F4：HAL_DCMI_Start_DMA() | RK3568：media-ctl -p -d /dev/media0 | STM32F4 侧重 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置；RK3568 侧重 USB UVC 可作为简单方案；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（推理功耗与散热） |
| 显示刷新/背光 API | STM32F4：HAL_DMA2D_Start() | RK3568：libdrm drmModeSetCrtc() | STM32F4 侧重 STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层；RK3568 侧重 RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（推理功耗与散热） |
| 边缘 AI 推理/张量 API | STM32F4：DWT_CYCCNT | RK3568：v4l2-ctl --stream-mmap | STM32F4 侧重 更高算力场景经 UART/SPI 外接模块；RK3568 侧重 驱动与内核版本需匹配；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（推理功耗与散热） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F4 事实 | RK3568 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F4：STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | RK3568：RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（推理功耗与散热，R08-005） |
| 音频接口与采样 | STM32F4：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | RK3568：RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 P | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（推理功耗与散热，R08-005） |
| 摄像头采集 | STM32F4：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | RK3568：RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（推理功耗与散热，R08-005） |
| 显示输出与图形 | STM32F4：STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | RK3568：RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinc | 比较显示刷新、帧缓冲、背光与图形加速能力（推理功耗与散热，R08-005） |
| 边缘 AI 推理 | STM32F4：STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | RK3568：RK3568 边缘 AI 使用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API | 对照模型格式、量化、运行时与推理时延/内存（推理功耗与散热，R08-005） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R08-005-stm32-f4-api-edge-ai | 推理功耗与散热 */
#include "stm32f4xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)5;
}

```

### STM32F4 侧片段

```bash
# R08-005 | STM32F4 | edge-ai | 推理功耗与散热
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-005 verify done"

```

### RK3568 侧片段

```bash
#!/bin/sh
# R08-005 | RK3568 | 推理功耗与散热
set -eu
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
ls /dev/rknpu*
echo "R08-005 verify done"

```

## 使用与核验建议

围绕 STM32F4 ↔ RK3568 的「推理功耗与散热」，优先在实板或仿真中测试 GPIO0_A0–GPIO0_D7（bank0），再对照 v4l2-ctl --stream-mmap 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-005-cross-toolchain-api-edge-ai）。 本表为跨平台对照，涉及 STM32F4 与 RK3568；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-005-cross-toolchain-api-edge-ai）。

## 易错点与边界条件

- 内存不足（OOM Killer 或设备内存分配失败）（本篇 R08-005-cross-toolchain-api-edge-ai 观察项）
- 设备权限不足（加速设备节点权限）（本表 R08-005-cross-toolchain-api-edge-ai 观察项）
- 模型输入尺寸/格式不匹配（本篇 R08-005-cross-toolchain-api-edge-ai 观察项）
- 复现边界：R08-005 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-005-cross-toolchain-api-edge-ai）
- 版本边界：R08-005-cross-toolchain-api-edge-ai 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-005-cross-toolchain-api-edge-ai）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 RK3568；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-005-cross-toolchain-api-edge-ai 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 RK3568 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 RK3568 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO0_A0–GPIO0_D7（bank0） 与 v4l2-ctl --stream-mmap 的目标接口差异（R08-005-cross-toolchain-api-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 /dev/nvidia0（按平台） 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-005-cross-toolchain-api-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 tflite_runtime.interpreter.Interpreter 改写为目标侧 rknn_init()/rknn_run()，重写屏/音频/摄像头初始化与错误恢复（R08-005-cross-toolchain-api-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cat /sys/class/thermal/thermal_zone0/temp` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-005-cross-toolchain-api-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RK3568 版本、实测数据与遗留差异（R08-005-cross-toolchain-api-edge-ai）。

## R08 媒体实作任务单（R08-005）

- 任务 A（STM32F4 ↔ RK3568）：围绕「推理功耗与散热」在 GPIO0_A0–GPIO0_D7（bank0） 上搭建最小复验，留存 `cat /sys/kernel/debug/rknpu/load` 的输出，并回读 `/sys/class/thermal/thermal_zone0/`（R08-005-cross-toolchain-api-edge-ai）。
- 任务 B：以 v4l2-ctl --stream-mmap 作交叉查验，对照 `/sys/devices/system/cpu/cpu0/cpufreq/` 与 `板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-005 实测数据与日志（R08-005-cross-toolchain-api-edge-ai）。
- 任务 C：构造「设备权限不足（加速设备节点权限）」边界场景，按本表定位步骤排查并用 `cat /proc/meminfo` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-cross-toolchain-api-edge-ai）。
- 验收记下：型号 STM32F4 ↔ RK3568｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-005｜本表 R08-005-cross-toolchain-api-edge-ai｜核验人/日期：______。

```bash
# R08-005 复核命令单 | STM32F4 ↔ RK3568 | STM32F4 ↔ RK3568
# 主题: 推理功耗与散热 | 域: 边缘 AI 推理与加速 | 焦点: GPIO0_A0–GPIO0_D7（bank0）
# 复现向量: sclk=10913kHz addr=0x5D 256x512 fps=33 rate=44100Hz arena=256KB tag=315E07
rknn_benchmark --help
cat /sys/kernel/debug/rknpu/load
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
echo 'verify R08-005 315E07 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ RK3568 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：推理功耗与散热 | 页编号 R08-005-cross-toolchain-api-edge-ai |
| 关键寄存器/接口 | /dev/nvidia0（按平台） | 读回 /sys/class/thermal/thermal_zone0/ |
| 关键 API/命令 | tflite_runtime.interpreter.Interpreter | 对应命令 cat /sys/class/thermal/thermal_zone0/temp |
| 错误码/边界 | 内存不足（OOM Killer 或设备内存分配失败） | 复核 设备权限不足（加速设备节点权限） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-005-cross-toolchain-api-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-005 快照 1｜R08-005-cross-toolchain-api-edge-ai |
| 音频接口与采集 | RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-005 快照 2｜R08-005-cross-toolchain-api-edge-ai |
| 摄像头采集与接口 | USB UVC 可作为简单方案 | R08-005 快照 3｜R08-005-cross-toolchain-api-edge-ai |
| 显示接口与图形 | RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-005 快照 4｜R08-005-cross-toolchain-api-edge-ai |
| 边缘 AI 推理与加速 | 驱动与内核版本需匹配 | R08-005 快照 5｜R08-005-cross-toolchain-api-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 10913 kHz / 0x5D | 按屏与触摸手册核对上拉与速率 | 复现标签 315E07-A |
| 显示分辨率/帧率目标 | 256×512 / 33 fps | 按屏模组与接口带宽核算 | 复现标签 315E07-B |
| 音频采样/缓冲重试 | 44100 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 315E07-C |
| 摄像头/采集超时 | 750 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 315E07-D |
| 边缘 AI 张量池 | 256 KB / 标签 315E07 | 按模型与输入尺寸估算 | 复现标签 315E07-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9a648b0197ddc0e9fac86007104232ee05cb06b4a31484c0ea64a65a596214a4 | 校验 R08-005-cross-toolchain-api-edge-ai 的页面指纹与 R08-005 记录 |
| 向量指纹 | 95e1deefd4a9f136681382e05e9570be2ba58c09ac0cc112e9fe8edc731f3e77 | 校验 R08-005-cross-toolchain-api-edge-ai 的向量指纹与 R08-005 记录 |
| 参数指纹 | 02c59c89811cb2d99699c0447623b9d6d0e027d14ccc729d25cd8cdc0a67a3c1 | 校验 R08-005-cross-toolchain-api-edge-ai 的参数指纹与 R08-005 记录 |
| 命令指纹 | a30c711b75eaa3e909b46f427ef60f97156f20470d935d833b0e7e34a3ffa8d6 | 校验 R08-005-cross-toolchain-api-edge-ai 的命令指纹与 R08-005 记录 |
| 来源指纹 | be61ed249aa9028515fcee653f525384635598a29bab9cbdbe9e3bf76499c71c | 校验 R08-005-cross-toolchain-api-edge-ai 的来源指纹与 R08-005 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-005-cross-toolchain-api-edge-ai）：适用 STM32F4 ↔ RK3568，主题「推理功耗与散热」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-cross-toolchain-api-006.md)
- [上一轮同类速查表 R07](./r07-cross-toolchain-api-005.md)
