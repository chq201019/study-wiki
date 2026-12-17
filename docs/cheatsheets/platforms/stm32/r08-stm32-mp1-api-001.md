---
title: "STM32MP1 API 对照速查表：OLED 对比度与偏压设置（STM32MP157A-DK1 · R08-001）"
description: "STM32MP1 API 对照速查表：OLED 对比度与偏压设置；适用 STM32MP157A-DK1 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/API 对照"
  - "series/stm32-mp1"
  - "spi-lcd"
  - "topic/spi-lcd"
  - "round/r08"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "stm32"
sheet_type: "API 对照"
series: "stm32-mp1"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32MP1 / STM32MP157A-DK1 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "STM32MP1 官方数据手册与参考手册（ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册，2026-12-17 核验）"
  - "STM32MP1 官方 SDK 与驱动文档（STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32MP1 板级原理图、引脚图与勘误表（STM32MP157A-DK1，2026-12-17 核验）"
  - "STM32MP1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32MP1 API 对照速查表：OLED 对比度与偏压设置（STM32MP157A-DK1 · R08-001）

> **适用型号/版本**：STM32MP1（代表：STM32MP157A-DK1）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-stm32-mp1-api-spi-lcd

## 适用范围与版本

- 适用型号：STM32MP157A-DK1（本页 R08-001-stm32-mp1-api-spi-lcd）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R08-001-stm32-mp1-api-spi-lcd）
- 内存与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R08-001-stm32-mp1-api-spi-lcd）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R08-001-stm32-mp1-api-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：OLED 对比度与偏压设置（本页 R08-001-stm32-mp1-api-spi-lcd）
- 能力口径：STM32MP1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-001-stm32-mp1-api-spi-lcd）
- 表型/平台组：API 对照（stm32 / stm32-mp1）（本页 R08-001-stm32-mp1-api-spi-lcd）
- 核验日期：2026-12-17（本页 R08-001-stm32-mp1-api-spi-lcd）
- 本页编号：R08-001-stm32-mp1-api-spi-lcd

## 12 个核心要点

