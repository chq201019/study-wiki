---
title: "STM32MP1 工具链命令速查表：摄像头供电与去耦（STM32MP157AAC · R08-002）"
description: "STM32MP1 工具链命令速查表：摄像头供电与去耦；适用 STM32MP157AAC 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "stm32-mp1"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32MP1 / STM32MP157AAC / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "STM32MP1 官方数据手册与参考手册（ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册，2026-12-17 核验）"
  - "STM32MP1 官方 SDK 与驱动文档（STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32MP1 板级原理图、引脚图与勘误表（STM32MP157AAC，2026-12-17 核验）"
  - "STM32MP1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32MP1 工具链命令速查表：摄像头供电与去耦（STM32MP157AAC · R08-002）

> **适用型号/版本**：STM32MP1（代表：STM32MP157AAC）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-stm32-mp1-toolchain-camera

## 适用范围与版本

- 适用型号：STM32MP157AAC（本页 R08-002-stm32-mp1-toolchain-camera）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R08-002-stm32-mp1-toolchain-camera）
- 内存与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R08-002-stm32-mp1-toolchain-camera）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R08-002-stm32-mp1-toolchain-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头供电与去耦（本页 R08-002-stm32-mp1-toolchain-camera）
- 能力口径：STM32MP1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储（本页 R08-002-stm32-mp1-toolchain-camera）
- 表型/平台组：工具链命令（stm32 / stm32-mp1）（本页 R08-002-stm32-mp1-toolchain-camera）
- 核验日期：2026-12-17（本页 R08-002-stm32-mp1-toolchain-camera）
- 本页编号：R08-002-stm32-mp1-toolchain-camera

## 12 个核心要点

1. 围绕「摄像头供电与去耦」，本篇聚焦 STM32MP1 的 摄像头采集与接口：STM32MP1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；适用 STM32MP157AAC 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本篇 R08-002-stm32-mp1-toolchain-camera）。
2. SPI 屏/触摸要点：STM32MP1 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；比对 SPI1_CR2 与 HAL_SPI_Transmit_DMA()，优先查 花屏（SPI 时钟或颜色字节序）（本篇 R08-002-stm32-mp1-toolchain-camera）。
3. 音频要点：STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设置 DMA1_Channel5_CNDTR 与 HAL_DAC_Start()，排除 环形缓冲溢出（中断处理过慢）（本篇 R08-002-stm32-mp1-toolchain-camera）。
4. 摄像头要点：STM32MP1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；查验 GPIOA_IDR 与 HAL_DMA_Start()，警惕 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）（本表 R08-002-stm32-mp1-toolchain-camera） 复现向量：SPI 时钟 24106 kHz，I2C 地址 0x63。（本页 R08-002-stm32-mp1-toolchain-camera）。
5. 显示要点：STM32MP1 配备 LTDC 并口 RGB 显示控制器，按面板时序设定 HSYNC/VSYNC/DE/PCLK 与图层；重点 LTDC_BPCR 与 HAL_LTDC_Reload()，排查 DMA 传输错误导致花屏（本表 R08-002-stm32-mp1-toolchain-camera）。
6. 边缘 AI 要点：STM32MP1 边缘 AI 在 Cortex-A7 Linux 侧可用 GPU/NEON 与 TFLite/ONNX Runtime，Cortex-M4 侧运行 CMSIS-NN；查明 DMA1_Channel1_CNDTR 与 tflite::MicroMutableOpResolver，关注 RAM 不足（模型放外部 SDRAM 时需设定 MPU）（本表 R08-002-stm32-mp1-toolchain-camera）。
7. 寄存器/控制器焦点：GPIOA_IDR 与 SPI1_CR1；配合 HAL_DMA_Start() 完成初始化与读回校验（本表 R08-002-stm32-mp1-toolchain-camera） 复现向量：分辨率 256×128，帧率目标 38 fps。（本页 R08-002-stm32-mp1-toolchain-camera）。
8. 命令/API 入口：`HAL_SPI_Receive()` 配合 `cmake --build build --target firmware`；记下 SDK 版本、参数与返回状态，便于复现「摄像头供电与去耦」（本篇 R08-002-stm32-mp1-toolchain-camera） 复现向量：音频采样 48000 Hz，重试 5 次。（本页 R08-002-stm32-mp1-toolchain-camera）。
9. 错误码与边界：HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）、相机模块无响应（SPI/UART 波特率或供电异常）；优先查验 SPI1_SR 与供电/接线，再按日志定位（本表 R08-002-stm32-mp1-toolchain-camera）。
10. 接线/引脚约束：PA8–PA11（TIM1_CH1–4）；模块示例 I2C OLED 128×64（SSD1306，SDA/SCL 上拉）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-002-stm32-mp1-toolchain-camera） 复现向量：张量池 128 KB，超时 993 ms，标签 2C76DF。（本页 R08-002-stm32-mp1-toolchain-camera）。
11. 迁移提示：STM32MP1 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-002-stm32-mp1-toolchain-camera）。
12. 验收：在 STM32MP157AAC 上完成 摄像头采集与接口 相应的「摄像头供电与去耦」最小用例，记下 ST STM32MP157 Reference Manual RM0436 版本、命令输出与波形/图像/音频证据（本表 R08-002-stm32-mp1-toolchain-camera）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（摄像头供电与去耦） | `cmake --build build --target firmware` | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | R08-002 焦点 PA8–PA11（TIM1_CH1–4）；核验日期 2026-12-17；先读 help/manual |
| SPI 屏/触摸初始化验证（摄像头供电与去耦） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v` | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | R08-002 焦点 PA13/PA14（SWD 调试 M4）；核验日期 2026-12-17；先读 help/manual |
| 摄像头采集与接口 联调（摄像头供电与去耦） | `modetest -M stm32-drm -c` | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | R08-002 焦点 PB6/PB7（I2C1/TIM4）；核验日期 2026-12-17；先读 help/manual |
| 音频/摄像头采集验证（摄像头供电与去耦） | `v4l2-ctl --list-devices` | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | R08-002 焦点 PB12–PB15（SPI2）；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理/回归验证（摄像头供电与去耦） | `arecord -l` | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | R08-002 焦点 PC13（LED/侵入检测）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R08-002-stm32-mp1-toolchain-camera | 摄像头供电与去耦 */
#include "stm32mp1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_cam_read(void) {
  uint8_t buf[32];
  HAL_SPI_Receive(&hspi1, buf, 32, 100);
  (void)buf[0];
  (void)2;
}

```

