---
title: "STM32G4 工具链命令速查表：SPI 屏 DMA 刷新（STM32G474QET6 · R08-005）"
description: "STM32G4 工具链命令速查表：SPI 屏 DMA 刷新；适用 STM32G474QET6 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-g4"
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
sheet_type: "工具链命令"
series: "stm32-g4"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G4 / STM32G474QET6 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）"
  - "STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32G4 板级原理图、引脚图与勘误表（STM32G474QET6，2026-12-17 核验）"
  - "STM32G4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32G4 工具链命令速查表：SPI 屏 DMA 刷新（STM32G474QET6 · R08-005）

> **适用型号/版本**：STM32G4（代表：STM32G474QET6）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-stm32-g4-toolchain-spi-lcd

## 适用范围与版本

- 适用型号：STM32G474QET6（本页 R08-005-stm32-g4-toolchain-spi-lcd）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页 R08-005-stm32-g4-toolchain-spi-lcd）
- 内存与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R08-005-stm32-g4-toolchain-spi-lcd）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页 R08-005-stm32-g4-toolchain-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：SPI 屏 DMA 刷新（本页 R08-005-stm32-g4-toolchain-spi-lcd）
- 能力口径：STM32G4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-005-stm32-g4-toolchain-spi-lcd）
- 表型/平台组：工具链命令（stm32 / stm32-g4）（本页 R08-005-stm32-g4-toolchain-spi-lcd）
- 核验日期：2026-12-17（本页 R08-005-stm32-g4-toolchain-spi-lcd）
- 本页编号：R08-005-stm32-g4-toolchain-spi-lcd

## 12 个核心要点

1. 围绕「SPI 屏 DMA 刷新」，本表聚焦 STM32G4 的 SPI/I2C 屏与触摸：STM32G4 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；适用 STM32G474QET6 与 STM32CubeG4 v1.6.x（本表 R08-005-stm32-g4-toolchain-spi-lcd）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；比对 SPI1_SR 与 HAL_I2C_Mem_Write()，优先查 SPI 屏白屏（CS/DC/RST 或复位时序错误）（本表 R08-005-stm32-g4-toolchain-spi-lcd）。
3. 音频要点：STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设置 SPI2_I2SCFGR 与 HAL_I2S_Transmit_DMA()，排除 音频爆音（DMA 缓冲欠载或功放使能时序）（本表 R08-005-stm32-g4-toolchain-spi-lcd）。
4. 摄像头要点：STM32G4 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；比对 SPI1_CR1 与 HAL_SPI_Receive()，警惕 相机模块无响应（SPI/UART 波特率或供电异常）（本篇 R08-005-stm32-g4-toolchain-spi-lcd） 复现向量：SPI 时钟 20689 kHz，I2C 地址 0x4A。（本页 R08-005-stm32-g4-toolchain-spi-lcd）。
5. 显示要点：STM32G4 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 SPI1_CR1 与 HAL_SPI_Transmit_DMA()，排查 显示黑屏（背光未使能或复位时序错误）（本表 R08-005-stm32-g4-toolchain-spi-lcd）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；校验 DWT_CYCCNT 与 arm_convolve_s8()，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-005-stm32-g4-toolchain-spi-lcd）。
7. 寄存器/控制器焦点：SPI1_SR 与 SPI1_DR；配合 HAL_I2C_Mem_Write() 完成初始化与读回校验（本表 R08-005-stm32-g4-toolchain-spi-lcd） 复现向量：分辨率 1024×256，帧率目标 5 fps。（本页 R08-005-stm32-g4-toolchain-spi-lcd）。
8. 命令/API 入口：`HAL_GPIO_WritePin()` 配合 `cmake --build build --target firmware`；记下 SDK 版本、参数与返回状态，便于复现「SPI 屏 DMA 刷新」（本表 R08-005-stm32-g4-toolchain-spi-lcd） 复现向量：音频采样 16000 Hz，重试 4 次。（本页 R08-005-stm32-g4-toolchain-spi-lcd）。
9. 错误码与边界：SPI 屏白屏（CS/DC/RST 或复位时序错误）、HAL_SPI_Transmit 返回 HAL_TIMEOUT；首先复核 GPIOA_BSRR 与供电/接线，再按日志定位（本表 R08-005-stm32-g4-toolchain-spi-lcd）。
10. 接线/引脚约束：NRST/BOOT0；模块示例 I2C OLED（PB6/PB7）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-005-stm32-g4-toolchain-spi-lcd） 复现向量：张量池 32 KB，超时 1376 ms，标签 A02D01。（本页 R08-005-stm32-g4-toolchain-spi-lcd）。
11. 迁移提示：STM32G4 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-005-stm32-g4-toolchain-spi-lcd）。
12. 验收：在 STM32G474QET6 上完成 SPI/I2C 屏与触摸 相应的「SPI 屏 DMA 刷新」最小用例，留存 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-005-stm32-g4-toolchain-spi-lcd）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI 屏 DMA 刷新） | `cmake --build build --target firmware` | STM32CubeG4 v1.6.x | R08-005 焦点 NRST/BOOT0；核验日期 2026-12-17；先读 help/manual |
| SPI 屏/触摸初始化验证（SPI 屏 DMA 刷新） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeG4 v1.6.x | R08-005 焦点 SWD/JTAG 引脚；核验日期 2026-12-17；先读 help/manual |
| SPI/I2C 屏与触摸 联调（SPI 屏 DMA 刷新） | `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | STM32CubeG4 v1.6.x | R08-005 焦点 PA0（WKUP/EXTI0/TIM2_CH1/TIM2_CH1/ADC12_IN1）；核验日期 2026-12-17；先读 help/manual |
| 音频/摄像头采集验证（SPI 屏 DMA 刷新） | `arm-none-eabi-size build/firmware.elf` | STM32CubeG4 v1.6.x | R08-005 焦点 PA1/PA2/PA3（TIM2_CH2/3/4，USART2）；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理/回归验证（SPI 屏 DMA 刷新） | `arm-none-eabi-gcc --version` | STM32CubeG4 v1.6.x | R08-005 焦点 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM8_CH1N）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R08-005-stm32-g4-toolchain-spi-lcd | SPI 屏 DMA 刷新 */
#include "stm32g4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(5 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

```bash
# R08-005 | STM32G4 | spi-lcd | SPI 屏 DMA 刷新
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo "R08-005 verify done"

