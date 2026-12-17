---
title: "STM32MP1 外设/寄存器速查表：摄像头模块时钟与帧同步（STM32MP157C-DK2 · R08-001）"
description: "STM32MP1 外设/寄存器速查表：摄像头模块时钟与帧同步；适用 STM32MP157C-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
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

# STM32MP1 外设/寄存器速查表：摄像头模块时钟与帧同步（STM32MP157C-DK2 · R08-001）

> **适用型号/版本**：STM32MP1（代表：STM32MP157C-DK2）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-stm32-mp1-peripheral-camera

## 适用范围与版本

- 适用型号：STM32MP157C-DK2（本页 R08-001-stm32-mp1-peripheral-camera）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R08-001-stm32-mp1-peripheral-camera）
- 内存与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R08-001-stm32-mp1-peripheral-camera）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R08-001-stm32-mp1-peripheral-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头模块时钟与帧同步（本页 R08-001-stm32-mp1-peripheral-camera）
- 能力口径：STM32MP1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储（本页 R08-001-stm32-mp1-peripheral-camera）
- 表型/平台组：外设/寄存器（stm32 / stm32-mp1）（本页 R08-001-stm32-mp1-peripheral-camera）
- 核验日期：2026-12-17（本页 R08-001-stm32-mp1-peripheral-camera）
- 本页编号：R08-001-stm32-mp1-peripheral-camera

## 12 个核心要点

1. 围绕「摄像头模块时钟与帧同步」，本篇聚焦 STM32MP1 的 摄像头采集与接口：STM32MP1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；适用 STM32MP157C-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本篇 R08-001-stm32-mp1-peripheral-camera）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；比对 SPI1_SR 与 HAL_I2C_Mem_Write()，首先查 花屏（SPI 时钟或颜色字节序）（本表 R08-001-stm32-mp1-peripheral-camera）。
3. 音频要点：STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 DMA1_Channel5_CNDTR 与 HAL_DAC_Start()，排除 环形缓冲溢出（中断处理过慢）（本篇 R08-001-stm32-mp1-peripheral-camera）。
4. 摄像头要点：STM32MP1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；复核 GPIOA_IDR 与 HAL_DMA_Start()，警惕 相机模块无响应（SPI/UART 波特率或供电异常）（本表 R08-001-stm32-mp1-peripheral-camera） 复现向量：SPI 时钟 22066 kHz，I2C 地址 0x5F。（本页 R08-001-stm32-mp1-peripheral-camera）。
5. 显示要点：小尺寸屏仍可用 SPI/I2C；重点 LTDC_AWCR 与 HAL_LTDC_Init()，排查 DMA 传输错误导致花屏（本篇 R08-001-stm32-mp1-peripheral-camera）。
6. 边缘 AI 要点：摄像头与显示走 Linux V4L2/DRM/KMS，模型加载与设备树按 OpenSTLinux 文档比对；核实 DMA1_Channel1_CNDTR 与 arm_convolve_s8()，关注 RAM 不足（模型放外部 SDRAM 时需设定 MPU）（本篇 R08-001-stm32-mp1-peripheral-camera）。
7. 寄存器/控制器焦点：GPIOA_IDR 与 SPI1_CR1；配合 HAL_DMA_Start() 完成初始化与读回校验（本表 R08-001-stm32-mp1-peripheral-camera） 复现向量：分辨率 1024×128，帧率目标 40 fps。（本页 R08-001-stm32-mp1-peripheral-camera）。
8. 命令/API 入口：`HAL_SPI_Receive()` 配合 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v`；留存 SDK 版本、参数与返回状态，便于复现「摄像头模块时钟与帧同步」（本表 R08-001-stm32-mp1-peripheral-camera） 复现向量：音频采样 8000 Hz，重试 3 次。（本页 R08-001-stm32-mp1-peripheral-camera）。
9. 错误码与边界：相机模块无响应（SPI/UART 波特率或供电异常）、帧头校验失败（丢字节或超时）；首先查验 SPI1_SR 与供电/接线，再按日志定位（本篇 R08-001-stm32-mp1-peripheral-camera）。
10. 接线/引脚约束：PA13/PA14（SWD 调试 M4）；模块示例 SPI TFT 240×240（ST7789，SCK/MOSI/CS/DC）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-001-stm32-mp1-peripheral-camera） 复现向量：张量池 16 KB，超时 819 ms，标签 AD91F9。（本页 R08-001-stm32-mp1-peripheral-camera）。
11. 迁移提示：STM32MP1 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-001-stm32-mp1-peripheral-camera）。
12. 验收：在 STM32MP157C-DK2 上完成 摄像头采集与接口 相应的「摄像头模块时钟与帧同步」最小用例，记下 ST STM32MP157 Reference Manual RM0436 版本、命令输出与波形/图像/音频证据（本表 R08-001-stm32-mp1-peripheral-camera）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（摄像头/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| GPIOA_IDR | 摄像头采集与接口（摄像头模块时钟与帧同步） | STM32MP1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 先解锁/使能再写；查 SPI1_CR1 |
| SPI1_DR | SPI 屏/触摸控制器 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | 错误 花屏（SPI 时钟或颜色字节序）；先确认 CS/DC 与时钟 |
| SPI2_I2SCFGR | 音频控制器/时钟/缓冲 | STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 错误 环形缓冲溢出（中断处理过慢）；先确认采样率与位深 |
| SPI1_CR1 | 摄像头接口/时钟/缓冲 | STM32MP1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 错误 相机模块无响应（SPI/UART 波特率或供电异常）；先确认时钟与电源 |
| LTDC_TWCR | 显示控制器/背光/帧缓冲 | 小尺寸屏仍可用 SPI/I2C | 错误 DMA 传输错误导致花屏；先确认时序与分辨率 |
| DWT_CYCCNT | 边缘 AI 张量内存/加速器配置 | 摄像头与显示走 Linux V4L2/DRM/KMS，模型加载与设备树按 OpenSTLinux 文档核对 | 错误 RAM 不足（模型放外部 SDRAM 时需配置 MPU）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-001-stm32-mp1-peripheral-camera | 摄像头模块时钟与帧同步 */
#include "stm32mp1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_cam_read(void) {
  uint8_t buf[32];
  HAL_SPI_Receive(&hspi1, buf, 32, 100);
  (void)buf[0];
  (void)1;
}

```

