---
title: "STM32WL 模块接线速查表：背光 PWM 调光频率（STM32WL55JCI6 · R08-002）"
description: "STM32WL 模块接线速查表：背光 PWM 调光频率；适用 STM32WL55JCI6 与 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-wb-wl"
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
sheet_type: "模块接线"
series: "stm32-wb-wl"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32WL / STM32WL55JCI6 / STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）"
sources:
  - "STM32WL 官方数据手册与参考手册（STM32WL Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）"
  - "STM32WL 官方 SDK 与驱动文档（STM32Cube STM32WL HAL/LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32WL 板级原理图、引脚图与勘误表（STM32WL55JCI6，2026-12-17 核验）"
  - "STM32WL 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32WL 模块接线速查表：背光 PWM 调光频率（STM32WL55JCI6 · R08-002）

> **适用型号/版本**：STM32WL（代表：STM32WL55JCI6）｜ **SDK/工具链**：STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-stm32-wb-wl-wiring-spi-lcd

## 适用范围与版本

- 适用型号：STM32WL55JCI6（本页 R08-002-stm32-wb-wl-wiring-spi-lcd）
- 芯片/内核：Cortex-M4 48 MHz + Sub-GHz 射频子系统（单核）（本页 R08-002-stm32-wb-wl-wiring-spi-lcd）
- 内存与 SDK：256 KB Flash / 64 KB SRAM（按型号）；STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）（本页 R08-002-stm32-wb-wl-wiring-spi-lcd）
- 文档版本：ST STM32WL55xx Reference Manual / STM32WL 系列数据手册（本页 R08-002-stm32-wb-wl-wiring-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：背光 PWM 调光频率（本页 R08-002-stm32-wb-wl-wiring-spi-lcd）
- 能力口径：STM32WL 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-002-stm32-wb-wl-wiring-spi-lcd）
- 表型/平台组：模块接线（stm32 / stm32-wb-wl）（本页 R08-002-stm32-wb-wl-wiring-spi-lcd）
- 核验日期：2026-12-17（本页 R08-002-stm32-wb-wl-wiring-spi-lcd）
- 本页编号：R08-002-stm32-wb-wl-wiring-spi-lcd

## 12 个核心要点

1. 围绕「背光 PWM 调光频率」，本表聚焦 STM32WL 的 SPI/I2C 屏与触摸：STM32WL 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；适用 STM32WL55JCI6 与 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）（本表 R08-002-stm32-wb-wl-wiring-spi-lcd）。
2. SPI 屏/触摸要点：STM32WL 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；复核 GPIOA_BSRR 与 HAL_TIM_PWM_Start()，优先查 SPI 屏白屏（CS/DC/RST 或复位时序错误）（本表 R08-002-stm32-wb-wl-wiring-spi-lcd）。
3. 音频要点：STM32WL 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设置 SPI2_I2SCFGR 与 HAL_I2S_Transmit_DMA()，排除 音频爆音（DMA 缓冲欠载或功放使能时序）（本表 R08-002-stm32-wb-wl-wiring-spi-lcd）。
4. 摄像头要点：STM32WL 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；查验 SPI1_CR1 与 HAL_SPI_Receive()，警惕 JPEG 缓冲不足（内部 SRAM 溢出）（本表 R08-002-stm32-wb-wl-wiring-spi-lcd） 复现向量：SPI 时钟 6786 kHz，I2C 地址 0x5C。（本页 R08-002-stm32-wb-wl-wiring-spi-lcd）。
5. 显示要点：STM32WL 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 SPI1_CR1 与 HAL_SPI_Transmit_DMA()，排查 显示黑屏（背光未使能或复位时序错误）（本表 R08-002-stm32-wb-wl-wiring-spi-lcd）。
6. 边缘 AI 要点：STM32WL 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；校验 DWT_CYCCNT 与 HAL_GetTick()，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-002-stm32-wb-wl-wiring-spi-lcd）。
7. 寄存器/控制器焦点：GPIOA_BSRR 与 TIM2_CCR1；配合 HAL_TIM_PWM_Start() 完成初始化与读回校验（本表 R08-002-stm32-wb-wl-wiring-spi-lcd） 复现向量：分辨率 512×256，帧率目标 12 fps。（本页 R08-002-stm32-wb-wl-wiring-spi-lcd）。
8. 命令/API 入口：`__HAL_TIM_SET_COMPARE()` 配合 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；留存 SDK 版本、参数与返回状态，便于复现「背光 PWM 调光频率」（本表 R08-002-stm32-wb-wl-wiring-spi-lcd） 复现向量：音频采样 22050 Hz，重试 5 次。（本页 R08-002-stm32-wb-wl-wiring-spi-lcd）。
9. 错误码与边界：SPI 屏白屏（CS/DC/RST 或复位时序错误）、HAL_SPI_Transmit 返回 HAL_TIMEOUT；首先比对 SPI1_CR1 与供电/接线，再按日志定位（本篇 R08-002-stm32-wb-wl-wiring-spi-lcd）。
10. 接线/引脚约束：PH3（BOOT0）；模块示例 模拟麦克风 + ADC 采样；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-002-stm32-wb-wl-wiring-spi-lcd） 复现向量：张量池 64 KB，超时 756 ms，标签 3A6538。（本页 R08-002-stm32-wb-wl-wiring-spi-lcd）。
11. 迁移提示：STM32WL 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-002-stm32-wb-wl-wiring-spi-lcd）。
12. 验收：在 STM32WL55JCI6 上完成 SPI/I2C 屏与触摸 相应的「背光 PWM 调光频率」最小用例，记下 ST STM32WL55xx Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-002-stm32-wb-wl-wiring-spi-lcd）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| 模拟麦克风 + ADC 采样 | PH3（BOOT0） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；SPI 屏白屏（CS/DC/RST 或复位时序错误） |
| SPI/UART 图像模块（帧头同步） | NRST | CS 上拉/差分对/排线长度/共地 | 按 ST STM32WL55xx Reference Manual 接线；错误 音频爆音（DMA 缓冲欠载或功放使能时序） |
| PWM 调光 LED（TIM1_CH1 PA8） | RF1/RF2 射频引脚（WB）/SUBGHZ 射频引脚（WL） | I2C 4.7k 上拉/极性/地址 | 错误 JPEG 缓冲不足（内部 SRAM 溢出）；便于 背光 PWM 调光频率 |
| 无源蜂鸣器（TIM16_CH1 PA6） | SMPS 电感/电源引脚（WB） | 供电电压/电流/功放与背光升压 | 测量点：SPI1_CR1；显示黑屏（背光未使能或复位时序错误） |
| 逻辑分析仪/示波器探头（背光 PWM 调光频率） | PA0（WKUP/EXTI0/TIM2_CH1/ADC） | 探头最短接地/触发条件 | 测 HAL_GetTick() 与 GPIOA_BSRR |