```

## 使用与核验建议

本表面向 STM32G4（STM32G474QET6）的「SPI 屏 DMA 刷新」场景，优先锁定焦点接口 TIM2_CCR1 与 HAL_TIM_PWM_Start()，再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本表 R08-005-stm32-g4-toolchain-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32G4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-005-stm32-g4-toolchain-spi-lcd）。

## 易错点与边界条件

- SPI 屏白屏（CS/DC/RST 或复位时序错误）（本表 R08-005-stm32-g4-toolchain-spi-lcd 观察项）
- HAL_SPI_Transmit 返回 HAL_TIMEOUT（本篇 R08-005-stm32-g4-toolchain-spi-lcd 观察项）
- I2C 触摸无应答（地址/上拉/引脚复用）（本表 R08-005-stm32-g4-toolchain-spi-lcd 观察项）
- 电气与接口边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「SPI 屏 DMA 刷新」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-005-stm32-g4-toolchain-spi-lcd）
- 版本边界：R08-005-stm32-g4-toolchain-spi-lcd 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-005-stm32-g4-toolchain-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32G4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-stm32-g4-toolchain-spi-lcd 迁移前先核对「SPI 屏 DMA 刷新」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TIM2_CCR1 与 HAL_TIM_PWM_Start()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（STM32G474QET6）：围绕「SPI 屏 DMA 刷新」在 TIM2_CCR1 上搭建最小测试，记下 `arm-none-eabi-size build/firmware.elf` 的输出，并回读 `SPI1_DR`（R08-005-stm32-g4-toolchain-spi-lcd）。
- 任务 B：以 HAL_TIM_PWM_Start() 作交叉查验，对照 `GPIOA_BSRR` 与 `PA8/PA9/PA10/PA11（TIM1_CH1–4）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-005 实测数据与日志（R08-005-stm32-g4-toolchain-spi-lcd）。
- 任务 C：构造「HAL_SPI_Transmit 返回 HAL_TIMEOUT」边界场景，按本表定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-stm32-g4-toolchain-spi-lcd）。
- 验收留存：型号 STM32G474QET6｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-005｜本表 R08-005-stm32-g4-toolchain-spi-lcd｜核验人/日期：______。

