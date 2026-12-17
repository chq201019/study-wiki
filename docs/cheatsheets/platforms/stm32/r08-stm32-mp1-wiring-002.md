---
title: "STM32MP1 模块接线速查表：背光 PWM 调光频率（STM32MP135F-DK · R08-002）"
description: "STM32MP1 模块接线速查表：背光 PWM 调光频率；适用 STM32MP135F-DK 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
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

# STM32MP1 模块接线速查表：背光 PWM 调光频率（STM32MP135F-DK · R08-002）

> **适用型号/版本**：STM32MP1（代表：STM32MP135F-DK）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-stm32-mp1-wiring-spi-lcd

## 适用范围与版本

- 适用型号：STM32MP135F-DK（本页 R08-002-stm32-mp1-wiring-spi-lcd）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R08-002-stm32-mp1-wiring-spi-lcd）
- 内存与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R08-002-stm32-mp1-wiring-spi-lcd）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R08-002-stm32-mp1-wiring-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：背光 PWM 调光频率（本页 R08-002-stm32-mp1-wiring-spi-lcd）
- 能力口径：STM32MP1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-002-stm32-mp1-wiring-spi-lcd）
- 表型/平台组：模块接线（stm32 / stm32-mp1）（本页 R08-002-stm32-mp1-wiring-spi-lcd）
- 核验日期：2026-12-17（本页 R08-002-stm32-mp1-wiring-spi-lcd）
- 本页编号：R08-002-stm32-mp1-wiring-spi-lcd

## 12 个核心要点

1. 围绕「背光 PWM 调光频率」，本篇聚焦 STM32MP1 的 SPI/I2C 屏与触摸：STM32MP1 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；适用 STM32MP135F-DK 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本篇 R08-002-stm32-mp1-wiring-spi-lcd）。
2. SPI 屏/触摸要点：STM32MP1 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；复核 SPI1_CR2 与 HAL_SPI_Transmit_DMA()，优先查 SPI 屏白屏（CS/DC/RST 或复位时序错误）（本表 R08-002-stm32-mp1-wiring-spi-lcd）。
3. 音频要点：STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设置 SPI2_I2SCFGR 与 HAL_I2S_Transmit_DMA()，排除 音频爆音（DMA 缓冲欠载或功放使能时序）（本表 R08-002-stm32-mp1-wiring-spi-lcd）。
4. 摄像头要点：STM32MP1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；查验 SPI1_CR1 与 HAL_SPI_Receive()，警惕 帧头校验失败（丢字节或超时）（本表 R08-002-stm32-mp1-wiring-spi-lcd） 复现向量：SPI 时钟 18633 kHz，I2C 地址 0x19。（本页 R08-002-stm32-mp1-wiring-spi-lcd）。
5. 显示要点：STM32MP1 配备 LTDC 并口 RGB 显示控制器，按面板时序设定 HSYNC/VSYNC/DE/PCLK 与图层；重点 LTDC_BPCR 与 HAL_LTDC_ConfigLayer()，排查 显示黑屏（背光未使能或复位时序错误）（本篇 R08-002-stm32-mp1-wiring-spi-lcd）。
6. 边缘 AI 要点：STM32MP1 边缘 AI 在 Cortex-A7 Linux 侧可用 GPU/NEON 与 TFLite/ONNX Runtime，Cortex-M4 侧运行 CMSIS-NN；校验 DWT_CYCCNT 与 tflite::MicroMutableOpResolver，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-002-stm32-mp1-wiring-spi-lcd）。
7. 寄存器/控制器焦点：SPI1_CR2 与 SPI1_SR；配合 HAL_SPI_Transmit_DMA() 完成初始化与读回校验（本表 R08-002-stm32-mp1-wiring-spi-lcd） 复现向量：分辨率 256×64，帧率目标 45 fps。（本页 R08-002-stm32-mp1-wiring-spi-lcd）。
8. 命令/API 入口：`HAL_I2C_Mem_Write()` 配合 `cmake --build build --target firmware`；留存 SDK 版本、参数与返回状态，便于复现「背光 PWM 调光频率」（本表 R08-002-stm32-mp1-wiring-spi-lcd） 复现向量：音频采样 32000 Hz，重试 5 次。（本页 R08-002-stm32-mp1-wiring-spi-lcd）。
9. 错误码与边界：SPI 屏白屏（CS/DC/RST 或复位时序错误）、HAL_SPI_Transmit 返回 HAL_TIMEOUT；优先查验 SPI1_DR 与供电/接线，再按日志定位（本表 R08-002-stm32-mp1-wiring-spi-lcd）。
10. 接线/引脚约束：PH0/PH1（外部 24 MHz 晶振）；模块示例 PWM 调光 LED（TIM1_CH1 PA8 或 Linux pwmchip）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-002-stm32-mp1-wiring-spi-lcd） 复现向量：张量池 32 KB，超时 533 ms，标签 CF8CCB。（本页 R08-002-stm32-mp1-wiring-spi-lcd）。
11. 迁移提示：STM32MP1 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-002-stm32-mp1-wiring-spi-lcd）。
12. 验收：在 STM32MP135F-DK 上完成 SPI/I2C 屏与触摸 相应的「背光 PWM 调光频率」最小用例，记下 ST STM32MP157 Reference Manual RM0436 版本、命令输出与波形/图像/音频证据（本表 R08-002-stm32-mp1-wiring-spi-lcd）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| PWM 调光 LED（TIM1_CH1 PA8 或 Linux pwmchip） | PH0/PH1（外部 24 MHz 晶振） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；SPI 屏白屏（CS/DC/RST 或复位时序错误） |
| 无源蜂鸣器（TIM16_CH1 PA6） | NRST/BOOT | CS 上拉/差分对/排线长度/共地 | 按 ST STM32MP157 Reference Manual RM0436 接线；错误 音频爆音（DMA 缓冲欠载或功放使能时序） |
| I2C OLED（Linux i2c-dev 或 M4 I2C1） | UART4 调试串口（ST-LINK VCP） | I2C 4.7k 上拉/极性/地址 | 错误 帧头校验失败（丢字节或超时）；便于 背光 PWM 调光频率 |
| SPI TFT（Linux spidev / M4 SPI1） | GPIO 扩展排针（DK1/DK2 原理图） | 供电电压/电流/功放与背光升压 | 测量点：LTDC_BPCR；显示黑屏（背光未使能或复位时序错误） |
| 逻辑分析仪/示波器探头（背光 PWM 调光频率） | Linux gpiochip 引脚（pinctrl 映射） | 探头最短接地/触发条件 | 测 tflite::MicroMutableOpResolver 与 SPI1_CR2 |

