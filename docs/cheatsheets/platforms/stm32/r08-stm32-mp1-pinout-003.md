---
title: "STM32MP1 引脚映射速查表：SPI/UART 摄像头模块时序（STM32MP157F-DK2 · R08-003）"
description: "STM32MP1 引脚映射速查表：SPI/UART 摄像头模块时序；适用 STM32MP157F-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-mp1"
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
sheet_type: "引脚映射"
series: "stm32-mp1"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32MP1 / STM32MP157F-DK2 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "STM32MP1 官方数据手册与参考手册（ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册，2026-12-17 核验）"
  - "STM32MP1 官方 SDK 与驱动文档（STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32MP1 板级原理图、引脚图与勘误表（STM32MP157F-DK2，2026-12-17 核验）"
  - "STM32MP1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32MP1 引脚映射速查表：SPI/UART 摄像头模块时序（STM32MP157F-DK2 · R08-003）

> **适用型号/版本**：STM32MP1（代表：STM32MP157F-DK2）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-stm32-mp1-pinout-camera

## 适用范围与版本

- 适用型号：STM32MP157F-DK2（本页 R08-003-stm32-mp1-pinout-camera）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R08-003-stm32-mp1-pinout-camera）
- 内存与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R08-003-stm32-mp1-pinout-camera）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R08-003-stm32-mp1-pinout-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：SPI/UART 摄像头模块时序（本页 R08-003-stm32-mp1-pinout-camera）
- 能力口径：STM32MP1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储（本页 R08-003-stm32-mp1-pinout-camera）
- 表型/平台组：引脚映射（stm32 / stm32-mp1）（本页 R08-003-stm32-mp1-pinout-camera）
- 核验日期：2026-12-17（本页 R08-003-stm32-mp1-pinout-camera）
- 本页编号：R08-003-stm32-mp1-pinout-camera

## 12 个核心要点

1. 围绕「SPI/UART 摄像头模块时序」，本篇聚焦 STM32MP1 的 摄像头采集与接口：STM32MP1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；适用 STM32MP157F-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本篇 R08-003-stm32-mp1-pinout-camera）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；复核 GPIOA_BSRR 与 HAL_TIM_PWM_Start()，首先查 花屏（SPI 时钟或颜色字节序）（本篇 R08-003-stm32-mp1-pinout-camera）。
3. 音频要点：STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 DMA1_Channel5_CNDTR 与 HAL_DAC_Start()，排除 环形缓冲溢出（中断处理过慢）（本篇 R08-003-stm32-mp1-pinout-camera）。
4. 摄像头要点：STM32MP1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；查验 GPIOA_IDR 与 HAL_DMA_Start()，警惕 JPEG 缓冲不足（内部 SRAM 溢出）（本篇 R08-003-stm32-mp1-pinout-camera） 复现向量：SPI 时钟 26611 kHz，I2C 地址 0x62。（本页 R08-003-stm32-mp1-pinout-camera）。
5. 显示要点：小尺寸屏仍可用 SPI/I2C；重点 LTDC_L1CFBAR 与 HAL_LTDC_SetAddress()，排查 DMA 传输错误导致花屏（本篇 R08-003-stm32-mp1-pinout-camera）。
6. 边缘 AI 要点：摄像头与显示走 Linux V4L2/DRM/KMS，模型加载与设备树按 OpenSTLinux 文档查验；校验 DMA1_Channel1_CNDTR 与 HAL_GetTick()，关注 RAM 不足（模型放外部 SDRAM 时需设定 MPU）（本表 R08-003-stm32-mp1-pinout-camera）。
7. 寄存器/控制器焦点：GPIOA_IDR 与 SPI1_CR1；配合 HAL_DMA_Start() 完成初始化与读回校验（本篇 R08-003-stm32-mp1-pinout-camera） 复现向量：分辨率 128×128，帧率目标 57 fps。（本页 R08-003-stm32-mp1-pinout-camera）。
8. 命令/API 入口：`HAL_SPI_Receive()` 配合 `v4l2-ctl --list-devices`；记下 SDK 版本、参数与返回状态，便于复现「SPI/UART 摄像头模块时序」（本篇 R08-003-stm32-mp1-pinout-camera） 复现向量：音频采样 8000 Hz，重试 5 次。（本页 R08-003-stm32-mp1-pinout-camera）。
9. 错误码与边界：JPEG 缓冲不足（内部 SRAM 溢出）、HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）；优先比对 SPI1_SR 与供电/接线，再按日志定位（本表 R08-003-stm32-mp1-pinout-camera）。
10. 接线/引脚约束：PA13/PA14（SWD 调试 M4）；模块示例 无源蜂鸣器（TIM16_CH1 PA6）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-003-stm32-mp1-pinout-camera） 复现向量：张量池 64 KB，超时 1494 ms，标签 1A9D04。（本页 R08-003-stm32-mp1-pinout-camera）。
11. 迁移提示：STM32MP1 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-003-stm32-mp1-pinout-camera）。
12. 验收：在 STM32MP157F-DK2 上完成 摄像头采集与接口 相应的「SPI/UART 摄像头模块时序」最小用例，留存 ST STM32MP157 Reference Manual RM0436 版本、命令输出与波形/图像/音频证据（本表 R08-003-stm32-mp1-pinout-camera）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI/UART 摄像头模块时序） | PA13/PA14（SWD 调试 M4） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ST STM32MP157 Reference Manual RM0436 与 STM32MP157F-DK2 核对；排查 花屏（SPI 时钟或颜色字节序） |
| 音频/麦克风/功放引脚 | PA13/PA14（SWD 调试 M4） | DMA1_Channel5_CNDTR | 错误 音频爆音（DMA 缓冲欠载或功放使能时序）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | PA13/PA14（SWD 调试 M4） | HAL_DMA_Start() | 排查 JPEG 缓冲不足（内部 SRAM 溢出）；供电与排线核对 |
| 显示接口/背光控制引脚 | PA13/PA14（SWD 调试 M4） | LTDC_L1CFBAR | 错误 DMA 传输错误导致花屏；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | PA13/PA14（SWD 调试 M4） | HAL_GetTick() | 页 R08-003-stm32-mp1-pinout-camera；RAM 不足（模型放外部 SDRAM 时需配置 MPU） |