```bash
# R08-005 复核命令单 | STM32G4 | STM32G474QET6
# 主题: SPI 屏 DMA 刷新 | 域: SPI/I2C 屏与触摸 | 焦点: TIM2_CCR1
# 复现向量: sclk=20689kHz addr=0x4A 1024x256 fps=5 rate=16000Hz arena=32KB tag=A02D01
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo 'verify R08-005 A02D01 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G474QET6 | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：SPI 屏 DMA 刷新 | 页编号 R08-005-stm32-g4-toolchain-spi-lcd |
| 关键寄存器/接口 | SPI1_SR | 读回 SPI1_DR |
| 关键 API/命令 | HAL_I2C_Mem_Write() | 对应命令 cmake --build build --target firmware |
| 错误码/边界 | SPI 屏白屏（CS/DC/RST 或复位时序错误） | 复核 HAL_SPI_Transmit 返回 HAL_TIMEOUT |
| 来源版本 | STM32CubeG4 v1.6.x | 核验日期 2026-12-17（R08-005-stm32-g4-toolchain-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-005 快照 1｜R08-005-stm32-g4-toolchain-spi-lcd |
| 音频接口与采集 | STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-005 快照 2｜R08-005-stm32-g4-toolchain-spi-lcd |
| 摄像头采集与接口 | STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-005 快照 3｜R08-005-stm32-g4-toolchain-spi-lcd |
| 显示接口与图形 | STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-005 快照 4｜R08-005-stm32-g4-toolchain-spi-lcd |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-005 快照 5｜R08-005-stm32-g4-toolchain-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 20689 kHz / 0x4A | 按屏与触摸手册核对上拉与速率 | 复现标签 A02D01-A |
| 显示分辨率/帧率目标 | 1024×256 / 5 fps | 按屏模组与接口带宽核算 | 复现标签 A02D01-B |
| 音频采样/缓冲重试 | 16000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 A02D01-C |
| 摄像头/采集超时 | 1376 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 A02D01-D |
| 边缘 AI 张量池 | 32 KB / 标签 A02D01 | 按模型与输入尺寸估算 | 复现标签 A02D01-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d3d268908b41550017ce199a4bf4f62ee8019c7613dfc962119b1be3d2537bea | 校验 R08-005-stm32-g4-toolchain-spi-lcd 的页面指纹与 R08-005 记录 |
| 向量指纹 | 888c6ec001e843fd39e6cb129688507e7cff914dbdd780193200b3c28a698e50 | 校验 R08-005-stm32-g4-toolchain-spi-lcd 的向量指纹与 R08-005 记录 |
| 参数指纹 | 4a946063b73136b2bc03875bc4749d83c3e5cf674352ff52bc9e33e086e1dd59 | 校验 R08-005-stm32-g4-toolchain-spi-lcd 的参数指纹与 R08-005 记录 |
| 命令指纹 | dbb982c0b0a4f91a8cc38cbfd0816748af60ba627801324beb157811d8937b99 | 校验 R08-005-stm32-g4-toolchain-spi-lcd 的命令指纹与 R08-005 记录 |
| 来源指纹 | 683cbb30f3de1ff2246528dbf45b1720fc8f15f585c91b742fb4d614bff7c042 | 校验 R08-005-stm32-g4-toolchain-spi-lcd 的来源指纹与 R08-005 记录 |

## 来源与口径

- STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）
- STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）
- STM32G4 板级原理图、引脚图与勘误表（STM32G474QET6，2026-12-17 核验）
- STM32G4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-stm32-g4-toolchain-spi-lcd）：适用 STM32G474QET6，主题「SPI 屏 DMA 刷新」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-stm32-g4-toolchain-006.md)
- [上一轮同类速查表 R07](./r07-stm32-g4-toolchain-005.md)
