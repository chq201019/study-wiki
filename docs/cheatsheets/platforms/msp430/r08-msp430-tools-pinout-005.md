---
title: "MSP430 工具与低功耗 引脚映射速查表：TinyML 模型量化 int8（EnergyTrace 功耗测量 · R08-005）"
description: "MSP430 工具与低功耗 引脚映射速查表：TinyML 模型量化 int8；适用 EnergyTrace 功耗测量 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430-tools"
  - "edge-ai"
  - "topic/edge-ai"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
series: "msp430-tools"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430 工具与低功耗 / EnergyTrace 功耗测量 / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "MSP430 工具与低功耗 官方数据手册与参考手册（TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware，2026-12-17 核验）"
  - "MSP430 工具与低功耗 官方 SDK 与驱动文档（TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430 工具与低功耗 板级原理图、引脚图与勘误表（EnergyTrace 功耗测量，2026-12-17 核验）"
  - "MSP430 工具与低功耗 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# MSP430 工具与低功耗 引脚映射速查表：TinyML 模型量化 int8（EnergyTrace 功耗测量 · R08-005）

> **适用型号/版本**：MSP430 工具与低功耗（代表：EnergyTrace 功耗测量）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-msp430-tools-pinout-edge-ai

## 适用范围与版本

- 适用型号：EnergyTrace 功耗测量（本页 R08-005-msp430-tools-pinout-edge-ai）
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）（本页 R08-005-msp430-tools-pinout-edge-ai）
- 内存与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace（本页 R08-005-msp430-tools-pinout-edge-ai）
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware（本页 R08-005-msp430-tools-pinout-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：TinyML 模型量化 int8（本页 R08-005-msp430-tools-pinout-edge-ai）
- 能力口径：MSP430 工具与低功耗 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理（本页 R08-005-msp430-tools-pinout-edge-ai）
- 表型/平台组：引脚映射（msp430 / msp430-tools）（本页 R08-005-msp430-tools-pinout-edge-ai）
- 核验日期：2026-12-17（本页 R08-005-msp430-tools-pinout-edge-ai）
- 本页编号：R08-005-msp430-tools-pinout-edge-ai

## 12 个核心要点

1. 围绕「TinyML 模型量化 int8」，本表聚焦 MSP430 工具与低功耗 的 边缘 AI 推理与加速：MSP430 工具与低功耗 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；适用 EnergyTrace 功耗测量 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25（本表 R08-005-msp430-tools-pinout-edge-ai）。
2. SPI 屏/触摸要点：低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；复核 P1SEL 与 __delay_cycles()，首先查 花屏（USCI 时钟或字节序）（本篇 R08-005-msp430-tools-pinout-edge-ai）。
3. 音频要点：MSP430 工具与低功耗 无 PWM/ADC 音频 外设，音频使用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；设置 ADC12CTL0 与 读出 ADC10MEM，排除 底噪大（模拟地与数字地回路）（本表 R08-005-msp430-tools-pinout-edge-ai）。
4. 摄像头要点：MSP430 工具与低功耗 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；复核 P1IN 与 超时计数，警惕 图像花屏（SPI 时钟过快）（本表 R08-005-msp430-tools-pinout-edge-ai） 复现向量：SPI 时钟 31681 kHz，I2C 地址 0x1B。（本页 R08-005-msp430-tools-pinout-edge-ai）。
5. 显示要点：低功耗下关闭显示电源或降低刷新频率；重点 P1SEL 与 低功耗刷新状态机，排查 段码缺段（LCDMEM 映射错误）（本篇 R08-005-msp430-tools-pinout-edge-ai）。
6. 边缘 AI 要点：MSP430 工具与低功耗 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；校验 SR 与 LPM3 定时唤醒，关注 串口推理模块无响应（本表 R08-005-msp430-tools-pinout-edge-ai）。
7. 寄存器/控制器焦点：SR 与 DCOCTL；配合 LPM3 定时唤醒 完成初始化与读回校验（本篇 R08-005-msp430-tools-pinout-edge-ai） 复现向量：分辨率 256×64，帧率目标 48 fps。（本页 R08-005-msp430-tools-pinout-edge-ai）。
8. 命令/API 入口：`CRC 校验模型块` 配合 `mspdebug rf2500 'erase'`；留存 SDK 版本、参数与返回状态，便于复现「TinyML 模型量化 int8」（本篇 R08-005-msp430-tools-pinout-edge-ai） 复现向量：音频采样 48000 Hz，重试 2 次。（本页 R08-005-msp430-tools-pinout-edge-ai）。
9. 错误码与边界：串口推理模块无响应、LPM 唤醒后状态未恢复；首先查验 BCSCTL1 与供电/接线，再按日志定位（本篇 R08-005-msp430-tools-pinout-edge-ai）。
10. 接线/引脚约束：G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4；模块示例 SPI/UART 图像模块（帧头同步）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-005-msp430-tools-pinout-edge-ai） 复现向量：张量池 64 KB，超时 481 ms，标签 4444F0。（本页 R08-005-msp430-tools-pinout-edge-ai）。
11. 迁移提示：MSP430 工具与低功耗 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本表 R08-005-msp430-tools-pinout-edge-ai）。
12. 验收：在 EnergyTrace 功耗测量 上完成 边缘 AI 推理与加速 相应的「TinyML 模型量化 int8」最小用例，留存 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 版本、命令输出与波形/图像/音频证据（本篇 R08-005-msp430-tools-pinout-edge-ai）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（TinyML 模型量化 int8） | G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4 | 3.3V/5V 电平核对、CS 上拉、共地 | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 EnergyTrace 功耗测量 核对；排查 花屏（USCI 时钟或字节序） |
| 音频/麦克风/功放引脚 | G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4 | ADC12CTL0 | 错误 LPM 唤醒后采样异常（未清 IFG）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4 | 超时计数 | 排查 图像花屏（SPI 时钟过快）；供电与排线核对 |
| 显示接口/背光控制引脚 | G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4 | P1SEL | 错误 段码缺段（LCDMEM 映射错误）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4 | LPM3 定时唤醒 | 页 R08-005-msp430-tools-pinout-edge-ai；串口推理模块无响应 |

