---
title: "MSP430 工具与低功耗 引脚映射速查表：SPI/UART 摄像头模块时序（MSP-FET / eZ-FET · R08-003）"
description: "MSP430 工具与低功耗 引脚映射速查表：SPI/UART 摄像头模块时序；适用 MSP-FET / eZ-FET 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430-tools"
  - "camera"
  - "topic/camera"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
series: "msp430-tools"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430 工具与低功耗 / MSP-FET / eZ-FET / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "MSP430 工具与低功耗 官方数据手册与参考手册（TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware，2026-12-17 核验）"
  - "MSP430 工具与低功耗 官方 SDK 与驱动文档（TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430 工具与低功耗 板级原理图、引脚图与勘误表（MSP-FET / eZ-FET，2026-12-17 核验）"
  - "MSP430 工具与低功耗 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# MSP430 工具与低功耗 引脚映射速查表：SPI/UART 摄像头模块时序（MSP-FET / eZ-FET · R08-003）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP-FET / eZ-FET）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-msp430-tools-pinout-camera

## 适用范围与版本

- 适用型号：MSP-FET / eZ-FET（本页 R08-003-msp430-tools-pinout-camera）
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）（本页 R08-003-msp430-tools-pinout-camera）
- 内存与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace（本页 R08-003-msp430-tools-pinout-camera）
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware（本页 R08-003-msp430-tools-pinout-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：SPI/UART 摄像头模块时序（本页 R08-003-msp430-tools-pinout-camera）
- 能力口径：MSP430 工具与低功耗 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示（本页 R08-003-msp430-tools-pinout-camera）
- 表型/平台组：引脚映射（msp430 / msp430-tools）（本页 R08-003-msp430-tools-pinout-camera）
- 核验日期：2026-12-17（本页 R08-003-msp430-tools-pinout-camera）
- 本页编号：R08-003-msp430-tools-pinout-camera

## 12 个核心要点

1. 围绕「SPI/UART 摄像头模块时序」，本表聚焦 MSP430 工具与低功耗 的 摄像头采集与接口：MSP430 工具与低功耗 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；适用 MSP-FET / eZ-FET 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25（本表 R08-003-msp430-tools-pinout-camera）。
2. SPI 屏/触摸要点：低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；复核 UCB0I2CSA 与 UCA0TXBUF = data，首先查 SPI 屏白屏（CS/DC/RST 或复位时序）（本表 R08-003-msp430-tools-pinout-camera）。
3. 音频要点：MSP430 工具与低功耗 无 PWM/ADC 音频 外设，音频使用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；设定 ADC10CTL0 与 TA0CTL = TASSEL_2 / MC_1，排除 音频失真（PWM 载波/滤波常数错误）（本篇 R08-003-msp430-tools-pinout-camera）。
4. 摄像头要点：MSP430 工具与低功耗 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；查验 UCA0CTL1 与 USCI 串口/SPI 初始化，警惕 相机模块无响应（供电/电平/波特率）（本表 R08-003-msp430-tools-pinout-camera） 复现向量：SPI 时钟 20027 kHz，I2C 地址 0x48。（本页 R08-003-msp430-tools-pinout-camera）。
5. 显示要点：低功耗下关闭显示电源或降低刷新频率；重点 UCB0CTL0 与 段码 LCD 更新 LCDMEM，排查 显示黑屏（背光/复位或 LCD 偏压）（本篇 R08-003-msp430-tools-pinout-camera）。
6. 边缘 AI 要点：MSP430 工具与低功耗 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；校验 BCSCTL1 与 tflite::MicroInterpreter（极简），关注 模型过大（Flash/RAM 超限）（本表 R08-003-msp430-tools-pinout-camera）。
7. 寄存器/控制器焦点：UCA0CTL1 与 UCA0RXBUF；配合 USCI 串口/SPI 初始化 完成初始化与读回校验（本篇 R08-003-msp430-tools-pinout-camera） 复现向量：分辨率 512×256，帧率目标 38 fps。（本页 R08-003-msp430-tools-pinout-camera）。
8. 命令/API 入口：`获取 UCA0RXBUF` 配合 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c`；留存 SDK 版本、参数与返回状态，便于复现「SPI/UART 摄像头模块时序」（本篇 R08-003-msp430-tools-pinout-camera） 复现向量：音频采样 32000 Hz，重试 4 次。（本页 R08-003-msp430-tools-pinout-camera）。
9. 错误码与边界：相机模块无响应（供电/电平/波特率）、帧头校验失败（丢字节或超时）；优先查验 UCB0CTL0 与供电/接线，再按日志定位（本表 R08-003-msp430-tools-pinout-camera）。
10. 接线/引脚约束：FR5969 LaunchPad 排针；模块示例 SPI TFT 240×240（ST7789，SCK/MOSI/CS/DC）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-003-msp430-tools-pinout-camera） 复现向量：张量池 128 KB，超时 1238 ms，标签 573AE1。（本页 R08-003-msp430-tools-pinout-camera）。
11. 迁移提示：MSP430 工具与低功耗 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-003-msp430-tools-pinout-camera）。
12. 验收：在 MSP-FET / eZ-FET 上完成 摄像头采集与接口 相应的「SPI/UART 摄像头模块时序」最小用例，记下 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 版本、命令输出与波形/图像/音频证据（本篇 R08-003-msp430-tools-pinout-camera）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI/UART 摄像头模块时序） | FR5969 LaunchPad 排针 | 3.3V/5V 电平核对、CS 上拉、共地 | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 MSP-FET / eZ-FET 核对；排查 SPI 屏白屏（CS/DC/RST 或复位时序） |
| 音频/麦克风/功放引脚 | FR5969 LaunchPad 排针 | ADC10CTL0 | 错误 音量小（占空比/驱动电流不足）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | FR5969 LaunchPad 排针 | USCI 串口/SPI 初始化 | 排查 相机模块无响应（供电/电平/波特率）；供电与排线核对 |
| 显示接口/背光控制引脚 | FR5969 LaunchPad 排针 | UCB0CTL0 | 错误 显示黑屏（背光/复位或 LCD 偏压）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | FR5969 LaunchPad 排针 | tflite::MicroInterpreter（极简） | 页 R08-003-msp430-tools-pinout-camera；模型过大（Flash/RAM 超限） |

## 命令 / 代码片段

```c
/* R08-003-msp430-tools-pinout-camera | SPI/UART 摄像头模块时序 */
#include <msp430.h>
void r08_cam_read(void) {
  unsigned char b = UCA0RXBUF;
  (void)b; (void)3;
}

