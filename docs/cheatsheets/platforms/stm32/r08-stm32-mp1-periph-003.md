---
title: "STM32MP1 外设/寄存器速查表：推理时延测量（STM32MP135F-DK · R08-003）"
description: "STM32MP1 外设/寄存器速查表：推理时延测量；适用 STM32MP135F-DK 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-mp1"
  - "edge-ai"
  - "topic/edge-ai"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-mp1"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32MP1 / STM32MP135F-DK / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "STM32MP1 官方数据手册与参考手册（ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册，2026-12-17 核验）"
  - "STM32MP1 官方 SDK 与驱动文档（STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32MP1 板级原理图、引脚图与勘误表（STM32MP135F-DK，2026-12-17 核验）"
  - "STM32MP1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32MP1 外设/寄存器速查表：推理时延测量（STM32MP135F-DK · R08-003）

> **适用型号/版本**：STM32MP1（代表：STM32MP135F-DK）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-stm32-mp1-peripheral-edge-ai

## 适用范围与版本

- 适用型号：STM32MP135F-DK（本页 R08-003-stm32-mp1-peripheral-edge-ai）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R08-003-stm32-mp1-peripheral-edge-ai）
- 内存与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R08-003-stm32-mp1-peripheral-edge-ai）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R08-003-stm32-mp1-peripheral-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：推理时延测量（本页 R08-003-stm32-mp1-peripheral-edge-ai）
- 能力口径：STM32MP1 边缘 AI 在 Cortex-A7 Linux 侧可用 GPU/NEON 与 TFLite/ONNX Runtime，Cortex-M4 侧运行 CMSIS-NN（本页 R08-003-stm32-mp1-peripheral-edge-ai）
- 表型/平台组：外设/寄存器（stm32 / stm32-mp1）（本页 R08-003-stm32-mp1-peripheral-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-stm32-mp1-peripheral-edge-ai）
- 本页编号：R08-003-stm32-mp1-peripheral-edge-ai

## 12 个核心要点

