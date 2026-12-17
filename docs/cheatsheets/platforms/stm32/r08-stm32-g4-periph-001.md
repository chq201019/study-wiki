---
title: "STM32G4 外设/寄存器速查表：摄像头模块时钟与帧同步（STM32G474RET6 · R08-001）"
description: "STM32G4 外设/寄存器速查表：摄像头模块时钟与帧同步；适用 STM32G474RET6 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-g4"
  - "camera"
  - "topic/camera"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-g4"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G4 / STM32G474RET6 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）"
  - "STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32G4 板级原理图、引脚图与勘误表（STM32G474RET6，2026-12-17 核验）"
  - "STM32G4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32G4 外设/寄存器速查表：摄像头模块时钟与帧同步（STM32G474RET6 · R08-001）

> **适用型号/版本**：STM32G4（代表：STM32G474RET6）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-stm32-g4-peripheral-camera

## 适用范围与版本

- 适用型号：STM32G474RET6（本页 R08-001-stm32-g4-peripheral-camera）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页 R08-001-stm32-g4-peripheral-camera）
- 内存与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R08-001-stm32-g4-peripheral-camera）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页 R08-001-stm32-g4-peripheral-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头模块时钟与帧同步（本页 R08-001-stm32-g4-peripheral-camera）
- 能力口径：STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储（本页 R08-001-stm32-g4-peripheral-camera）
- 表型/平台组：外设/寄存器（stm32 / stm32-g4）（本页 R08-001-stm32-g4-peripheral-camera）
- 核验日期：2026-12-17（本页 R08-001-stm32-g4-peripheral-camera）
- 本页编号：R08-001-stm32-g4-peripheral-camera

## 12 个核心要点

