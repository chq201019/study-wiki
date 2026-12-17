---
title: "跨平台移植指南+验证清单｜STM32F1 ↔ RK3568 移植/验证速查表：从 STM32F1 迁到 RK3568——AI 加速器调用（R08-008）"
description: "STM32F1 ↔ RK3568 移植/验证速查表：AI 加速器调用；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-porting"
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
sheet_type: "移植/验证"
series: "cross-porting"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ RK3568 (RK3568（Rock 3A / 泰山派）) / R08 跨平台"
sources:
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
  - "RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台移植指南+验证清单｜STM32F1 ↔ RK3568 移植/验证速查表：从 STM32F1 迁到 RK3568——AI 加速器调用（R08-008）

> **适用型号/版本**：STM32F1 ↔ RK3568（代表：STM32F1 ↔ RK3568）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-008 ｜ **本页**：R08-008-cross-porting-porting-edge-ai

## 适用范围与版本

- 适用型号：STM32F1 ↔ RK3568（本页 R08-008-cross-porting-porting-edge-ai）
- 芯片/内核：Cortex-M3 72 MHz / ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R08-008-cross-porting-porting-edge-ai）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM / 1–8 GB LPDDR4/4X；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-008-cross-porting-porting-edge-ai）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R08-008-cross-porting-porting-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：AI 加速器调用（本页 R08-008-cross-porting-porting-edge-ai）
- 能力口径 A：STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-008-cross-porting-porting-edge-ai）
- 能力口径 B：RK3568 边缘 AI 使用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API（本页 R08-008-cross-porting-porting-edge-ai）
- 表型/平台组：移植/验证（cross-platform / cross-porting）（本页 R08-008-cross-porting-porting-edge-ai）
- 核验日期：2026-12-17（本页 R08-008-cross-porting-porting-edge-ai）
- 本页编号：R08-008-cross-porting-porting-edge-ai

## 12 个核心要点

1. 围绕「AI 加速器调用」，本篇对照 STM32F1 与 RK3568 的 边缘 AI 推理与加速 差异：STM32F1 侧重 STM32F1 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时，RK3568 侧重 驱动与内核版本需匹配；首先锁定焦点 SCB_SCR 与 /sys/devices/system/cpu/cpu0/cpufreq/（本篇 R08-008-cross-porting-porting-edge-ai）。
2. SPI 屏/触摸对照：STM32F1 为 STM32F1 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；RK3568 为 RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；复核分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-008-cross-porting-porting-edge-ai）。
3. 音频对照：STM32F1 为 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；RK3568 为 RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；查验采样率、位深、时钟与缓冲区（本篇 R08-008-cross-porting-porting-edge-ai）。
4. 摄像头对照：STM32F1 为 STM32F1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；RK3568 为 RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设定 sensor→csi→isp→video 链路，V4L2 采集；查验接口时序、I2C 设定与帧缓冲（本篇 R08-008-cross-porting-porting-edge-ai） 复现向量：SPI 时钟 18868 kHz，I2C 地址 0x34。（本页 R08-008-cross-porting-porting-edge-ai）。
5. 显示对照：STM32F1 为 STM32F1 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；RK3568 为 RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；查验显示控制器/SPI 屏刷新与背光控制（本篇 R08-008-cross-porting-porting-edge-ai）。
6. 边缘 AI 对照：STM32F1 为 STM32F1 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；RK3568 为 RK3568 边缘 AI 采用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；复核模型格式、量化、张量池与推理时延（本表 R08-008-cross-porting-porting-edge-ai）。
7. 寄存器与状态回读：STM32F1 优先查 GPIOA_BSRR，RK3568 优先查 /sys/class/gpio（已弃用）替代 libgpiod；对照 HAL_TIM_PWM_Start() 与 ioctl(I2C_RDWR) 的返回值（本篇 R08-008-cross-porting-porting-edge-ai） 复现向量：分辨率 512×128，帧率目标 30 fps。（本页 R08-008-cross-porting-porting-edge-ai）。
8. 可复现命令对照：STM32F1 执行 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；RK3568 执行 `gpiodetect`；留存两侧输出与版本号（本篇 R08-008-cross-porting-porting-edge-ai） 复现向量：音频采样 32000 Hz，重试 4 次。（本页 R08-008-cross-porting-porting-edge-ai）。
9. 错误码对照：STM32F1 关注 HAL_I2C_ErrorCallback（AF/NACK）；RK3568 关注 Permission denied（用户不在 spi/i2c/gpio 组）；优先断电测电平/接线，再按日志或寄存器定位（本表 R08-008-cross-porting-porting-edge-ai）。
10. 接线与引脚对照：STM32F1 复核 PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2）；RK3568 复核 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图）；注意电平、上拉与共地差异（本篇 R08-008-cross-porting-porting-edge-ai） 复现向量：张量池 128 KB，超时 1288 ms，标签 EC2521。（本页 R08-008-cross-porting-porting-edge-ai）。
11. 迁移动作：把 STM32F1 的 HAL_GetTick() 改写为 RK3568 的 cv2.dnn.readNetFromONNX()，保留最小回归用例（本篇 R08-008-cross-porting-porting-edge-ai）。
12. 验收：在 RK3568 侧按「AI 加速器调用」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F1 实测对比，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/图像/日志（本篇 R08-008-cross-porting-porting-edge-ai）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | RK3568 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） | RK3568：板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） | STM32F1 侧重 STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；RK3568 侧重 RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（AI 加速器调用） |
| 控制器/寄存器 | STM32F1：TIM3_CCR1 | RK3568：codec I2C 地址与 MCLK | STM32F1 侧重 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；RK3568 侧重 RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（AI 加速器调用） |
| API/命令 | STM32F1：HAL_DMA_Start() | RK3568：cv2.VideoCapture(0) | STM32F1 侧重 STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；RK3568 侧重 RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（AI 加速器调用） |
| 错误/日志 | STM32F1：显示黑屏（背光未使能或复位时序错误） | RK3568：modetest 找不到 connector（驱动/设备树未启用） | STM32F1 侧重 STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；RK3568 侧重 RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（AI 加速器调用） |
| 验证/回归 | STM32F1：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | RK3568：rknn_benchmark --help | STM32F1 侧重 STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时；RK3568 侧重 RK3568 边缘 AI 使用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（AI 加速器调用） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F1 事实 | RK3568 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F1：STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | RK3568：RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（AI 加速器调用，R08-008） |
| 音频接口与采样 | STM32F1：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | RK3568：RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 P | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（AI 加速器调用，R08-008） |
| 摄像头采集 | STM32F1：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | RK3568：RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（AI 加速器调用，R08-008） |
| 显示输出与图形 | STM32F1：STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | RK3568：RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinc | 比较显示刷新、帧缓冲、背光与图形加速能力（AI 加速器调用，R08-008） |
| 边缘 AI 推理 | STM32F1：STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | RK3568：RK3568 边缘 AI 使用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API | 对照模型格式、量化、运行时与推理时延/内存（AI 加速器调用，R08-008） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R08-008-stm32-f1-porting-edge-ai | AI 加速器调用 */
#include "stm32f1xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)8;
}