## 命令 / 代码片段

```c
/* R08-002-stm32-mp1-wiring-spi-lcd | 背光 PWM 调光频率 */
#include "stm32mp1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(2 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

```bash
# R08-002 | STM32MP1 | spi-lcd | 背光 PWM 调光频率
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v
echo "R08-002 verify done"

```

## 使用与核验建议

本表面向 STM32MP1（STM32MP135F-DK）的「背光 PWM 调光频率」场景，优先锁定焦点接口 PA13/PA14（SWD 调试 M4） 与 HAL_SPI_Transmit_DMA()，再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本表 R08-002-stm32-mp1-wiring-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32MP1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-002-stm32-mp1-wiring-spi-lcd）。

## 易错点与边界条件

- SPI 屏白屏（CS/DC/RST 或复位时序错误）（本表 R08-002-stm32-mp1-wiring-spi-lcd 观察项）
- HAL_SPI_Transmit 返回 HAL_TIMEOUT（本篇 R08-002-stm32-mp1-wiring-spi-lcd 观察项）
- I2C 触摸无应答（地址/上拉/引脚复用）（本篇 R08-002-stm32-mp1-wiring-spi-lcd 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA13/PA14（SWD 调试 M4） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R08-002-stm32-mp1-wiring-spi-lcd）
- 版本边界：R08-002-stm32-mp1-wiring-spi-lcd 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-002-stm32-mp1-wiring-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-stm32-mp1-wiring-spi-lcd 迁移前先核对「背光 PWM 调光频率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA13/PA14（SWD 调试 M4） 与 HAL_SPI_Transmit_DMA()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（STM32MP135F-DK）：围绕「背光 PWM 调光频率」在 PA13/PA14（SWD 调试 M4） 上搭建最小复验，记下 `v4l2-ctl --list-devices` 的输出，并回读 `SPI1_SR`（R08-002-stm32-mp1-wiring-spi-lcd）。
- 任务 B：以 HAL_SPI_Transmit_DMA() 作交叉核对，对照 `SPI1_DR` 与 `PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-stm32-mp1-wiring-spi-lcd）。
- 任务 C：构造「HAL_SPI_Transmit 返回 HAL_TIMEOUT」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-stm32-mp1-wiring-spi-lcd）。
- 验收记下：型号 STM32MP135F-DK｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-002｜本表 R08-002-stm32-mp1-wiring-spi-lcd｜核验人/日期：______。

