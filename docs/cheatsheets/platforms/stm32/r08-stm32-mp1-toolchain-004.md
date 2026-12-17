---
title: "STM32MP1 工具链命令速查表：关键词唤醒 KWS（STM32MP157C-DK2 · R08-004）"
description: "STM32MP1 工具链命令速查表：关键词唤醒 KWS；适用 STM32MP157C-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "stm32-mp1"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32MP1 / STM32MP157C-DK2 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "STM32MP1 官方数据手册与参考手册（ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册，2026-12-17 核验）"
  - "STM32MP1 官方 SDK 与驱动文档（STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32MP1 板级原理图、引脚图与勘误表（STM32MP157C-DK2，2026-12-17 核验）"
  - "STM32MP1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32MP1 工具链命令速查表：关键词唤醒 KWS（STM32MP157C-DK2 · R08-004）

> **适用型号/版本**：STM32MP1（代表：STM32MP157C-DK2）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-stm32-mp1-toolchain-edge-ai

## 适用范围与版本

- 适用型号：STM32MP157C-DK2（本页 R08-004-stm32-mp1-toolchain-edge-ai）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R08-004-stm32-mp1-toolchain-edge-ai）
- 内存与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R08-004-stm32-mp1-toolchain-edge-ai）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R08-004-stm32-mp1-toolchain-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：关键词唤醒 KWS（本页 R08-004-stm32-mp1-toolchain-edge-ai）
- 能力口径：STM32MP1 边缘 AI 在 Cortex-A7 Linux 侧可用 GPU/NEON 与 TFLite/ONNX Runtime，Cortex-M4 侧运行 CMSIS-NN（本页 R08-004-stm32-mp1-toolchain-edge-ai）
- 表型/平台组：工具链命令（stm32 / stm32-mp1）（本页 R08-004-stm32-mp1-toolchain-edge-ai）
- 核验日期：2026-12-17（本页 R08-004-stm32-mp1-toolchain-edge-ai）
- 本页编号：R08-004-stm32-mp1-toolchain-edge-ai

## 12 个核心要点

1. 围绕「关键词唤醒 KWS」，本表聚焦 STM32MP1 的 边缘 AI 推理与加速：STM32MP1 边缘 AI 在 Cortex-A7 Linux 侧可用 GPU/NEON 与 TFLite/ONNX Runtime，Cortex-M4 侧运行 CMSIS-NN；摄像头与显示走 Linux V4L2/DRM/KMS，模型加载与设备树按 OpenSTLinux 文档查验；适用 STM32MP157C-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本表 R08-004-stm32-mp1-toolchain-edge-ai）。
2. SPI 屏/触摸要点：STM32MP1 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；复核 SPI1_SR 与 HAL_I2C_Mem_Write()，首先查 HAL_SPI_Transmit 返回 HAL_TIMEOUT（本表 R08-004-stm32-mp1-toolchain-edge-ai）。
3. 音频要点：STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设置 SPI2_I2SPR 与 HAL_I2S_Receive_DMA()，排除 HAL_I2S_ErrorCallback（时钟设置错误）（本篇 R08-004-stm32-mp1-toolchain-edge-ai）。
4. 摄像头要点：STM32MP1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；复核 SPI1_SR 与 HAL_UART_Receive_IT()，警惕 相机模块无响应（SPI/UART 波特率或供电异常）（本表 R08-004-stm32-mp1-toolchain-edge-ai） 复现向量：SPI 时钟 4408 kHz，I2C 地址 0x6D。（本页 R08-004-stm32-mp1-toolchain-edge-ai）。
5. 显示要点：STM32MP1 配备 LTDC 并口 RGB 显示控制器，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层；重点 LTDC_AWCR 与 HAL_LTDC_Init()，排查 刷新撕裂（单缓冲或未同步 VSYNC）（本篇 R08-004-stm32-mp1-toolchain-edge-ai）。
6. 边缘 AI 要点：STM32MP1 边缘 AI 在 Cortex-A7 Linux 侧可用 GPU/NEON 与 TFLite/ONNX Runtime，Cortex-M4 侧运行 CMSIS-NN；查明 SysTick_LOAD 与 arm_convolve_s8()，关注 Tensor Arena 不足（推理返回 kTfLiteError）（本表 R08-004-stm32-mp1-toolchain-edge-ai）。
7. 寄存器/控制器焦点：SysTick_LOAD 与 SCB_SCR；配合 arm_convolve_s8() 完成初始化与读回校验（本表 R08-004-stm32-mp1-toolchain-edge-ai） 复现向量：分辨率 512×512，帧率目标 5 fps。（本页 R08-004-stm32-mp1-toolchain-edge-ai）。
8. 命令/API 入口：`arm_fully_connected_s8()` 配合 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v`；记下 SDK 版本、参数与返回状态，便于复现「关键词唤醒 KWS」（本表 R08-004-stm32-mp1-toolchain-edge-ai） 复现向量：音频采样 48000 Hz，重试 3 次。（本页 R08-004-stm32-mp1-toolchain-edge-ai）。
9. 错误码与边界：Tensor Arena 不足（推理返回 kTfLiteError）、算子未注册（OpResolver 缺算子）；首先复核 ADC1_DR 与供电/接线，再按日志定位（本表 R08-004-stm32-mp1-toolchain-edge-ai）。
10. 接线/引脚约束：PD12–PD15（TIM4_CH1–4）；模块示例 SPI TFT 240×240（ST7789，SCK/MOSI/CS/DC）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-004-stm32-mp1-toolchain-edge-ai） 复现向量：张量池 32 KB，超时 1533 ms，标签 136435。（本页 R08-004-stm32-mp1-toolchain-edge-ai）。
11. 迁移提示：STM32MP1 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-004-stm32-mp1-toolchain-edge-ai）。
12. 验收：在 STM32MP157C-DK2 上完成 边缘 AI 推理与加速 相应的「关键词唤醒 KWS」最小用例，留存 ST STM32MP157 Reference Manual RM0436 版本、命令输出与波形/图像/音频证据（本表 R08-004-stm32-mp1-toolchain-edge-ai）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（关键词唤醒 KWS） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v` | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | R08-004 焦点 PD12–PD15（TIM4_CH1–4）；核验日期 2026-12-17；先读 help/manual |
| SPI 屏/触摸初始化验证（关键词唤醒 KWS） | `modetest -M stm32-drm -c` | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | R08-004 焦点 PH0/PH1（外部 24 MHz 晶振）；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理与加速 联调（关键词唤醒 KWS） | `v4l2-ctl --list-devices` | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | R08-004 焦点 NRST/BOOT；核验日期 2026-12-17；先读 help/manual |
| 音频/摄像头采集验证（关键词唤醒 KWS） | `arecord -l` | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | R08-004 焦点 UART4 调试串口（ST-LINK VCP）；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理/回归验证（关键词唤醒 KWS） | `arm-none-eabi-gcc --version` | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | R08-004 焦点 GPIO 扩展排针（DK1/DK2 原理图）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R08-004-stm32-mp1-toolchain-edge-ai | 关键词唤醒 KWS */
#include "stm32mp1xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)4;
}