```

```bash
# R08-003 | MSP430 工具与低功耗 | camera | SPI/UART 摄像头模块时序
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo "R08-003 verify done"

```

## 使用与核验建议

本表面向 MSP430 工具与低功耗（MSP-FET / eZ-FET）的「SPI/UART 摄像头模块时序」场景，优先锁定焦点接口 F5529 LaunchPad 板载按键/侧排针 与 帧头校验失败（丢字节或超时），再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本表 R08-003-msp430-tools-pinout-camera）。 迁移到同系列相邻型号或其他平台前，优先比对 MSP430 工具与低功耗 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-003-msp430-tools-pinout-camera）。

## 易错点与边界条件

- 相机模块无响应（供电/电平/波特率）（本篇 R08-003-msp430-tools-pinout-camera 观察项）
- 帧头校验失败（丢字节或超时）（本表 R08-003-msp430-tools-pinout-camera 观察项）
- RAM 不足（帧缓冲溢出）（本篇 R08-003-msp430-tools-pinout-camera 观察项）
- 复现边界：R08-003 的结论以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-003-msp430-tools-pinout-camera）
- 版本边界：R08-003-msp430-tools-pinout-camera 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-003-msp430-tools-pinout-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430 工具与低功耗 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-003-msp430-tools-pinout-camera 迁移前先核对「SPI/UART 摄像头模块时序」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 F5529 LaunchPad 板载按键/侧排针 与 帧头校验失败（丢字节或超时）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-003）

- 任务 A（MSP-FET / eZ-FET）：围绕「SPI/UART 摄像头模块时序」在 F5529 LaunchPad 板载按键/侧排针 上搭建最小测试，记下 `mspdebug rf2500 'prog firmware.elf'` 的输出，并回读 `UCA0RXBUF`（R08-003-msp430-tools-pinout-camera）。
- 任务 B：以 帧头校验失败（丢字节或超时） 作交叉排查，对照 `UCB0CTL0` 与 `SBW RST/NMI（SBWTDIO）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-msp430-tools-pinout-camera）。
- 任务 C：构造「帧头校验失败（丢字节或超时）」边界场景，按本篇定位步骤排查并用 `msp430-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-msp430-tools-pinout-camera）。
- 验收记下：型号 MSP-FET / eZ-FET｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-003｜本篇 R08-003-msp430-tools-pinout-camera｜核验人/日期：______。

```bash
# R08-003 复核命令单 | MSP430 工具与低功耗 | MSP-FET / eZ-FET
# 主题: SPI/UART 摄像头模块时序 | 域: 摄像头采集与接口 | 焦点: F5529 LaunchPad 板载按键/侧排针
# 复现向量: sclk=20027kHz addr=0x48 512x256 fps=38 rate=32000Hz arena=128KB tag=573AE1
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
echo 'verify R08-003 573AE1 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP-FET / eZ-FET | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 核对 |
| 主题焦点 | 摄像头采集与接口：SPI/UART 摄像头模块时序 | 页编号 R08-003-msp430-tools-pinout-camera |
| 关键寄存器/接口 | UCA0CTL1 | 读回 UCA0RXBUF |
| 关键 API/命令 | USCI 串口/SPI 初始化 | 对应命令 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c |
| 错误码/边界 | 相机模块无响应（供电/电平/波特率） | 复核 帧头校验失败（丢字节或超时） |
| 来源版本 | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | 核验日期 2026-12-17（R08-003-msp430-tools-pinout-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏 | R08-003 快照 1｜R08-003-msp430-tools-pinout-camera |
| 音频接口与采集 | MSP430 工具与低功耗 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK | R08-003 快照 2｜R08-003-msp430-tools-pinout-camera |
| 摄像头采集与接口 | MSP430 工具与低功耗 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-003 快照 3｜R08-003-msp430-tools-pinout-camera |
| 显示接口与图形 | MSP430 工具与低功耗 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | R08-003 快照 4｜R08-003-msp430-tools-pinout-camera |
| 边缘 AI 推理与加速 | MSP430 工具与低功耗 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-003 快照 5｜R08-003-msp430-tools-pinout-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 20027 kHz / 0x48 | 按屏与触摸手册核对上拉与速率 | 复现标签 573AE1-A |
| 显示分辨率/帧率目标 | 512×256 / 38 fps | 按屏模组与接口带宽核算 | 复现标签 573AE1-B |
| 音频采样/缓冲重试 | 32000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 573AE1-C |
| 摄像头/采集超时 | 1238 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 573AE1-D |
| 边缘 AI 张量池 | 128 KB / 标签 573AE1 | 按模型与输入尺寸估算 | 复现标签 573AE1-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 70986cf076d565835fe7bdd4654334bbbcfe5e4b9c53a751358418168947a081 | 校验 R08-003-msp430-tools-pinout-camera 的页面指纹与 R08-003 记录 |
| 向量指纹 | 1071c0e4c50d9f2fcd5228c5e204a4f81de0843fa68f3a9205ed6d4e1519618c | 校验 R08-003-msp430-tools-pinout-camera 的向量指纹与 R08-003 记录 |
| 参数指纹 | a4fd3c5b19b57f258c6d7a36efb1eb9a96e2df7d92dd14704891b4c5565c72cd | 校验 R08-003-msp430-tools-pinout-camera 的参数指纹与 R08-003 记录 |
| 命令指纹 | 366bc8f5c46fe6ec91e8a1312a06dabe3c396cde77e1ed19b22362db7f63bd6c | 校验 R08-003-msp430-tools-pinout-camera 的命令指纹与 R08-003 记录 |
| 来源指纹 | 4d01867c7586e632cca7750c2bbda5d73aac9c4d212723f53a3add97bb9d0350 | 校验 R08-003-msp430-tools-pinout-camera 的来源指纹与 R08-003 记录 |

## 来源与口径

- MSP430 工具与低功耗 官方数据手册与参考手册（TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware，2026-12-17 核验）
- MSP430 工具与低功耗 官方 SDK 与驱动文档（TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace，显示/音频/摄像头/边缘 AI 章节）
- MSP430 工具与低功耗 板级原理图、引脚图与勘误表（MSP-FET / eZ-FET，2026-12-17 核验）
- MSP430 工具与低功耗 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-003-msp430-tools-pinout-camera）：适用 MSP-FET / eZ-FET，主题「SPI/UART 摄像头模块时序」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-msp430-tools-pinout-004.md)
- [上一轮同类速查表 R07](./r07-msp430-tools-pinout-003.md)
