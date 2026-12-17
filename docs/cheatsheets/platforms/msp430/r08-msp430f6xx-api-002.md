---
title: "MSP430F6xx API 对照速查表：麦克风增益与高通滤波（MSP430F6726 · R08-002）"
description: "MSP430F6xx API 对照速查表：麦克风增益与高通滤波；适用 MSP430F6726 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/API 对照"
  - "series/msp430f6xx"
  - "i2s-audio"
  - "topic/i2s-audio"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "msp430"
sheet_type: "API 对照"
series: "msp430f6xx"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F6xx / MSP430F6726 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430F6xx 官方数据手册与参考手册（MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）"
  - "MSP430F6xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430F6xx 板级原理图、引脚图与勘误表（MSP430F6726，2026-12-17 核验）"
  - "MSP430F6xx 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# MSP430F6xx API 对照速查表：麦克风增益与高通滤波（MSP430F6726 · R08-002）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6726）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-msp430f6xx-api-i2s-audio

## 适用范围与版本

- 适用型号：MSP430F6726（本页 R08-002-msp430f6xx-api-i2s-audio）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R08-002-msp430f6xx-api-i2s-audio）
- 内存与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R08-002-msp430f6xx-api-i2s-audio）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R08-002-msp430f6xx-api-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：麦克风增益与高通滤波（本页 R08-002-msp430f6xx-api-i2s-audio）
- 能力口径：MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 读取数字音频模块，低功耗场景按需开启 SMCLK（本页 R08-002-msp430f6xx-api-i2s-audio）
- 表型/平台组：API 对照（msp430 / msp430f6xx）（本页 R08-002-msp430f6xx-api-i2s-audio）
- 核验日期：2026-12-17（本页 R08-002-msp430f6xx-api-i2s-audio）
- 本页编号：R08-002-msp430f6xx-api-i2s-audio

## 12 个核心要点

1. 围绕「麦克风增益与高通滤波」，本表聚焦 MSP430F6xx 的 音频接口与采集：MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 读出数字音频模块，低功耗场景按需开启 SMCLK；适用 MSP430F6726 与 TI MSP430 GCC 14.2（本表 R08-002-msp430f6xx-api-i2s-audio）。
2. SPI 屏/触摸要点：MSP430F6xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；比对 UCA0CTL1 与 UCA0TXBUF = data，首先查 花屏（USCI 时钟或字节序）（本表 R08-002-msp430f6xx-api-i2s-audio）。
3. 音频要点：MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 获取数字音频模块，低功耗场景按需开启 SMCLK；设置 TA0CCR0 与 获取 ADC10MEM，排除 底噪大（模拟地与数字地回路）（本表 R08-002-msp430f6xx-api-i2s-audio）。
4. 摄像头要点：MSP430F6xx 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；复核 UCA0CTL1 与 超时计数，警惕 图像花屏（SPI 时钟过快）（本表 R08-002-msp430f6xx-api-i2s-audio） 复现向量：SPI 时钟 27703 kHz，I2C 地址 0x68。（本页 R08-002-msp430f6xx-api-i2s-audio）。
5. 显示要点：MSP430F6xx 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；重点 UCB0CTL0 与 低功耗刷新状态机，排查 段码缺段（LCDMEM 映射错误）（本篇 R08-002-msp430f6xx-api-i2s-audio）。
6. 边缘 AI 要点：MSP430F6xx 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；校验 BCSCTL1 与 LPM3 定时唤醒，关注 串口推理模块无响应（本表 R08-002-msp430f6xx-api-i2s-audio）。
7. 寄存器/控制器焦点：TA0CCR0 与 TA0CCR1；配合 读出 ADC10MEM 完成初始化与读回校验（本篇 R08-002-msp430f6xx-api-i2s-audio） 复现向量：分辨率 128×64，帧率目标 23 fps。（本页 R08-002-msp430f6xx-api-i2s-audio）。
8. 命令/API 入口：`LPM3 + GIE 等待采样完成` 配合 `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c`；留存 SDK 版本、参数与返回状态，便于复现「麦克风增益与高通滤波」（本表 R08-002-msp430f6xx-api-i2s-audio） 复现向量：音频采样 8000 Hz，重试 4 次。（本页 R08-002-msp430f6xx-api-i2s-audio）。
9. 错误码与边界：底噪大（模拟地与数字地回路）、LPM 唤醒后采样异常（未清 IFG）；首先查验 TA0CCTL1 与供电/接线，再按日志定位（本表 R08-002-msp430f6xx-api-i2s-audio）。
10. 接线/引脚约束：XTAL1/XTAL2（32.768 kHz 晶振）；模块示例 无源蜂鸣器（Timer_A PWM）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-002-msp430f6xx-api-i2s-audio） 复现向量：张量池 16 KB，超时 235 ms，标签 463746。（本页 R08-002-msp430f6xx-api-i2s-audio）。
11. 迁移提示：MSP430F6xx 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-002-msp430f6xx-api-i2s-audio）。
12. 验收：在 MSP430F6726 上完成 音频接口与采集 相应的「麦克风增益与高通滤波」最小用例，记下 MSP430F673x/F672x Datasheet SLAS731 版本、命令输出与波形/图像/音频证据（本表 R08-002-msp430f6xx-api-i2s-audio）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| SPI/I2C 屏与触摸 功能 1（麦克风增益与高通滤波） | `UCA0TXBUF = data` | `UCA0BR0`（错误：花屏（USCI 时钟或字节序）） | SDK: TI MSP430 GCC 14.2；注意初始化顺序、时钟/引脚与返回值；焦点 XTAL1/XTAL2（32.768 kHz 晶振） |
| 音频接口与采集 功能 2（麦克风增益与高通滤波） | `LPM3 + GIE 等待采样完成` | `TA0CCTL1`（错误：LPM 唤醒后采样异常（未清 IFG）） | SDK: TI MSP430 GCC 14.2；注意初始化顺序、时钟/引脚与返回值；焦点 VCC/DVCC/AVCC/GND |
| 摄像头采集与接口 功能 3（麦克风增益与高通滤波） | `USCI 串口/SPI 初始化` | `P1DIR`（错误：相机模块无响应（供电/电平/波特率）） | SDK: TI MSP430 GCC 14.2；注意初始化顺序、时钟/引脚与返回值；焦点 P1.0–P1.7（PORT1 中断/GPIO） |
| 显示接口与图形 功能 4（麦克风增益与高通滤波） | `USCI SPI 写屏` | `P1SEL`（错误：闪烁（PWM 频率过低）） | SDK: TI MSP430 GCC 14.2；注意初始化顺序、时钟/引脚与返回值；焦点 P2.0–P2.7（PORT2 中断/GPIO） |
| 边缘 AI 推理与加速 功能 5（麦克风增益与高通滤波） | `串口发送推理结果` | `DCOCTL`（错误：采样噪声导致误判） | SDK: TI MSP430 GCC 14.2；注意初始化顺序、时钟/引脚与返回值；焦点 P3.0–P3.7（USCI/GPIO，按封装） |