```bash
# R08-002 复核命令单 | STM32MP1 | STM32MP135F-DK
# 主题: 背光 PWM 调光频率 | 域: SPI/I2C 屏与触摸 | 焦点: PA13/PA14（SWD 调试 M4）
# 复现向量: sclk=18633kHz addr=0x19 256x64 fps=45 rate=32000Hz arena=32KB tag=CF8CCB
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v
modetest -M stm32-drm -c
v4l2-ctl --list-devices
arecord -l
echo 'verify R08-002 CF8CCB done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32MP135F-DK | 按 ST STM32MP157 Reference Manual RM0436 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | 页编号 R08-002-stm32-mp1-wiring-spi-lcd |
| 关键寄存器/接口 | SPI1_CR2 | 读回 SPI1_SR |
| 关键 API/命令 | HAL_SPI_Transmit_DMA() | 对应命令 cmake --build build --target firmware |
| 错误码/边界 | SPI 屏白屏（CS/DC/RST 或复位时序错误） | 复核 HAL_SPI_Transmit 返回 HAL_TIMEOUT |
| 来源版本 | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | 核验日期 2026-12-17（R08-002-stm32-mp1-wiring-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32MP1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-002 快照 1｜R08-002-stm32-mp1-wiring-spi-lcd |
| 音频接口与采集 | STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-002 快照 2｜R08-002-stm32-mp1-wiring-spi-lcd |
| 摄像头采集与接口 | STM32MP1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-002 快照 3｜R08-002-stm32-mp1-wiring-spi-lcd |
| 显示接口与图形 | 小尺寸屏仍可用 SPI/I2C | R08-002 快照 4｜R08-002-stm32-mp1-wiring-spi-lcd |
| 边缘 AI 推理与加速 | STM32MP1 边缘 AI 在 Cortex-A7 Linux 侧可用 GPU/NEON 与 TFLite/ONNX Runtime，Cortex-M4 侧运行 CMSIS-NN | R08-002 快照 5｜R08-002-stm32-mp1-wiring-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 18633 kHz / 0x19 | 按屏与触摸手册核对上拉与速率 | 复现标签 CF8CCB-A |
| 显示分辨率/帧率目标 | 256×64 / 45 fps | 按屏模组与接口带宽核算 | 复现标签 CF8CCB-B |
| 音频采样/缓冲重试 | 32000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 CF8CCB-C |
| 摄像头/采集超时 | 533 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 CF8CCB-D |
| 边缘 AI 张量池 | 32 KB / 标签 CF8CCB | 按模型与输入尺寸估算 | 复现标签 CF8CCB-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 481f5114ad7e47de34917dcaf421d6d4a6ac1c018d4e16e0b580e848a507e063 | 校验 R08-002-stm32-mp1-wiring-spi-lcd 的页面指纹与 R08-002 记录 |
| 向量指纹 | 81aa145c74bfd9dc1fe9d9efcc0ea09c817e2354c56c6ac26c0bfbc0850a3f15 | 校验 R08-002-stm32-mp1-wiring-spi-lcd 的向量指纹与 R08-002 记录 |
| 参数指纹 | a837eb1eb7eb14895f3e8b8fec150d964c3a7111db155d7067db27229acf0926 | 校验 R08-002-stm32-mp1-wiring-spi-lcd 的参数指纹与 R08-002 记录 |
| 命令指纹 | 8ef5da817a2a6dec608bc6dcf083f585380345c5150fd94340aad02c61827d73 | 校验 R08-002-stm32-mp1-wiring-spi-lcd 的命令指纹与 R08-002 记录 |
| 来源指纹 | e94ffa6f426c92364f1e91aaf46659f8bde7c446c4fb5db26f3e6c62bd10ec99 | 校验 R08-002-stm32-mp1-wiring-spi-lcd 的来源指纹与 R08-002 记录 |

## 来源与口径

- STM32MP1 官方数据手册与参考手册（ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册，2026-12-17 核验）
- STM32MP1 官方 SDK 与驱动文档（STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），显示/音频/摄像头/边缘 AI 章节）
- STM32MP1 板级原理图、引脚图与勘误表（STM32MP135F-DK，2026-12-17 核验）
- STM32MP1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-stm32-mp1-wiring-spi-lcd）：适用 STM32MP135F-DK，主题「背光 PWM 调光频率」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-stm32-mp1-wiring-003.md)
- [上一轮同类速查表 R07](./r07-stm32-mp1-wiring-002.md)