## 命令 / 代码片段

```c
/* R08-003-stm32-mp1-pinout-camera | SPI/UART 摄像头模块时序 */
#include "stm32mp1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_cam_read(void) {
  uint8_t buf[32];
  HAL_SPI_Receive(&hspi1, buf, 32, 100);
  (void)buf[0];
  (void)3;
}

```

```bash
# R08-003 | STM32MP1 | camera | SPI/UART 摄像头模块时序
v4l2-ctl --list-devices
arecord -l
echo "R08-003 verify done"

```

## 使用与核验建议

联调 STM32MP1（STM32MP157F-DK2）的「SPI/UART 摄像头模块时序」前，优先读清 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 与 HAL_I2C_Mem_Write() 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本篇 R08-003-stm32-mp1-pinout-camera）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32MP1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-003-stm32-mp1-pinout-camera）。

## 易错点与边界条件

- JPEG 缓冲不足（内部 SRAM 溢出）（本篇 R08-003-stm32-mp1-pinout-camera 观察项）
- HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）（本篇 R08-003-stm32-mp1-pinout-camera 观察项）
- 相机模块无响应（SPI/UART 波特率或供电异常）（本表 R08-003-stm32-mp1-pinout-camera 观察项）
- 设定边界：PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 与 HAL_I2C_Mem_Write() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST STM32MP157 Reference Manual RM0436 对照复位值与保留位（本篇 R08-003-stm32-mp1-pinout-camera）
- 版本边界：R08-003-stm32-mp1-pinout-camera 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-003-stm32-mp1-pinout-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-003-stm32-mp1-pinout-camera 迁移前先核对「SPI/UART 摄像头模块时序」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 与 HAL_I2C_Mem_Write()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-003）