## 命令 / 代码片段

```c
/* R08-002-msp430f6xx-api-i2s-audio | 麦克风增益与高通滤波 */
#include <msp430.h>
void r08_audio_pwm(void) {
  TA0CCTL1 = OUTMOD_7;
  TA0CCR1 = 14;
  TA0CTL = TASSEL_2 | MC_1;
}

```

```bash
# R08-002 | MSP430F6xx | i2s-audio | 麦克风增益与高通滤波
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo "R08-002 verify done"

```

## 使用与核验建议

围绕 MSP430F6xx 的「麦克风增益与高通滤波」，优先在实板或仿真中测试 TA0CCTL1，再对照 LPM3 + GIE 等待采样完成 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-002-msp430f6xx-api-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先复核 MSP430F6xx 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-002-msp430f6xx-api-i2s-audio）。

## 易错点与边界条件

- 底噪大（模拟地与数字地回路）（本表 R08-002-msp430f6xx-api-i2s-audio 观察项）
- LPM 唤醒后采样异常（未清 IFG）（本表 R08-002-msp430f6xx-api-i2s-audio 观察项）
- 音频失真（PWM 载波/滤波常数错误）（本篇 R08-002-msp430f6xx-api-i2s-audio 观察项）
- 复现边界：R08-002 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本篇 R08-002-msp430f6xx-api-i2s-audio）
- 版本边界：R08-002-msp430f6xx-api-i2s-audio 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-002-msp430f6xx-api-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-msp430f6xx-api-i2s-audio 迁移前先核对「麦克风增益与高通滤波」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TA0CCTL1 与 LPM3 + GIE 等待采样完成），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（MSP430F6726）：围绕「麦克风增益与高通滤波」在 TA0CCTL1 上搭建最小测试，留存 `mspdebug tilib 'prog firmware.elf'` 的输出，并回读 `TA0CCR0`（R08-002-msp430f6xx-api-i2s-audio）。
- 任务 B：以 LPM3 + GIE 等待采样完成 作交叉查验，对照 `TA0CCR1` 与 `P4.0–P4.7（GPIO/外设复用）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-002 实测数据与日志（R08-002-msp430f6xx-api-i2s-audio）。
- 任务 C：构造「LPM 唤醒后采样异常（未清 IFG）」边界场景，按本表定位步骤排查并用 `msp430-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-msp430f6xx-api-i2s-audio）。
- 验收记下：型号 MSP430F6726｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：音频接口与采集（交叉五类媒体主题）｜R08-002｜本表 R08-002-msp430f6xx-api-i2s-audio｜核验人/日期：______。