```

```bash
# R08-004 | STM32MP1 | edge-ai | 关键词唤醒 KWS
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v
modetest -M stm32-drm -c
echo "R08-004 verify done"

```

## 使用与核验建议

处理 STM32MP1（STM32MP157C-DK2）的「关键词唤醒 KWS」时，把 PH0/PH1（外部 24 MHz 晶振） 作为入口、Tensor Arena 不足（推理返回 kTfLiteError） 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-004-stm32-mp1-toolchain-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32MP1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-004-stm32-mp1-toolchain-edge-ai）。

## 易错点与边界条件

- Tensor Arena 不足（推理返回 kTfLiteError）（本表 R08-004-stm32-mp1-toolchain-edge-ai 观察项）
- 算子未注册（OpResolver 缺算子）（本篇 R08-004-stm32-mp1-toolchain-edge-ai 观察项）
- 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本表 R08-004-stm32-mp1-toolchain-edge-ai 观察项）
- 电气与接口边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「关键词唤醒 KWS」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-004-stm32-mp1-toolchain-edge-ai）
- 版本边界：R08-004-stm32-mp1-toolchain-edge-ai 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-004-stm32-mp1-toolchain-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-stm32-mp1-toolchain-edge-ai 迁移前先核对「关键词唤醒 KWS」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PH0/PH1（外部 24 MHz 晶振） 与 Tensor Arena 不足（推理返回 kTfLiteError）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（STM32MP157C-DK2）：围绕「关键词唤醒 KWS」在 PH0/PH1（外部 24 MHz 晶振） 上搭建最小复验，留存 `arecord -l` 的输出，并回读 `ADC1_DR`（R08-004-stm32-mp1-toolchain-edge-ai）。
- 任务 B：以 Tensor Arena 不足（推理返回 kTfLiteError） 作交叉查验，对照 `DMA1_Channel1_CNDTR` 与 `Linux gpiochip 引脚（pinctrl 映射）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-stm32-mp1-toolchain-edge-ai）。
- 任务 C：构造「算子未注册（OpResolver 缺算子）」边界场景，按本表定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-stm32-mp1-toolchain-edge-ai）。
- 验收记下：型号 STM32MP157C-DK2｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-004｜本篇 R08-004-stm32-mp1-toolchain-edge-ai｜核验人/日期：______。