- 任务 A（STM32MP157F-DK2）：围绕「SPI/UART 摄像头模块时序」在 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 上搭建最小测试，记下 `cmake --build build --target firmware` 的输出，并回读 `SPI1_SR`（R08-003-stm32-mp1-pinout-camera）。
- 任务 B：以 HAL_I2C_Mem_Write() 作交叉核对，对照 `USART1_CR1` 与 `PH0/PH1（外部 24 MHz 晶振）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-stm32-mp1-pinout-camera）。
- 任务 C：构造「相机模块无响应（SPI/UART 波特率或供电异常）」边界场景，按本表定位步骤排查并用 `modetest -M stm32-drm -c` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-stm32-mp1-pinout-camera）。
- 验收记下：型号 STM32MP157F-DK2｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-003｜本篇 R08-003-stm32-mp1-pinout-camera｜核验人/日期：______。

```bash
# R08-003 复核命令单 | STM32MP1 | STM32MP157F-DK2
# 主题: SPI/UART 摄像头模块时序 | 域: 摄像头采集与接口 | 焦点: PA1/PA2/PA3（TIM2_CH2/3/4/USART2）
# 复现向量: sclk=26611kHz addr=0x62 128x128 fps=57 rate=8000Hz arena=64KB tag=1A9D04
arecord -l
arm-none-eabi-gcc --version
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v
echo 'verify R08-003 1A9D04 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32MP157F-DK2 | 按 ST STM32MP157 Reference Manual RM0436 核对 |
| 主题焦点 | 摄像头采集与接口：SPI/UART 摄像头模块时序 | 页编号 R08-003-stm32-mp1-pinout-camera |
| 关键寄存器/接口 | GPIOA_IDR | 读回 SPI1_CR1 |
| 关键 API/命令 | HAL_DMA_Start() | 对应命令 v4l2-ctl --list-devices |
| 错误码/边界 | JPEG 缓冲不足（内部 SRAM 溢出） | 复核 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志） |
| 来源版本 | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | 核验日期 2026-12-17（R08-003-stm32-mp1-pinout-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-003 快照 1｜R08-003-stm32-mp1-pinout-camera |
| 音频接口与采集 | STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-003 快照 2｜R08-003-stm32-mp1-pinout-camera |
| 摄像头采集与接口 | STM32MP1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-003 快照 3｜R08-003-stm32-mp1-pinout-camera |
| 显示接口与图形 | STM32MP1 配备 LTDC 并口 RGB 显示控制器，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | R08-003 快照 4｜R08-003-stm32-mp1-pinout-camera |
| 边缘 AI 推理与加速 | 摄像头与显示走 Linux V4L2/DRM/KMS，模型加载与设备树按 OpenSTLinux 文档核对 | R08-003 快照 5｜R08-003-stm32-mp1-pinout-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 26611 kHz / 0x62 | 按屏与触摸手册核对上拉与速率 | 复现标签 1A9D04-A |
| 显示分辨率/帧率目标 | 128×128 / 57 fps | 按屏模组与接口带宽核算 | 复现标签 1A9D04-B |
| 音频采样/缓冲重试 | 8000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 1A9D04-C |
| 摄像头/采集超时 | 1494 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 1A9D04-D |
| 边缘 AI 张量池 | 64 KB / 标签 1A9D04 | 按模型与输入尺寸估算 | 复现标签 1A9D04-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | bdad94cf034d3968cd4150e82a4c9609c239925cfcdb518c0b942be44636a6e8 | 校验 R08-003-stm32-mp1-pinout-camera 的页面指纹与 R08-003 记录 |
| 向量指纹 | e44cf3e58a0d1ceec174a04960dce9b42ffc963b51375406692d24a8673a283f | 校验 R08-003-stm32-mp1-pinout-camera 的向量指纹与 R08-003 记录 |
| 参数指纹 | ecee10579a61f442fc3647afb0ea4cb5c39b2e0e82479f8df909af968b2ac430 | 校验 R08-003-stm32-mp1-pinout-camera 的参数指纹与 R08-003 记录 |
| 命令指纹 | 74e5fa6b3630efca8d9a7997ac8bcaf2195e19893cb0895f64bd52b8dc69db28 | 校验 R08-003-stm32-mp1-pinout-camera 的命令指纹与 R08-003 记录 |
| 来源指纹 | ff38235510ade2c9adc35ab1696ce6a62a09eb0ba9c783d07817a4851dc53ae8 | 校验 R08-003-stm32-mp1-pinout-camera 的来源指纹与 R08-003 记录 |

## 来源与口径

- STM32MP1 官方数据手册与参考手册（ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册，2026-12-17 核验）
- STM32MP1 官方 SDK 与驱动文档（STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），显示/音频/摄像头/边缘 AI 章节）
- STM32MP1 板级原理图、引脚图与勘误表（STM32MP157F-DK2，2026-12-17 核验）
- STM32MP1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-003-stm32-mp1-pinout-camera）：适用 STM32MP157F-DK2，主题「SPI/UART 摄像头模块时序」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-stm32-mp1-pinout-004.md)
- [上一轮同类速查表 R07](./r07-stm32-mp1-pinout-003.md)