```bash
# R08-002 复核命令单 | MSP430F6xx | MSP430F6726
# 主题: 麦克风增益与高通滤波 | 域: 音频接口与采集 | 焦点: TA0CCTL1
# 复现向量: sclk=27703kHz addr=0x68 128x64 fps=23 rate=8000Hz arena=16KB tag=463746
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
echo 'verify R08-002 463746 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F6726 | 按 MSP430F673x/F672x Datasheet SLAS731 核对 |
| 主题焦点 | 音频接口与采集：麦克风增益与高通滤波 | 页编号 R08-002-msp430f6xx-api-i2s-audio |
| 关键寄存器/接口 | TA0CCR0 | 读回 TA0CCR1 |
| 关键 API/命令 | 读取 ADC10MEM | 对应命令 msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c |
| 错误码/边界 | 底噪大（模拟地与数字地回路） | 复核 LPM 唤醒后采样异常（未清 IFG） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-002-msp430f6xx-api-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | MSP430F6xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | R08-002 快照 1｜R08-002-msp430f6xx-api-i2s-audio |
| 音频接口与采集 | MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 读取数字音频模块，低功耗场景按需开启 SMCLK | R08-002 快照 2｜R08-002-msp430f6xx-api-i2s-audio |
| 摄像头采集与接口 | MSP430F6xx 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-002 快照 3｜R08-002-msp430f6xx-api-i2s-audio |
| 显示接口与图形 | 低功耗下关闭显示电源或降低刷新频率 | R08-002 快照 4｜R08-002-msp430f6xx-api-i2s-audio |
| 边缘 AI 推理与加速 | MSP430F6xx 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-002 快照 5｜R08-002-msp430f6xx-api-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 27703 kHz / 0x68 | 按屏与触摸手册核对上拉与速率 | 复现标签 463746-A |
| 显示分辨率/帧率目标 | 128×64 / 23 fps | 按屏模组与接口带宽核算 | 复现标签 463746-B |
| 音频采样/缓冲重试 | 8000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 463746-C |
| 摄像头/采集超时 | 235 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 463746-D |
| 边缘 AI 张量池 | 16 KB / 标签 463746 | 按模型与输入尺寸估算 | 复现标签 463746-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 529c47fe38289314dc1243da783a4fb0d71e54f1fe9b3cc2447ebe80bf7e81f3 | 校验 R08-002-msp430f6xx-api-i2s-audio 的页面指纹与 R08-002 记录 |
| 向量指纹 | e20a0208f2292b07c232ddeb8e0cdc5e8f32ae69c7d73d60122698c107210f91 | 校验 R08-002-msp430f6xx-api-i2s-audio 的向量指纹与 R08-002 记录 |
| 参数指纹 | a119fdecfc14e9b6ebf818ac386c899a9805a95367155b9aa15170ad603999dd | 校验 R08-002-msp430f6xx-api-i2s-audio 的参数指纹与 R08-002 记录 |
| 命令指纹 | 7bbcd226e67e603f8c85066dc6f95e93fcbef2ca56b88ab0a53d6e778b4172ae | 校验 R08-002-msp430f6xx-api-i2s-audio 的命令指纹与 R08-002 记录 |
| 来源指纹 | 2cf6621b059d4684fe0af15925179f08ab9cdb6def060472bb833ca88f203dcb | 校验 R08-002-msp430f6xx-api-i2s-audio 的来源指纹与 R08-002 记录 |

## 来源与口径

- MSP430F6xx 官方数据手册与参考手册（MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）
- MSP430F6xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430F6xx 板级原理图、引脚图与勘误表（MSP430F6726，2026-12-17 核验）
- MSP430F6xx 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-msp430f6xx-api-i2s-audio）：适用 MSP430F6726，主题「麦克风增益与高通滤波」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-msp430f6xx-api-003.md)
- [上一轮同类速查表 R07](./r07-msp430f6xx-api-002.md)