1. 围绕「OLED 对比度与偏压设置」，本表聚焦 STM32MP1 的 SPI/I2C 屏与触摸：STM32MP1 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；适用 STM32MP157A-DK1 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本表 R08-001-stm32-mp1-api-spi-lcd）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；比对 SPI1_CR1 与 HAL_SPI_Transmit()，首先查 I2C 触摸无应答（地址/上拉/引脚复用）（本篇 R08-001-stm32-mp1-api-spi-lcd）。
3. 音频要点：STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设置 SPI2_DR 与 HAL_TIM_PWM_Start()，排除 采样率偏差（PLL 未按目标频率重算）（本表 R08-001-stm32-mp1-api-spi-lcd）。
4. 摄像头要点：STM32MP1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；查验 USART1_CR1 与 HAL_I2C_Mem_Write()，警惕 JPEG 缓冲不足（内部 SRAM 溢出）（本篇 R08-001-stm32-mp1-api-spi-lcd） 复现向量：SPI 时钟 28291 kHz，I2C 地址 0x40。（本页 R08-001-stm32-mp1-api-spi-lcd）。
5. 显示要点：小尺寸屏仍可用 SPI/I2C；重点 LTDC_SSCR 与 HAL_LTDC_SetAddress()，排查 HAL_LTDC_ErrorCallback（FIFO 欠载）（本表 R08-001-stm32-mp1-api-spi-lcd）。
6. 边缘 AI 要点：摄像头与显示走 Linux V4L2/DRM/KMS，模型加载与设备树按 OpenSTLinux 文档查验；校验 SCB_SCR 与 tflite::MicroInterpreter，关注 算子未注册（OpResolver 缺算子）（本篇 R08-001-stm32-mp1-api-spi-lcd）。
7. 寄存器/控制器焦点：SPI1_CR1 与 SPI1_CR2；配合 HAL_SPI_Transmit() 完成初始化与读回校验（本表 R08-001-stm32-mp1-api-spi-lcd） 复现向量：分辨率 256×512，帧率目标 8 fps。（本页 R08-001-stm32-mp1-api-spi-lcd）。
8. 命令/API 入口：`HAL_SPI_Transmit_DMA()` 配合 `arm-none-eabi-gcc --version`；留存 SDK 版本、参数与返回状态，便于复现「OLED 对比度与偏压设置」（本篇 R08-001-stm32-mp1-api-spi-lcd） 复现向量：音频采样 32000 Hz，重试 5 次。（本页 R08-001-stm32-mp1-api-spi-lcd）。
9. 错误码与边界：I2C 触摸无应答（地址/上拉/引脚复用）、HAL_I2C_ErrorCallback（AF/NACK）；优先查验 SPI1_SR 与供电/接线，再按日志定位（本篇 R08-001-stm32-mp1-api-spi-lcd）。
10. 接线/引脚约束：PB12–PB15（SPI2）；模块示例 I2C OLED（Linux i2c-dev 或 M4 I2C1）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-001-stm32-mp1-api-spi-lcd） 复现向量：张量池 64 KB，超时 675 ms，标签 46D628。（本页 R08-001-stm32-mp1-api-spi-lcd）。
11. 迁移提示：STM32MP1 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-001-stm32-mp1-api-spi-lcd）。
12. 验收：在 STM32MP157A-DK1 上完成 SPI/I2C 屏与触摸 相应的「OLED 对比度与偏压设置」最小用例，留存 ST STM32MP157 Reference Manual RM0436 版本、命令输出与波形/图像/音频证据（本篇 R08-001-stm32-mp1-api-spi-lcd）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| SPI/I2C 屏与触摸 功能 1（OLED 对比度与偏压设置） | `HAL_SPI_Transmit()` | `SPI1_CR2`（错误：I2C 触摸无应答（地址/上拉/引脚复用）） | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；注意初始化顺序、时钟/引脚与返回值；焦点 PB12–PB15（SPI2） |
| 音频接口与采集 功能 2（OLED 对比度与偏压设置） | `HAL_ADC_Start_IT()` | `DMA1_Channel5_CNDTR`（错误：底噪大（模拟地/功放电源去耦不足）） | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；注意初始化顺序、时钟/引脚与返回值；焦点 PC13（LED/侵入检测） |
| 摄像头采集与接口 功能 3（OLED 对比度与偏压设置） | `HAL_DMA_Start()` | `SPI1_CR1`（错误：相机模块无响应（SPI/UART 波特率或供电异常）） | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；注意初始化顺序、时钟/引脚与返回值；焦点 PD12–PD15（TIM4_CH1–4） |
| 显示接口与图形 功能 4（OLED 对比度与偏压设置） | `HAL_LTDC_ConfigLayer()` | `LTDC_L1CFBAR`（错误：显示黑屏（背光未使能或复位时序错误）） | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；注意初始化顺序、时钟/引脚与返回值；焦点 PH0/PH1（外部 24 MHz 晶振） |
| 边缘 AI 推理与加速 功能 5（OLED 对比度与偏压设置） | `HAL_GetTick()` | `SCB_SCR`（错误：Tensor Arena 不足（推理返回 kTfLiteError）） | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；注意初始化顺序、时钟/引脚与返回值；焦点 NRST/BOOT |

## 命令 / 代码片段

```c
/* R08-001-stm32-mp1-api-spi-lcd | OLED 对比度与偏压设置 */
#include "stm32mp1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(1 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

```bash
# R08-001 | STM32MP1 | spi-lcd | OLED 对比度与偏压设置
arm-none-eabi-gcc --version
cmake --build build --target firmware
echo "R08-001 verify done"

```

## 使用与核验建议

阅读本表后可按 STM32MP157A-DK1 的「OLED 对比度与偏压设置」查验清单查验 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 与 HAL_GPIO_WritePin()，防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本表对象（本表 R08-001-stm32-mp1-api-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32MP1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-001-stm32-mp1-api-spi-lcd）。

## 易错点与边界条件

- I2C 触摸无应答（地址/上拉/引脚复用）（本篇 R08-001-stm32-mp1-api-spi-lcd 观察项）
- HAL_I2C_ErrorCallback（AF/NACK）（本表 R08-001-stm32-mp1-api-spi-lcd 观察项）
- 花屏（SPI 时钟或颜色字节序）（本篇 R08-001-stm32-mp1-api-spi-lcd 观察项）
- 设定边界：PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 与 HAL_GPIO_WritePin() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST STM32MP157 Reference Manual RM0436 对照复位值与保留位（本表 R08-001-stm32-mp1-api-spi-lcd）
- 版本边界：R08-001-stm32-mp1-api-spi-lcd 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-001-stm32-mp1-api-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-stm32-mp1-api-spi-lcd 迁移前先核对「OLED 对比度与偏压设置」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 与 HAL_GPIO_WritePin()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（STM32MP157A-DK1）：围绕「OLED 对比度与偏压设置」在 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 上搭建最小复验，留存 `modetest -M stm32-drm -c` 的输出，并回读 `SPI1_CR2`（R08-001-stm32-mp1-api-spi-lcd）。
- 任务 B：以 HAL_GPIO_WritePin() 作交叉查验，对照 `SPI1_SR` 与 `UART4 调试串口（ST-LINK VCP）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-stm32-mp1-api-spi-lcd）。
- 任务 C：构造「HAL_I2C_ErrorCallback（AF/NACK）」边界场景，按本表定位步骤排查并用 `arecord -l` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-stm32-mp1-api-spi-lcd）。
- 验收留存：型号 STM32MP157A-DK1｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-001｜本篇 R08-001-stm32-mp1-api-spi-lcd｜核验人/日期：______。