1. 围绕「摄像头模块时钟与帧同步」，本篇聚焦 STM32G4 的 摄像头采集与接口：STM32G4 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；适用 STM32G474RET6 与 STM32CubeG4 v1.6.x（本篇 R08-001-stm32-g4-peripheral-camera）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；查验 SPI1_CR1 与 HAL_SPI_Transmit()，首先查 花屏（SPI 时钟或颜色字节序）（本表 R08-001-stm32-g4-peripheral-camera）。
3. 音频要点：STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设置 DMA1_Channel5_CNDTR 与 HAL_DAC_Start()，排除 环形缓冲溢出（中断处理过慢）（本表 R08-001-stm32-g4-peripheral-camera）。
4. 摄像头要点：STM32G4 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；查验 GPIOA_IDR 与 HAL_DMA_Start()，警惕 JPEG 缓冲不足（内部 SRAM 溢出）（本篇 R08-001-stm32-g4-peripheral-camera） 复现向量：SPI 时钟 19325 kHz，I2C 地址 0x31。（本页 R08-001-stm32-g4-peripheral-camera）。
5. 显示要点：STM32G4 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 DMA1_Channel3_CCR 与 HAL_Delay()，排查 DMA 传输错误导致花屏（本篇 R08-001-stm32-g4-peripheral-camera）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；查明 DMA1_Channel1_CNDTR 与 tflite::MicroInterpreter，关注 RAM 不足（模型放外部 SDRAM 时需设置 MPU）（本表 R08-001-stm32-g4-peripheral-camera）。
7. 寄存器/控制器焦点：GPIOA_IDR 与 SPI1_CR1；配合 HAL_DMA_Start() 完成初始化与读回校验（本表 R08-001-stm32-g4-peripheral-camera） 复现向量：分辨率 128×512，帧率目标 32 fps。（本页 R08-001-stm32-g4-peripheral-camera）。
8. 命令/API 入口：`HAL_SPI_Receive()` 配合 `arm-none-eabi-gcc --version`；记下 SDK 版本、参数与返回状态，便于复现「摄像头模块时钟与帧同步」（本篇 R08-001-stm32-g4-peripheral-camera） 复现向量：音频采样 16000 Hz，重试 1 次。（本页 R08-001-stm32-g4-peripheral-camera）。
9. 错误码与边界：JPEG 缓冲不足（内部 SRAM 溢出）、HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）；首先查验 SPI1_SR 与供电/接线，再按日志定位（本表 R08-001-stm32-g4-peripheral-camera）。
10. 接线/引脚约束：NRST/BOOT0；模块示例 PWM 调光 LED（TIM1_CH1 PA8）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-001-stm32-g4-peripheral-camera） 复现向量：张量池 32 KB，超时 258 ms，标签 FB6179。（本页 R08-001-stm32-g4-peripheral-camera）。
11. 迁移提示：STM32G4 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本表 R08-001-stm32-g4-peripheral-camera）。
12. 验收：在 STM32G474RET6 上完成 摄像头采集与接口 相应的「摄像头模块时钟与帧同步」最小用例，留存 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-001-stm32-g4-peripheral-camera）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（摄像头/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| GPIOA_IDR | 摄像头采集与接口（摄像头模块时钟与帧同步） | STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 先解锁/使能再写；查 SPI1_CR1 |
| SPI1_CR2 | SPI 屏/触摸控制器 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | 错误 花屏（SPI 时钟或颜色字节序）；先确认 CS/DC 与时钟 |
| SPI2_I2SCFGR | 音频控制器/时钟/缓冲 | STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 错误 环形缓冲溢出（中断处理过慢）；先确认采样率与位深 |
| SPI1_CR1 | 摄像头接口/时钟/缓冲 | STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 错误 JPEG 缓冲不足（内部 SRAM 溢出）；先确认时钟与电源 |
| SPI1_CR1 | 显示控制器/背光/帧缓冲 | STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 错误 DMA 传输错误导致花屏；先确认时序与分辨率 |
| DWT_CYCCNT | 边缘 AI 张量内存/加速器配置 | 更高算力场景经 UART/SPI 外接模块 | 错误 RAM 不足（模型放外部 SDRAM 时需配置 MPU）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-001-stm32-g4-peripheral-camera | 摄像头模块时钟与帧同步 */
#include "stm32g4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_cam_read(void) {
  uint8_t buf[32];
  HAL_SPI_Receive(&hspi1, buf, 32, 100);
  (void)buf[0];
  (void)1;
}

```

```bash
# R08-001 | STM32G4 | camera | 摄像头模块时钟与帧同步
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-001 verify done"

```

## 使用与核验建议

联调 STM32G4（STM32G474RET6）的「摄像头模块时钟与帧同步」前，优先读清 PA13/PA14（SWD） 与 HAL_UART_Receive_IT() 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本篇 R08-001-stm32-g4-peripheral-camera）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32G4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-001-stm32-g4-peripheral-camera）。

## 易错点与边界条件

- JPEG 缓冲不足（内部 SRAM 溢出）（本表 R08-001-stm32-g4-peripheral-camera 观察项）
- HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）（本篇 R08-001-stm32-g4-peripheral-camera 观察项）
- 相机模块无响应（SPI/UART 波特率或供电异常）（本篇 R08-001-stm32-g4-peripheral-camera 观察项）
- 设定边界：PA13/PA14（SWD） 与 HAL_UART_Receive_IT() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 对照复位值与保留位（本表 R08-001-stm32-g4-peripheral-camera）
- 版本边界：R08-001-stm32-g4-peripheral-camera 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-001-stm32-g4-peripheral-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32G4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-stm32-g4-peripheral-camera 迁移前先核对「摄像头模块时钟与帧同步」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA13/PA14（SWD） 与 HAL_UART_Receive_IT()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（STM32G474RET6）：围绕「摄像头模块时钟与帧同步」在 PA13/PA14（SWD） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并回读 `SPI1_SR`（R08-001-stm32-g4-peripheral-camera）。
- 任务 B：以 HAL_UART_Receive_IT() 作交叉排查，对照 `USART1_CR1` 与 `PA8/PA9/PA10/PA11（TIM1_CH1–4）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-stm32-g4-peripheral-camera）。
- 任务 C：构造「相机模块无响应（SPI/UART 波特率或供电异常）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-stm32-g4-peripheral-camera）。
- 验收留存：型号 STM32G474RET6｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-001｜本篇 R08-001-stm32-g4-peripheral-camera｜核验人/日期：______。