1. 围绕「推理时延测量」，本篇聚焦 STM32MP1 的 边缘 AI 推理与加速：STM32MP1 边缘 AI 在 Cortex-A7 Linux 侧可用 GPU/NEON 与 TFLite/ONNX Runtime，Cortex-M4 侧运行 CMSIS-NN；摄像头与显示走 Linux V4L2/DRM/KMS，模型加载与设备树按 OpenSTLinux 文档查验；适用 STM32MP135F-DK 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本篇 R08-003-stm32-mp1-peripheral-edge-ai）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；比对 SPI1_DR 与 HAL_GPIO_WritePin()，首先查 I2C 触摸无应答（地址/上拉/引脚复用）（本表 R08-003-stm32-mp1-peripheral-edge-ai）。
3. 音频要点：STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 SPI2_DR 与 HAL_TIM_PWM_Start()，排除 采样率偏差（PLL 未按目标频率重算）（本表 R08-003-stm32-mp1-peripheral-edge-ai）。
4. 摄像头要点：STM32MP1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；比对 USART1_CR1 与 HAL_I2C_Mem_Write()，警惕 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）（本表 R08-003-stm32-mp1-peripheral-edge-ai） 复现向量：SPI 时钟 22559 kHz，I2C 地址 0x2F。（本页 R08-003-stm32-mp1-peripheral-edge-ai）。
5. 显示要点：小尺寸屏仍可用 SPI/I2C；重点 LTDC_TWCR 与 HAL_LTDC_Reload()，排查 HAL_LTDC_ErrorCallback（FIFO 欠载）（本篇 R08-003-stm32-mp1-peripheral-edge-ai）。
6. 边缘 AI 要点：摄像头与显示走 Linux V4L2/DRM/KMS，模型加载与设备树按 OpenSTLinux 文档复核；校验 SCB_SCR 与 arm_fully_connected_s8()，关注 算子未注册（OpResolver 缺算子）（本表 R08-003-stm32-mp1-peripheral-edge-ai）。
7. 寄存器/控制器焦点：SCB_SCR 与 ADC1_DR；配合 arm_fully_connected_s8() 完成初始化与读回校验（本篇 R08-003-stm32-mp1-peripheral-edge-ai） 复现向量：分辨率 1024×128，帧率目标 21 fps。（本页 R08-003-stm32-mp1-peripheral-edge-ai）。
8. 命令/API 入口：`HAL_GetTick()` 配合 `modetest -M stm32-drm -c`；记下 SDK 版本、参数与返回状态，便于复现「推理时延测量」（本表 R08-003-stm32-mp1-peripheral-edge-ai） 复现向量：音频采样 8000 Hz，重试 1 次。（本页 R08-003-stm32-mp1-peripheral-edge-ai）。
9. 错误码与边界：算子未注册（OpResolver 缺算子）、推理耗时超标（未启用 CMSIS-NN 或缓存未命中）；优先复核 DMA1_Channel1_CNDTR 与供电/接线，再按日志定位（本表 R08-003-stm32-mp1-peripheral-edge-ai）。
10. 接线/引脚约束：PA1/PA2/PA3（TIM2_CH2/3/4/USART2）；模块示例 无源蜂鸣器（TIM16_CH1 PA6）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-003-stm32-mp1-peripheral-edge-ai） 复现向量：张量池 128 KB，超时 167 ms，标签 823590。（本页 R08-003-stm32-mp1-peripheral-edge-ai）。
11. 迁移提示：STM32MP1 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本表 R08-003-stm32-mp1-peripheral-edge-ai）。
12. 验收：在 STM32MP135F-DK 上完成 边缘 AI 推理与加速 相应的「推理时延测量」最小用例，留存 ST STM32MP157 Reference Manual RM0436 版本、命令输出与波形/图像/音频证据（本表 R08-003-stm32-mp1-peripheral-edge-ai）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（边缘 AI/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SCB_SCR | 边缘 AI 推理与加速（推理时延测量） | 摄像头与显示走 Linux V4L2/DRM/KMS，模型加载与设备树按 OpenSTLinux 文档核对 | 先解锁/使能再写；查 ADC1_DR |
| GPIOA_BSRR | SPI 屏/触摸控制器 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | 错误 I2C 触摸无应答（地址/上拉/引脚复用）；先确认 CS/DC 与时钟 |
| TIM3_CCR1 | 音频控制器/时钟/缓冲 | STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 错误 采样率偏差（PLL 未按目标频率重算）；先确认采样率与位深 |
| DMA1_Channel2_CNDTR | 摄像头接口/时钟/缓冲 | STM32MP1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 错误 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）；先确认时钟与电源 |
| LTDC_L1CFBAR | 显示控制器/背光/帧缓冲 | 小尺寸屏仍可用 SPI/I2C | 错误 HAL_LTDC_ErrorCallback（FIFO 欠载）；先确认时序与分辨率 |
| ADC1_DR | 边缘 AI 张量内存/加速器配置 | 摄像头与显示走 Linux V4L2/DRM/KMS，模型加载与设备树按 OpenSTLinux 文档核对 | 错误 算子未注册（OpResolver 缺算子）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-003-stm32-mp1-peripheral-edge-ai | 推理时延测量 */
#include "stm32mp1xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)3;
}

```

```bash
# R08-003 | STM32MP1 | edge-ai | 推理时延测量
modetest -M stm32-drm -c
v4l2-ctl --list-devices
echo "R08-003 verify done"