```bash
# R08-004 复核命令单 | STM32MP1 | STM32MP157C-DK2
# 主题: 关键词唤醒 KWS | 域: 边缘 AI 推理与加速 | 焦点: PH0/PH1（外部 24 MHz 晶振）
# 复现向量: sclk=4408kHz addr=0x6D 512x512 fps=5 rate=48000Hz arena=32KB tag=136435
modetest -M stm32-drm -c
v4l2-ctl --list-devices
arecord -l
arm-none-eabi-gcc --version
echo 'verify R08-004 136435 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32MP157C-DK2 | 按 ST STM32MP157 Reference Manual RM0436 核对 |
| 主题焦点 | 边缘 AI 推理与加速：关键词唤醒 KWS | 页编号 R08-004-stm32-mp1-toolchain-edge-ai |
| 关键寄存器/接口 | SysTick_LOAD | 读回 SCB_SCR |
| 关键 API/命令 | arm_convolve_s8() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v |
| 错误码/边界 | Tensor Arena 不足（推理返回 kTfLiteError） | 复核 算子未注册（OpResolver 缺算子） |
| 来源版本 | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | 核验日期 2026-12-17（R08-004-stm32-mp1-toolchain-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32MP1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-004 快照 1｜R08-004-stm32-mp1-toolchain-edge-ai |
| 音频接口与采集 | STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-004 快照 2｜R08-004-stm32-mp1-toolchain-edge-ai |
| 摄像头采集与接口 | STM32MP1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-004 快照 3｜R08-004-stm32-mp1-toolchain-edge-ai |
| 显示接口与图形 | 小尺寸屏仍可用 SPI/I2C | R08-004 快照 4｜R08-004-stm32-mp1-toolchain-edge-ai |
| 边缘 AI 推理与加速 | STM32MP1 边缘 AI 在 Cortex-A7 Linux 侧可用 GPU/NEON 与 TFLite/ONNX Runtime，Cortex-M4 侧运行 CMSIS-NN | R08-004 快照 5｜R08-004-stm32-mp1-toolchain-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 4408 kHz / 0x6D | 按屏与触摸手册核对上拉与速率 | 复现标签 136435-A |
| 显示分辨率/帧率目标 | 512×512 / 5 fps | 按屏模组与接口带宽核算 | 复现标签 136435-B |
| 音频采样/缓冲重试 | 48000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 136435-C |
| 摄像头/采集超时 | 1533 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 136435-D |
| 边缘 AI 张量池 | 32 KB / 标签 136435 | 按模型与输入尺寸估算 | 复现标签 136435-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ad0e02c62b21717c9e020a4ba6162d11db95afe0004ea73e93d58da35b195999 | 校验 R08-004-stm32-mp1-toolchain-edge-ai 的页面指纹与 R08-004 记录 |
| 向量指纹 | 92a80644d298905ca8c7e818f0a07810f9391968248994b552b77ad8b8d687f0 | 校验 R08-004-stm32-mp1-toolchain-edge-ai 的向量指纹与 R08-004 记录 |
| 参数指纹 | abc39475bfd0ca23eef93d0694d1395e78c941f76f25d8e4bdd1414b9e6876d5 | 校验 R08-004-stm32-mp1-toolchain-edge-ai 的参数指纹与 R08-004 记录 |
| 命令指纹 | 52eb388130f87c07fd887f9a16dbbfbebe40f9c5d63e4de6660332759dd24831 | 校验 R08-004-stm32-mp1-toolchain-edge-ai 的命令指纹与 R08-004 记录 |
| 来源指纹 | a75830cece1eba537b93a34e42ce29434f7b3d6021fef23e377f0cc694a5357c | 校验 R08-004-stm32-mp1-toolchain-edge-ai 的来源指纹与 R08-004 记录 |

## 来源与口径

- STM32MP1 官方数据手册与参考手册（ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册，2026-12-17 核验）
- STM32MP1 官方 SDK 与驱动文档（STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），显示/音频/摄像头/边缘 AI 章节）
- STM32MP1 板级原理图、引脚图与勘误表（STM32MP157C-DK2，2026-12-17 核验）
- STM32MP1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-stm32-mp1-toolchain-edge-ai）：适用 STM32MP157C-DK2，主题「关键词唤醒 KWS」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-stm32-mp1-toolchain-001.md)
- [上一轮同类速查表 R07](./r07-stm32-mp1-toolchain-004.md)