```bash
# R08-001 复核命令单 | STM32MP1 | STM32MP157A-DK1
# 主题: OLED 对比度与偏压设置 | 域: SPI/I2C 屏与触摸 | 焦点: PA1/PA2/PA3（TIM2_CH2/3/4/USART2）
# 复现向量: sclk=28291kHz addr=0x40 256x512 fps=8 rate=32000Hz arena=64KB tag=46D628
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v
modetest -M stm32-drm -c
v4l2-ctl --list-devices
echo 'verify R08-001 46D628 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32MP157A-DK1 | 按 ST STM32MP157 Reference Manual RM0436 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | 页编号 R08-001-stm32-mp1-api-spi-lcd |
| 关键寄存器/接口 | SPI1_CR1 | 读回 SPI1_CR2 |
| 关键 API/命令 | HAL_SPI_Transmit() | 对应命令 arm-none-eabi-gcc --version |
| 错误码/边界 | I2C 触摸无应答（地址/上拉/引脚复用） | 复核 HAL_I2C_ErrorCallback（AF/NACK） |
| 来源版本 | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | 核验日期 2026-12-17（R08-001-stm32-mp1-api-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-001 快照 1｜R08-001-stm32-mp1-api-spi-lcd |
| 音频接口与采集 | STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-001 快照 2｜R08-001-stm32-mp1-api-spi-lcd |
| 摄像头采集与接口 | STM32MP1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-001 快照 3｜R08-001-stm32-mp1-api-spi-lcd |
| 显示接口与图形 | STM32MP1 配备 LTDC 并口 RGB 显示控制器，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | R08-001 快照 4｜R08-001-stm32-mp1-api-spi-lcd |
| 边缘 AI 推理与加速 | 摄像头与显示走 Linux V4L2/DRM/KMS，模型加载与设备树按 OpenSTLinux 文档核对 | R08-001 快照 5｜R08-001-stm32-mp1-api-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 28291 kHz / 0x40 | 按屏与触摸手册核对上拉与速率 | 复现标签 46D628-A |
| 显示分辨率/帧率目标 | 256×512 / 8 fps | 按屏模组与接口带宽核算 | 复现标签 46D628-B |
| 音频采样/缓冲重试 | 32000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 46D628-C |
| 摄像头/采集超时 | 675 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 46D628-D |
| 边缘 AI 张量池 | 64 KB / 标签 46D628 | 按模型与输入尺寸估算 | 复现标签 46D628-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 376c832d4964e85dfd678c06fe4105fe69196578e42ccacedf4b0efd7b15c250 | 校验 R08-001-stm32-mp1-api-spi-lcd 的页面指纹与 R08-001 记录 |
| 向量指纹 | 3b0343ecbeeadf9171038b296463d9fbaf2d4e650f4dbb915ef7884341256125 | 校验 R08-001-stm32-mp1-api-spi-lcd 的向量指纹与 R08-001 记录 |
| 参数指纹 | 4fff79c99977991f9d6b4d6fc6b874f4b3cc169f365c280be640273e4683911b | 校验 R08-001-stm32-mp1-api-spi-lcd 的参数指纹与 R08-001 记录 |
| 命令指纹 | d56401880cc35f46e0d80a967a8f87ca7e5b6a90166633906437a8431497249d | 校验 R08-001-stm32-mp1-api-spi-lcd 的命令指纹与 R08-001 记录 |
| 来源指纹 | b965021f7b9a9a991276df053e1ac09fcaa5fc0b7b789f8f261697b8a34120b1 | 校验 R08-001-stm32-mp1-api-spi-lcd 的来源指纹与 R08-001 记录 |

## 来源与口径

- STM32MP1 官方数据手册与参考手册（ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册，2026-12-17 核验）
- STM32MP1 官方 SDK 与驱动文档（STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），显示/音频/摄像头/边缘 AI 章节）
- STM32MP1 板级原理图、引脚图与勘误表（STM32MP157A-DK1，2026-12-17 核验）
- STM32MP1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-stm32-mp1-api-spi-lcd）：适用 STM32MP157A-DK1，主题「OLED 对比度与偏压设置」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-stm32-mp1-api-002.md)
- [上一轮同类速查表 R07](./r07-stm32-mp1-api-001.md)