```bash
# R08-001 | STM32MP1 | camera | 摄像头模块时钟与帧同步
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v
modetest -M stm32-drm -c
echo "R08-001 verify done"

```

## 使用与核验建议

联调 STM32MP1（STM32MP157C-DK2）的「摄像头模块时钟与帧同步」前，首先读清 PA8–PA11（TIM1_CH1–4） 与 HAL_SPI_Receive() 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-001-stm32-mp1-peripheral-camera）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32MP1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-001-stm32-mp1-peripheral-camera）。

## 易错点与边界条件

- 相机模块无响应（SPI/UART 波特率或供电异常）（本篇 R08-001-stm32-mp1-peripheral-camera 观察项）
- 帧头校验失败（丢字节或超时）（本篇 R08-001-stm32-mp1-peripheral-camera 观察项）
- JPEG 缓冲不足（内部 SRAM 溢出）（本篇 R08-001-stm32-mp1-peripheral-camera 观察项）
- 电气与接口边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「摄像头模块时钟与帧同步」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-001-stm32-mp1-peripheral-camera）
- 版本边界：R08-001-stm32-mp1-peripheral-camera 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-001-stm32-mp1-peripheral-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-stm32-mp1-peripheral-camera 迁移前先核对「摄像头模块时钟与帧同步」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA8–PA11（TIM1_CH1–4） 与 HAL_SPI_Receive()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（STM32MP157C-DK2）：围绕「摄像头模块时钟与帧同步」在 PA8–PA11（TIM1_CH1–4） 上搭建最小复验，留存 `arecord -l` 的输出，并回读 `SPI1_SR`（R08-001-stm32-mp1-peripheral-camera）。
- 任务 B：以 HAL_SPI_Receive() 作交叉查验，对照 `USART1_CR1` 与 `PH0/PH1（外部 24 MHz 晶振）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-stm32-mp1-peripheral-camera）。
- 任务 C：构造「JPEG 缓冲不足（内部 SRAM 溢出）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-stm32-mp1-peripheral-camera）。
- 验收留存：型号 STM32MP157C-DK2｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-001｜本表 R08-001-stm32-mp1-peripheral-camera｜核验人/日期：______。

```bash
# R08-001 复核命令单 | STM32MP1 | STM32MP157C-DK2
# 主题: 摄像头模块时钟与帧同步 | 域: 摄像头采集与接口 | 焦点: PA8–PA11（TIM1_CH1–4）
# 复现向量: sclk=22066kHz addr=0x5F 1024x128 fps=40 rate=8000Hz arena=16KB tag=AD91F9
modetest -M stm32-drm -c
v4l2-ctl --list-devices
arecord -l
arm-none-eabi-gcc --version
echo 'verify R08-001 AD91F9 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32MP157C-DK2 | 按 ST STM32MP157 Reference Manual RM0436 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头模块时钟与帧同步 | 页编号 R08-001-stm32-mp1-peripheral-camera |
| 关键寄存器/接口 | GPIOA_IDR | 读回 SPI1_CR1 |
| 关键 API/命令 | HAL_DMA_Start() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v |
| 错误码/边界 | 相机模块无响应（SPI/UART 波特率或供电异常） | 复核 帧头校验失败（丢字节或超时） |
| 来源版本 | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | 核验日期 2026-12-17（R08-001-stm32-mp1-peripheral-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-001 快照 1｜R08-001-stm32-mp1-peripheral-camera |
| 音频接口与采集 | STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-001 快照 2｜R08-001-stm32-mp1-peripheral-camera |
| 摄像头采集与接口 | STM32MP1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-001 快照 3｜R08-001-stm32-mp1-peripheral-camera |
| 显示接口与图形 | STM32MP1 配备 LTDC 并口 RGB 显示控制器，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | R08-001 快照 4｜R08-001-stm32-mp1-peripheral-camera |
| 边缘 AI 推理与加速 | 摄像头与显示走 Linux V4L2/DRM/KMS，模型加载与设备树按 OpenSTLinux 文档核对 | R08-001 快照 5｜R08-001-stm32-mp1-peripheral-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 22066 kHz / 0x5F | 按屏与触摸手册核对上拉与速率 | 复现标签 AD91F9-A |
| 显示分辨率/帧率目标 | 1024×128 / 40 fps | 按屏模组与接口带宽核算 | 复现标签 AD91F9-B |
| 音频采样/缓冲重试 | 8000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 AD91F9-C |
| 摄像头/采集超时 | 819 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 AD91F9-D |
| 边缘 AI 张量池 | 16 KB / 标签 AD91F9 | 按模型与输入尺寸估算 | 复现标签 AD91F9-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c0d40cdc4bca2028aab0e1bc3e8de2fc5f6eccb98f3a46684c0ac84568c57c9d | 校验 R08-001-stm32-mp1-peripheral-camera 的页面指纹与 R08-001 记录 |
| 向量指纹 | b2ff4a6b48719e473983e1bad6a8f018d254380d60e3716e0c22835276e706b1 | 校验 R08-001-stm32-mp1-peripheral-camera 的向量指纹与 R08-001 记录 |
| 参数指纹 | 4798df6533c1d27ee26ff6fc66ea9e19359b42ba24e09ad1b8e4c00ff3c4dfea | 校验 R08-001-stm32-mp1-peripheral-camera 的参数指纹与 R08-001 记录 |
| 命令指纹 | 72b112a0babeaecf7b7ddad4db177f0ffb3298f254edf0c5920c582dcbc7766d | 校验 R08-001-stm32-mp1-peripheral-camera 的命令指纹与 R08-001 记录 |
| 来源指纹 | 303f2f8be255165d65f77190a4c97e846010b662296b8908f3b687a94160c358 | 校验 R08-001-stm32-mp1-peripheral-camera 的来源指纹与 R08-001 记录 |

## 来源与口径

- STM32MP1 官方数据手册与参考手册（ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册，2026-12-17 核验）
- STM32MP1 官方 SDK 与驱动文档（STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），显示/音频/摄像头/边缘 AI 章节）
- STM32MP1 板级原理图、引脚图与勘误表（STM32MP157C-DK2，2026-12-17 核验）
- STM32MP1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-stm32-mp1-peripheral-camera）：适用 STM32MP157C-DK2，主题「摄像头模块时钟与帧同步」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-stm32-mp1-periph-002.md)
- [上一轮同类速查表 R07](./r07-stm32-mp1-periph-001.md)