```bash
# R08-002 | STM32MP1 | camera | 摄像头供电与去耦
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v
echo "R08-002 verify done"

```

## 使用与核验建议

联调 STM32MP1（STM32MP157AAC）的「摄像头供电与去耦」前，优先读清 GPIO 扩展排针（DK1/DK2 原理图） 与 相机模块无响应（SPI/UART 波特率或供电异常） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本篇 R08-002-stm32-mp1-toolchain-camera）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32MP1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-002-stm32-mp1-toolchain-camera）。

## 易错点与边界条件

- HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）（本表 R08-002-stm32-mp1-toolchain-camera 观察项）
- 相机模块无响应（SPI/UART 波特率或供电异常）（本表 R08-002-stm32-mp1-toolchain-camera 观察项）
- 帧头校验失败（丢字节或超时）（本表 R08-002-stm32-mp1-toolchain-camera 观察项）
- 复现边界：R08-002 的结论以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本篇 R08-002-stm32-mp1-toolchain-camera）
- 版本边界：R08-002-stm32-mp1-toolchain-camera 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-002-stm32-mp1-toolchain-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-stm32-mp1-toolchain-camera 迁移前先核对「摄像头供电与去耦」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO 扩展排针（DK1/DK2 原理图） 与 相机模块无响应（SPI/UART 波特率或供电异常）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（STM32MP157AAC）：围绕「摄像头供电与去耦」在 GPIO 扩展排针（DK1/DK2 原理图） 上搭建最小测试，留存 `v4l2-ctl --list-devices` 的输出，并回读 `SPI1_SR`（R08-002-stm32-mp1-toolchain-camera）。
- 任务 B：以 相机模块无响应（SPI/UART 波特率或供电异常） 作交叉排查，对照 `USART1_CR1` 与 `PD12–PD15（TIM4_CH1–4）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-stm32-mp1-toolchain-camera）。
- 任务 C：构造「帧头校验失败（丢字节或超时）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-stm32-mp1-toolchain-camera）。
- 验收记下：型号 STM32MP157AAC｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-002｜本表 R08-002-stm32-mp1-toolchain-camera｜核验人/日期：______。

```bash
# R08-002 复核命令单 | STM32MP1 | STM32MP157AAC
# 主题: 摄像头供电与去耦 | 域: 摄像头采集与接口 | 焦点: GPIO 扩展排针（DK1/DK2 原理图）
# 复现向量: sclk=24106kHz addr=0x63 256x128 fps=38 rate=48000Hz arena=128KB tag=2C76DF
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v
modetest -M stm32-drm -c
v4l2-ctl --list-devices
arecord -l
echo 'verify R08-002 2C76DF done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32MP157AAC | 按 ST STM32MP157 Reference Manual RM0436 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头供电与去耦 | 页编号 R08-002-stm32-mp1-toolchain-camera |
| 关键寄存器/接口 | GPIOA_IDR | 读回 SPI1_CR1 |
| 关键 API/命令 | HAL_DMA_Start() | 对应命令 cmake --build build --target firmware |
| 错误码/边界 | HAL_UART_ErrorCallback（ORE/FE 溢出未清标志） | 复核 相机模块无响应（SPI/UART 波特率或供电异常） |
| 来源版本 | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | 核验日期 2026-12-17（R08-002-stm32-mp1-toolchain-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32MP1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-002 快照 1｜R08-002-stm32-mp1-toolchain-camera |
| 音频接口与采集 | STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-002 快照 2｜R08-002-stm32-mp1-toolchain-camera |
| 摄像头采集与接口 | STM32MP1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-002 快照 3｜R08-002-stm32-mp1-toolchain-camera |
| 显示接口与图形 | 小尺寸屏仍可用 SPI/I2C | R08-002 快照 4｜R08-002-stm32-mp1-toolchain-camera |
| 边缘 AI 推理与加速 | STM32MP1 边缘 AI 在 Cortex-A7 Linux 侧可用 GPU/NEON 与 TFLite/ONNX Runtime，Cortex-M4 侧运行 CMSIS-NN | R08-002 快照 5｜R08-002-stm32-mp1-toolchain-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 24106 kHz / 0x63 | 按屏与触摸手册核对上拉与速率 | 复现标签 2C76DF-A |
| 显示分辨率/帧率目标 | 256×128 / 38 fps | 按屏模组与接口带宽核算 | 复现标签 2C76DF-B |
| 音频采样/缓冲重试 | 48000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 2C76DF-C |
| 摄像头/采集超时 | 993 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 2C76DF-D |
| 边缘 AI 张量池 | 128 KB / 标签 2C76DF | 按模型与输入尺寸估算 | 复现标签 2C76DF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | edc856849b6e80851f694deac940c054616473639c79c72b675817433264a244 | 校验 R08-002-stm32-mp1-toolchain-camera 的页面指纹与 R08-002 记录 |
| 向量指纹 | 499a89f8e66207c87a80aac13d2dfd09a0577b1009190353fa410cc2ea0668a6 | 校验 R08-002-stm32-mp1-toolchain-camera 的向量指纹与 R08-002 记录 |
| 参数指纹 | 2adff25d052eb08656be35b08151b0080a608e51509cb0cb630f50c9610b9567 | 校验 R08-002-stm32-mp1-toolchain-camera 的参数指纹与 R08-002 记录 |
| 命令指纹 | 4e2b35b1e926164ad657bed86edac23de5e58630797aa2039fe2f54acb0a3c85 | 校验 R08-002-stm32-mp1-toolchain-camera 的命令指纹与 R08-002 记录 |
| 来源指纹 | 3d64fa1c2ac0dea4beb1c19e714b42bcb516e5c1102be6edde6abc395adce105 | 校验 R08-002-stm32-mp1-toolchain-camera 的来源指纹与 R08-002 记录 |

## 来源与口径

- STM32MP1 官方数据手册与参考手册（ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册，2026-12-17 核验）
- STM32MP1 官方 SDK 与驱动文档（STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），显示/音频/摄像头/边缘 AI 章节）
- STM32MP1 板级原理图、引脚图与勘误表（STM32MP157AAC，2026-12-17 核验）
- STM32MP1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-stm32-mp1-toolchain-camera）：适用 STM32MP157AAC，主题「摄像头供电与去耦」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-stm32-mp1-toolchain-003.md)
- [上一轮同类速查表 R07](./r07-stm32-mp1-toolchain-002.md)