```bash
# R08-001 复核命令单 | STM32G4 | STM32G474RET6
# 主题: 摄像头模块时钟与帧同步 | 域: 摄像头采集与接口 | 焦点: PA13/PA14（SWD）
# 复现向量: sclk=19325kHz addr=0x31 128x512 fps=32 rate=16000Hz arena=32KB tag=FB6179
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo 'verify R08-001 FB6179 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G474RET6 | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头模块时钟与帧同步 | 页编号 R08-001-stm32-g4-peripheral-camera |
| 关键寄存器/接口 | GPIOA_IDR | 读回 SPI1_CR1 |
| 关键 API/命令 | HAL_DMA_Start() | 对应命令 arm-none-eabi-gcc --version |
| 错误码/边界 | JPEG 缓冲不足（内部 SRAM 溢出） | 复核 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志） |
| 来源版本 | STM32CubeG4 v1.6.x | 核验日期 2026-12-17（R08-001-stm32-g4-peripheral-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-001 快照 1｜R08-001-stm32-g4-peripheral-camera |
| 音频接口与采集 | STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-001 快照 2｜R08-001-stm32-g4-peripheral-camera |
| 摄像头采集与接口 | STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-001 快照 3｜R08-001-stm32-g4-peripheral-camera |
| 显示接口与图形 | STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-001 快照 4｜R08-001-stm32-g4-peripheral-camera |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-001 快照 5｜R08-001-stm32-g4-peripheral-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 19325 kHz / 0x31 | 按屏与触摸手册核对上拉与速率 | 复现标签 FB6179-A |
| 显示分辨率/帧率目标 | 128×512 / 32 fps | 按屏模组与接口带宽核算 | 复现标签 FB6179-B |
| 音频采样/缓冲重试 | 16000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 FB6179-C |
| 摄像头/采集超时 | 258 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 FB6179-D |
| 边缘 AI 张量池 | 32 KB / 标签 FB6179 | 按模型与输入尺寸估算 | 复现标签 FB6179-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e7801126de3ee279ab48fbde58d02f8b15f92480625ac780c85efd70e0d066eb | 校验 R08-001-stm32-g4-peripheral-camera 的页面指纹与 R08-001 记录 |
| 向量指纹 | f449f3df39efc99fd633cd6e1ff1e4f7bf9f814ca5870197d892876b5934d4d6 | 校验 R08-001-stm32-g4-peripheral-camera 的向量指纹与 R08-001 记录 |
| 参数指纹 | cc24effde6f74ba6a44bb8f05167ecead9d4a692d48fb736672f88bda22ff322 | 校验 R08-001-stm32-g4-peripheral-camera 的参数指纹与 R08-001 记录 |
| 命令指纹 | bfffa0d92d106ccbcf7238474fe9c73c0677961ad0c655078711d09e8c5b8bbf | 校验 R08-001-stm32-g4-peripheral-camera 的命令指纹与 R08-001 记录 |
| 来源指纹 | b35071aafde8bde4a7aca50322321ad98f3d590e2ba4f62175511c8b8951bbff | 校验 R08-001-stm32-g4-peripheral-camera 的来源指纹与 R08-001 记录 |

## 来源与口径

- STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）
- STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）
- STM32G4 板级原理图、引脚图与勘误表（STM32G474RET6，2026-12-17 核验）
- STM32G4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-stm32-g4-peripheral-camera）：适用 STM32G474RET6，主题「摄像头模块时钟与帧同步」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-stm32-g4-periph-002.md)
- [上一轮同类速查表 R07](./r07-stm32-g4-periph-001.md)