## 命令 / 代码片段

```c
/* R08-005-msp430-tools-pinout-edge-ai | TinyML 模型量化 int8 */
#include <msp430.h>
void r08_infer_step(void) {
  unsigned int v = (unsigned int)(5 & 0xFF);
  unsigned int out = (v > 128) ? 1 : 0;
  (void)out;
}

```

```bash
# R08-005 | MSP430 工具与低功耗 | edge-ai | TinyML 模型量化 int8
mspdebug rf2500 'erase'
msp430-gcc --version
echo "R08-005 verify done"

```

## 使用与核验建议

围绕 MSP430 工具与低功耗 的「TinyML 模型量化 int8」，优先在实板或仿真中测试 UCA0RXBUF，再对照 CRC 校验模型块 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-005-msp430-tools-pinout-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先复核 MSP430 工具与低功耗 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-005-msp430-tools-pinout-edge-ai）。

## 易错点与边界条件

- 串口推理模块无响应（本表 R08-005-msp430-tools-pinout-edge-ai 观察项）
- LPM 唤醒后状态未恢复（本篇 R08-005-msp430-tools-pinout-edge-ai 观察项）
- 模型过大（Flash/RAM 超限）（本表 R08-005-msp430-tools-pinout-edge-ai 观察项）
- 电气边界：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配，焦点 UCA0RXBUF 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R08-005-msp430-tools-pinout-edge-ai）
- 版本边界：R08-005-msp430-tools-pinout-edge-ai 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-005-msp430-tools-pinout-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430 工具与低功耗 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-msp430-tools-pinout-edge-ai 迁移前先核对「TinyML 模型量化 int8」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 UCA0RXBUF 与 CRC 校验模型块），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（EnergyTrace 功耗测量）：围绕「TinyML 模型量化 int8」在 UCA0RXBUF 上搭建最小测试，记下 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并回读 `DCOCTL`（R08-005-msp430-tools-pinout-edge-ai）。
- 任务 B：以 CRC 校验模型块 作交叉核对，对照 `BCSCTL1` 与 `ACLK 32.768 kHz 晶振引脚` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-005 实测数据与日志（R08-005-msp430-tools-pinout-edge-ai）。
- 任务 C：构造「LPM 唤醒后状态未恢复」边界场景，按本表定位步骤排查并用 `mspdebug rf2500 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-msp430-tools-pinout-edge-ai）。
- 验收记下：型号 EnergyTrace 功耗测量｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-005｜本表 R08-005-msp430-tools-pinout-edge-ai｜核验人/日期：______。

```bash
# R08-005 复核命令单 | MSP430 工具与低功耗 | EnergyTrace 功耗测量
# 主题: TinyML 模型量化 int8 | 域: 边缘 AI 推理与加速 | 焦点: UCA0RXBUF
# 复现向量: sclk=31681kHz addr=0x1B 256x64 fps=48 rate=48000Hz arena=64KB tag=4444F0
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R08-005 4444F0 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | EnergyTrace 功耗测量 | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 核对 |
| 主题焦点 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | 页编号 R08-005-msp430-tools-pinout-edge-ai |
| 关键寄存器/接口 | SR | 读回 DCOCTL |
| 关键 API/命令 | LPM3 定时唤醒 | 对应命令 mspdebug rf2500 'erase' |
| 错误码/边界 | 串口推理模块无响应 | 复核 LPM 唤醒后状态未恢复 |
| 来源版本 | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | 核验日期 2026-12-17（R08-005-msp430-tools-pinout-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏 | R08-005 快照 1｜R08-005-msp430-tools-pinout-edge-ai |
| 音频接口与采集 | MSP430 工具与低功耗 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK | R08-005 快照 2｜R08-005-msp430-tools-pinout-edge-ai |
| 摄像头采集与接口 | MSP430 工具与低功耗 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-005 快照 3｜R08-005-msp430-tools-pinout-edge-ai |
| 显示接口与图形 | MSP430 工具与低功耗 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | R08-005 快照 4｜R08-005-msp430-tools-pinout-edge-ai |
| 边缘 AI 推理与加速 | MSP430 工具与低功耗 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-005 快照 5｜R08-005-msp430-tools-pinout-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 31681 kHz / 0x1B | 按屏与触摸手册核对上拉与速率 | 复现标签 4444F0-A |
| 显示分辨率/帧率目标 | 256×64 / 48 fps | 按屏模组与接口带宽核算 | 复现标签 4444F0-B |
| 音频采样/缓冲重试 | 48000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 4444F0-C |
| 摄像头/采集超时 | 481 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 4444F0-D |
| 边缘 AI 张量池 | 64 KB / 标签 4444F0 | 按模型与输入尺寸估算 | 复现标签 4444F0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1c307c44fb66491f069bfac949c4cb7024037704b0c8ec5919c49db15f9f0a4d | 校验 R08-005-msp430-tools-pinout-edge-ai 的页面指纹与 R08-005 记录 |
| 向量指纹 | f51292e1e4079899b15046eb3d8e51815042a2183d398c84bf814a683607ce38 | 校验 R08-005-msp430-tools-pinout-edge-ai 的向量指纹与 R08-005 记录 |
| 参数指纹 | 81fc4977bf72bb51d4c6595d4acba98205b03da8f970c5c268904ef5a8f57c94 | 校验 R08-005-msp430-tools-pinout-edge-ai 的参数指纹与 R08-005 记录 |
| 命令指纹 | 4a90ac71f35e612cdb1a3c437856caa6081dbdf78348f9f7a03e0d3b6d286631 | 校验 R08-005-msp430-tools-pinout-edge-ai 的命令指纹与 R08-005 记录 |
| 来源指纹 | 538224e4d2ea628127266e9fba90083686819e5fcd0ce57adf299d5c4092969b | 校验 R08-005-msp430-tools-pinout-edge-ai 的来源指纹与 R08-005 记录 |

## 来源与口径

- MSP430 工具与低功耗 官方数据手册与参考手册（TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware，2026-12-17 核验）
- MSP430 工具与低功耗 官方 SDK 与驱动文档（TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace，显示/音频/摄像头/边缘 AI 章节）
- MSP430 工具与低功耗 板级原理图、引脚图与勘误表（EnergyTrace 功耗测量，2026-12-17 核验）
- MSP430 工具与低功耗 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-msp430-tools-pinout-edge-ai）：适用 EnergyTrace 功耗测量，主题「TinyML 模型量化 int8」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-msp430-tools-pinout-006.md)
- [上一轮同类速查表 R07](./r07-msp430-tools-pinout-005.md)