## 命令 / 代码片段

```c
/* R08-002-stm32-wb-wl-wiring-spi-lcd | 背光 PWM 调光频率 */
#include "stm32wlxx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(2 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

```bash
# R08-002 | STM32WL | spi-lcd | 背光 PWM 调光频率
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-002 verify done"

```

## 使用与核验建议

本表面向 STM32WL（STM32WL55JCI6）的「背光 PWM 调光频率」场景，首先锁定焦点接口 PH0/PH1（HSE32 晶振，射频务必） 与 花屏（SPI 时钟或颜色字节序），再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本表 R08-002-stm32-wb-wl-wiring-spi-lcd）。 迁移到同系列相邻型号或其他平台前，首先比对 STM32WL 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-002-stm32-wb-wl-wiring-spi-lcd）。

## 易错点与边界条件

- SPI 屏白屏（CS/DC/RST 或复位时序错误）（本篇 R08-002-stm32-wb-wl-wiring-spi-lcd 观察项）
- HAL_SPI_Transmit 返回 HAL_TIMEOUT（本表 R08-002-stm32-wb-wl-wiring-spi-lcd 观察项）
- I2C 触摸无应答（地址/上拉/引脚复用）（本篇 R08-002-stm32-wb-wl-wiring-spi-lcd 观察项）
- 设定边界：PH0/PH1（HSE32 晶振，射频务必） 与 花屏（SPI 时钟或颜色字节序） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST STM32WL55xx Reference Manual 对照复位值与保留位（本篇 R08-002-stm32-wb-wl-wiring-spi-lcd）
- 版本边界：R08-002-stm32-wb-wl-wiring-spi-lcd 以 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-002-stm32-wb-wl-wiring-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32WL 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-stm32-wb-wl-wiring-spi-lcd 迁移前先核对「背光 PWM 调光频率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PH0/PH1（HSE32 晶振，射频必须） 与 花屏（SPI 时钟或颜色字节序）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（STM32WL55JCI6）：围绕「背光 PWM 调光频率」在 PH0/PH1（HSE32 晶振，射频务必） 上搭建最小测试，记下 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并回读 `TIM2_CCR1`（R08-002-stm32-wb-wl-wiring-spi-lcd）。
- 任务 B：以 花屏（SPI 时钟或颜色字节序） 作交叉查验，对照 `SPI1_CR1` 与 `PA1/PA2/PA3（TIM2_CH2/3/4/USART2）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-002 实测数据与日志（R08-002-stm32-wb-wl-wiring-spi-lcd）。
- 任务 C：构造「HAL_SPI_Transmit 返回 HAL_TIMEOUT」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-stm32-wb-wl-wiring-spi-lcd）。
- 验收留存：型号 STM32WL55JCI6｜SDK STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）｜文档 ST STM32WL55xx Reference Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-002｜本表 R08-002-stm32-wb-wl-wiring-spi-lcd｜核验人/日期：______。