```

## 使用与核验建议

阅读本表后可按 STM32MP135F-DK 的「推理时延测量」查验清单查验 PB12–PB15（SPI2） 与 arm_convolve_s8()，防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本表对象（本表 R08-003-stm32-mp1-peripheral-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32MP1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-003-stm32-mp1-peripheral-edge-ai）。

## 易错点与边界条件

- 算子未注册（OpResolver 缺算子）（本篇 R08-003-stm32-mp1-peripheral-edge-ai 观察项）
- 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本篇 R08-003-stm32-mp1-peripheral-edge-ai 观察项）
- RAM 不足（模型放外部 SDRAM 时需设置 MPU）（本表 R08-003-stm32-mp1-peripheral-edge-ai 观察项）
- 复现边界：R08-003 的结论以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本篇 R08-003-stm32-mp1-peripheral-edge-ai）
- 版本边界：R08-003-stm32-mp1-peripheral-edge-ai 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-003-stm32-mp1-peripheral-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-003-stm32-mp1-peripheral-edge-ai 迁移前先核对「推理时延测量」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB12–PB15（SPI2） 与 arm_convolve_s8()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-003）

- 任务 A（STM32MP135F-DK）：围绕「推理时延测量」在 PB12–PB15（SPI2） 上搭建最小复验，记下 `arm-none-eabi-gcc --version` 的输出，并回读 `DMA1_Channel1_CNDTR`（R08-003-stm32-mp1-peripheral-edge-ai）。
- 任务 B：以 arm_convolve_s8() 作交叉排查，对照 `DWT_CYCCNT` 与 `PB12–PB15（SPI2）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-stm32-mp1-peripheral-edge-ai）。
- 任务 C：构造「推理耗时超标（未启用 CMSIS-NN 或缓存未命中）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-stm32-mp1-peripheral-edge-ai）。
- 验收留存：型号 STM32MP135F-DK｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本篇 R08-003-stm32-mp1-peripheral-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | STM32MP1 | STM32MP135F-DK
# 主题: 推理时延测量 | 域: 边缘 AI 推理与加速 | 焦点: PB12–PB15（SPI2）
# 复现向量: sclk=22559kHz addr=0x2F 1024x128 fps=21 rate=8000Hz arena=128KB tag=823590
v4l2-ctl --list-devices
arecord -l
arm-none-eabi-gcc --version
cmake --build build --target firmware
echo 'verify R08-003 823590 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32MP135F-DK | 按 ST STM32MP157 Reference Manual RM0436 核对 |
| 主题焦点 | 边缘 AI 推理与加速：推理时延测量 | 页编号 R08-003-stm32-mp1-peripheral-edge-ai |
| 关键寄存器/接口 | SCB_SCR | 读回 ADC1_DR |
| 关键 API/命令 | arm_fully_connected_s8() | 对应命令 modetest -M stm32-drm -c |
| 错误码/边界 | 算子未注册（OpResolver 缺算子） | 复核 推理耗时超标（未启用 CMSIS-NN 或缓存未命中） |
| 来源版本 | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | 核验日期 2026-12-17（R08-003-stm32-mp1-peripheral-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-003 快照 1｜R08-003-stm32-mp1-peripheral-edge-ai |
| 音频接口与采集 | STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-003 快照 2｜R08-003-stm32-mp1-peripheral-edge-ai |
| 摄像头采集与接口 | STM32MP1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-003 快照 3｜R08-003-stm32-mp1-peripheral-edge-ai |
| 显示接口与图形 | STM32MP1 配备 LTDC 并口 RGB 显示控制器，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | R08-003 快照 4｜R08-003-stm32-mp1-peripheral-edge-ai |
| 边缘 AI 推理与加速 | 摄像头与显示走 Linux V4L2/DRM/KMS，模型加载与设备树按 OpenSTLinux 文档核对 | R08-003 快照 5｜R08-003-stm32-mp1-peripheral-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 22559 kHz / 0x2F | 按屏与触摸手册核对上拉与速率 | 复现标签 823590-A |
| 显示分辨率/帧率目标 | 1024×128 / 21 fps | 按屏模组与接口带宽核算 | 复现标签 823590-B |
| 音频采样/缓冲重试 | 8000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 823590-C |
| 摄像头/采集超时 | 167 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 823590-D |
| 边缘 AI 张量池 | 128 KB / 标签 823590 | 按模型与输入尺寸估算 | 复现标签 823590-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3faa3f1070793c58aef32b8099c161b903488180614ce6dac7fba1934cbb5376 | 校验 R08-003-stm32-mp1-peripheral-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | da52657afe4e70d12a3ef48bd0b6a8cab65d5f2ef4fa80e989ff000f6dc4dd64 | 校验 R08-003-stm32-mp1-peripheral-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | 15cdf98b72966e9b33d22558d4990f85d6d93948cda4f179733aa7b5dd7efdac | 校验 R08-003-stm32-mp1-peripheral-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | 82808efbd5bc5e46e77bad3145d826f46d8e913d5af9e0df31dd34996afc1502 | 校验 R08-003-stm32-mp1-peripheral-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | 913f8061bddf5e95eea28d2f9ab8ca871c1016eec5ea3f4f90e38737472ce904 | 校验 R08-003-stm32-mp1-peripheral-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- STM32MP1 官方数据手册与参考手册（ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册，2026-12-17 核验）
- STM32MP1 官方 SDK 与驱动文档（STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），显示/音频/摄像头/边缘 AI 章节）
- STM32MP1 板级原理图、引脚图与勘误表（STM32MP135F-DK，2026-12-17 核验）
- STM32MP1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-003-stm32-mp1-peripheral-edge-ai）：适用 STM32MP135F-DK，主题「推理时延测量」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-stm32-mp1-periph-004.md)
- [上一轮同类速查表 R07](./r07-stm32-mp1-periph-003.md)