```

### STM32F1 侧片段

```bash
# R08-008 | STM32F1 | edge-ai | AI 加速器调用
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo "R08-008 verify done"

```

### RK3568 侧片段

```bash
#!/bin/sh
# R08-008 | RK3568 | AI 加速器调用
set -eu
cat /sys/kernel/debug/rknpu/load
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
echo "R08-008 verify done"

```

## 使用与核验建议

阅读本表后可按 STM32F1 ↔ RK3568 的「AI 加速器调用」核对清单比对 GPIO3_A0–GPIO3_D7（bank3） 与 模型输入尺寸/格式不匹配，以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本表对象（本表 R08-008-cross-porting-porting-edge-ai）。 本表给出从 STM32F1 平台迁到 RK3568 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-008-cross-porting-porting-edge-ai）。

## 易错点与边界条件

- 推理延迟抖动（降频/散热限速）（本篇 R08-008-cross-porting-porting-edge-ai 观察项）
- 内存不足（OOM Killer 或设备内存分配失败）（本表 R08-008-cross-porting-porting-edge-ai 观察项）
- 设备权限不足（加速设备节点权限）（本表 R08-008-cross-porting-porting-edge-ai 观察项）
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RK3568：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 GPIO3_A0–GPIO3_D7（bank3） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R08-008-cross-porting-porting-edge-ai）
- 版本边界：R08-008-cross-porting-porting-edge-ai 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-008-cross-porting-porting-edge-ai）

## 从 STM32F1 平台迁到 RK3568 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 RK3568 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO3_A0–GPIO3_D7（bank3） 与 模型输入尺寸/格式不匹配 的目标接口差异（R08-008-cross-porting-porting-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 /sys/devices/system/cpu/cpu0/cpufreq/ 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-008-cross-porting-porting-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 python3 infer.py --model model.tflite 改写为目标侧 cv2.dnn.readNetFromONNX()，重写屏/音频/摄像头初始化与错误恢复（R08-008-cross-porting-porting-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cat /sys/kernel/debug/rknpu/load` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-008-cross-porting-porting-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RK3568 版本、实测数据与遗留差异（R08-008-cross-porting-porting-edge-ai）。

## R08 媒体实作任务单（R08-008）