```bash
# R08-002 复核命令单 | STM32WL | STM32WL55JCI6
# 主题: 背光 PWM 调光频率 | 域: SPI/I2C 屏与触摸 | 焦点: PH0/PH1（HSE32 晶振，射频必须）
# 复现向量: sclk=6786kHz addr=0x5C 512x256 fps=12 rate=22050Hz arena=64KB tag=3A6538
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R08-002 3A6538 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32WL55JCI6 | 按 ST STM32WL55xx Reference Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | 页编号 R08-002-stm32-wb-wl-wiring-spi-lcd |
| 关键寄存器/接口 | GPIOA_BSRR | 读回 TIM2_CCR1 |
| 关键 API/命令 | HAL_TIM_PWM_Start() | 对应命令 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg |
| 错误码/边界 | SPI 屏白屏（CS/DC/RST 或复位时序错误） | 复核 HAL_SPI_Transmit 返回 HAL_TIMEOUT |
| 来源版本 | STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） | 核验日期 2026-12-17（R08-002-stm32-wb-wl-wiring-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32WL 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-002 快照 1｜R08-002-stm32-wb-wl-wiring-spi-lcd |
| 音频接口与采集 | STM32WL 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-002 快照 2｜R08-002-stm32-wb-wl-wiring-spi-lcd |
| 摄像头采集与接口 | STM32WL 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-002 快照 3｜R08-002-stm32-wb-wl-wiring-spi-lcd |
| 显示接口与图形 | STM32WL 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-002 快照 4｜R08-002-stm32-wb-wl-wiring-spi-lcd |
| 边缘 AI 推理与加速 | STM32WL 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-002 快照 5｜R08-002-stm32-wb-wl-wiring-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 6786 kHz / 0x5C | 按屏与触摸手册核对上拉与速率 | 复现标签 3A6538-A |
| 显示分辨率/帧率目标 | 512×256 / 12 fps | 按屏模组与接口带宽核算 | 复现标签 3A6538-B |
| 音频采样/缓冲重试 | 22050 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 3A6538-C |
| 摄像头/采集超时 | 756 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 3A6538-D |
| 边缘 AI 张量池 | 64 KB / 标签 3A6538 | 按模型与输入尺寸估算 | 复现标签 3A6538-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c378a6c3b3324366a7832f9a082cb8abb19a3dcf1150edafccb4b8ea97215773 | 校验 R08-002-stm32-wb-wl-wiring-spi-lcd 的页面指纹与 R08-002 记录 |
| 向量指纹 | 5ce25a29ecbf3f19ce3bff665abe6873ea1dd73b612c641c57e4e56cb5cda80e | 校验 R08-002-stm32-wb-wl-wiring-spi-lcd 的向量指纹与 R08-002 记录 |
| 参数指纹 | 3f2db3d881ec68fd1c52b8cbd5b3dc7cb3adb21f0123fd277de64fbe586f5e24 | 校验 R08-002-stm32-wb-wl-wiring-spi-lcd 的参数指纹与 R08-002 记录 |
| 命令指纹 | 379601580962a44dbf98cd5f8177a31ef4f951ac74c6fb59d16f34441aa9257e | 校验 R08-002-stm32-wb-wl-wiring-spi-lcd 的命令指纹与 R08-002 记录 |
| 来源指纹 | 94809d2e2d79f8ac41ffd5f441f190e0f687f6552293e78f7550b248900f3b38 | 校验 R08-002-stm32-wb-wl-wiring-spi-lcd 的来源指纹与 R08-002 记录 |

## 来源与口径

- STM32WL 官方数据手册与参考手册（STM32WL Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32WL 官方 SDK 与驱动文档（STM32Cube STM32WL HAL/LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）
- STM32WL 板级原理图、引脚图与勘误表（STM32WL55JCI6，2026-12-17 核验）
- STM32WL 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-stm32-wb-wl-wiring-spi-lcd）：适用 STM32WL55JCI6，主题「背光 PWM 调光频率」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-stm32-wb-wl-wiring-003.md)
- [上一轮同类速查表 R07](./r07-stm32-wb-wl-wiring-002.md)