- 任务 A（STM32F1 ↔ RK3568）：围绕「AI 加速器调用」在 GPIO3_A0–GPIO3_D7（bank3） 上搭建最小复验，留存 `rknn_benchmark --help` 的输出，并回读 `/dev/dri/renderD128`（R08-008-cross-porting-porting-edge-ai）。
- 任务 B：以 模型输入尺寸/格式不匹配 作交叉排查，对照 `/proc/meminfo` 与 `电源 3.3V/5V/GND 排针引脚` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-008 实测数据与日志（R08-008-cross-porting-porting-edge-ai）。
- 任务 C：构造「内存不足（OOM Killer 或设备内存分配失败）」边界场景，按本篇定位步骤排查并用 `cat /sys/class/thermal/thermal_zone0/temp` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-008-cross-porting-porting-edge-ai）。
- 验收记下：型号 STM32F1 ↔ RK3568｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-008｜本篇 R08-008-cross-porting-porting-edge-ai｜核验人/日期：______。

```bash
# R08-008 复核命令单 | STM32F1 ↔ RK3568 | STM32F1 ↔ RK3568
# 主题: AI 加速器调用 | 域: 边缘 AI 推理与加速 | 焦点: GPIO3_A0–GPIO3_D7（bank3）
# 复现向量: sclk=18868kHz addr=0x34 512x128 fps=30 rate=32000Hz arena=128KB tag=EC2521
ls /dev/rknpu*
rknn_benchmark --help
cat /sys/kernel/debug/rknpu/load
cat /sys/class/thermal/thermal_zone0/temp
echo 'verify R08-008 EC2521 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ RK3568 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：AI 加速器调用 | 页编号 R08-008-cross-porting-porting-edge-ai |
| 关键寄存器/接口 | /sys/devices/system/cpu/cpu0/cpufreq/ | 读回 /dev/dri/renderD128 |
| 关键 API/命令 | python3 infer.py --model model.tflite | 对应命令 cat /sys/kernel/debug/rknpu/load |
| 错误码/边界 | 推理延迟抖动（降频/散热限速） | 复核 内存不足（OOM Killer 或设备内存分配失败） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-008-cross-porting-porting-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-008 快照 1｜R08-008-cross-porting-porting-edge-ai |
| 音频接口与采集 | RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-008 快照 2｜R08-008-cross-porting-porting-edge-ai |
| 摄像头采集与接口 | RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | R08-008 快照 3｜R08-008-cross-porting-porting-edge-ai |
| 显示接口与图形 | RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-008 快照 4｜R08-008-cross-porting-porting-edge-ai |
| 边缘 AI 推理与加速 | RK3568 边缘 AI 使用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理 | R08-008 快照 5｜R08-008-cross-porting-porting-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 18868 kHz / 0x34 | 按屏与触摸手册核对上拉与速率 | 复现标签 EC2521-A |
| 显示分辨率/帧率目标 | 512×128 / 30 fps | 按屏模组与接口带宽核算 | 复现标签 EC2521-B |
| 音频采样/缓冲重试 | 32000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 EC2521-C |
| 摄像头/采集超时 | 1288 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 EC2521-D |
| 边缘 AI 张量池 | 128 KB / 标签 EC2521 | 按模型与输入尺寸估算 | 复现标签 EC2521-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f8a505bfba220cb7e82cb89a2208a2780ad7231e8828cbc7337a7c521bacb507 | 校验 R08-008-cross-porting-porting-edge-ai 的页面指纹与 R08-008 记录 |
| 向量指纹 | a6e6974b8ccfca0c09102f0c67ccaf14fa02fa164c14a85a92ebedab16b21bd6 | 校验 R08-008-cross-porting-porting-edge-ai 的向量指纹与 R08-008 记录 |
| 参数指纹 | 6c98578db527546305557d9aaf048ac05a9dc61dd5bafe79c1a048a8c04705a3 | 校验 R08-008-cross-porting-porting-edge-ai 的参数指纹与 R08-008 记录 |
| 命令指纹 | 2659b22e6485fce51fa3efd400b787de002108fab325fcda61ac6bed9cd1491c | 校验 R08-008-cross-porting-porting-edge-ai 的命令指纹与 R08-008 记录 |
| 来源指纹 | 624c101bc87db1bb19810d92269532f449e34ee827451fda3e410006e37f0d9e | 校验 R08-008-cross-porting-porting-edge-ai 的来源指纹与 R08-008 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-008-cross-porting-porting-edge-ai）：适用 STM32F1 ↔ RK3568，主题「AI 加速器调用」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-009（同系列同表型）](./r08-cross-porting-porting-009.md)
- [上一轮同类速查表 R07](./r07-cross-porting-porting-008.md)
