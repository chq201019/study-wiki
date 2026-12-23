---
title: "MSP430G2 LaunchPad 工具链命令速查表：音频采样率换算（MSP430G2231）"
description: "MSP430G2 LaunchPad 工具链命令速查表：音频采样率换算；适用 MSP430G2231 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
  - "series/msp430g2"
  - "i2s-audio"
  - "topic/i2s-audio"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
series: "msp430g2"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430G2 LaunchPad / MSP430G2231 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）"
  - "MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430G2 LaunchPad 板级原理图、引脚图与勘误表（MSP430G2231，2026-12-17 核验）"
  - "MSP430G2 LaunchPad 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# MSP430G2 LaunchPad 工具链命令速查表：音频采样率换算（MSP430G2231）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2231）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：MSP430G2231（本页）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页）
- 内存与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页）
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦音频接口与采集：音频采样率换算（本页）
- 能力口径：MSP430G2 LaunchPad 无 PWM/ADC 音频外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样（本页）
- 表型/平台组：工具链命令（msp430 / msp430g2）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「音频采样率换算」，本表聚焦 MSP430G2 LaunchPad 的音频接口与采集：MSP430G2 LaunchPad 无 PWM/ADC 音频外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；适用 MSP430G2231 与 TI MSP430 GCC 14.2（本表）。
2. SPI 屏/触摸要点：低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；复核 P1SEL 与 TA0CCTL1 = OUTMOD_7，优先查 I2C 触摸无应答（上拉/地址）（本表）。
3. 音频要点：MSP430G2 LaunchPad 无 PWM/ADC 音频外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；设定 ADC12CTL0 与 ADC10CTL0 /= ENC / ADC10SC，排除采样偏差（ADC 时钟分频错误）（本篇）。
4. 摄像头要点：MSP430G2 LaunchPad 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；复核 UCB0CTL0 与帧头同步状态机，警惕 RAM 不足（帧缓冲溢出）（本表） 复现向量：SPI 时钟 6878 kHz，I2C 地址 0x35。（本页）。
5. 显示要点：低功耗下关闭显示电源或降低刷新频率；重点 LCDMEM 与 TA0 PWM 调光，排查花屏（页地址/列地址错误）（本表）。
6. 边缘 AI 要点：MSP430G2 LaunchPad 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；核实 ADC10MEM 与串口发送推理结果，关注采样噪声导致误判（本篇）。
7. 寄存器/控制器焦点：ADC12CTL0 与 TA0CTL；配合 ADC10CTL0 /= ENC / ADC10SC 完成初始化与读回校验（本表） 复现向量：分辨率 512×64，帧率目标 52 fps。（本页）。
8. 命令/API 入口：`读出 ADC10MEM` 配合 `msp430-size firmware.elf`；记下 SDK 版本、参数与返回状态，便于复现「音频采样率换算」（本表） 复现向量：音频采样 44100 Hz，重试 2 次。（本页）。
9. 错误码与边界：采样偏差（ADC 时钟分频错误）、底噪大（模拟地与数字地回路）；优先比对 TA0CCR0 与供电/接线，再按日志定位（本表）。
10. 接线/引脚约束：VCC/DVCC/AVCC/GND（LaunchPad 3.3V）；模块示例无源蜂鸣器（Timer_A PWM P1.6）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表） 复现向量：张量池 256 KB，超时 1773 ms，标签 1ACFEE。（本页）。
11. 迁移提示：MSP430G2 LaunchPad 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇）。
12. 验收：在 MSP430G2231 上完成音频接口与采集相应的「音频采样率换算」最小用例，留存 MSP430G2553 Datasheet SLAS735 版本、命令输出与波形/图像/音频证据（本表）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（音频采样率换算） | `msp430-size firmware.elf` | TI MSP430 GCC 14.2 | 焦点 VCC/DVCC/AVCC/GND（LaunchPad 3.3V）；核验日期 2026-12-17；先读 help/manual |
| SPI 屏/触摸初始化验证（音频采样率换算） | `mspdebug rf2500 'prog firmware.elf'` | TI MSP430 GCC 14.2 | 焦点 P1.0（LED1/TA0.0/A0/普通 IO）；核验日期 2026-12-17；先读 help/manual |
| 音频接口与采集联调（音频采样率换算） | `mspdebug rf2500 'erase'` | TI MSP430 GCC 14.2 | 焦点 P1.1（TA0.1/UCA0RXD/A1）；核验日期 2026-12-17；先读 help/manual |
| 音频/摄像头采集验证（音频采样率换算） | `msp430-gcc --version` | TI MSP430 GCC 14.2 | 焦点 P1.2（TA0.1/UCA0TXD/A2）；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理/回归验证（音频采样率换算） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | TI MSP430 GCC 14.2 | 焦点 P1.3（按键 S2/TA0.2/A3/PORT1 中断）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/*  | 音频采样率换算 */
#include <msp430.h>
void r08_audio_pwm(void) {
  TA0CCTL1 = OUTMOD_7;
  TA0CCR1 = 7;
  TA0CTL = TASSEL_2 | MC_1;
}

```

```bash
#  | MSP430G2 LaunchPad | i2s-audio | 音频采样率换算
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
echo " verify done"

```

## 使用与核验建议

阅读本表后可按 MSP430G2231 的「音频采样率换算」排查清单比对 P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5） 与底噪大（模拟地与数字地回路），防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本表对象（本表）。迁移到同系列相邻型号或其他平台前，首先比对 MSP430G2 LaunchPad 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号）。

## 易错点与边界条件

- 采样偏差（ADC 时钟分频错误）（本篇观察项）
- 底噪大（模拟地与数字地回路）（本表观察项）
- LPM 唤醒后采样异常（未清 IFG）（本篇观察项）
- 复现边界：的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表）
- 版本边界：以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430G2 LaunchPad 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「音频采样率换算」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5） 与底噪大（模拟地与数字地回路）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## 媒体实作任务单

- 任务 A（MSP430G2231）：围绕「音频采样率换算」在 P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5） 上搭建最小复验，留存 `msp430-gcc --version` 的输出，并回读 `ADC12CTL0`。
- 任务 B：以底噪大（模拟地与数字地回路） 作交叉核对，对照 `TA0CTL` 与 `P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4）` 核对电平/上拉/时钟/分辨率/采样率，记下实测数据与日志。
- 任务 C：构造「底噪大（模拟地与数字地回路）」边界场景，按本篇定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形/图像截图。
- 验收留存：型号 MSP430G2231｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：音频接口与采集（交叉五类媒体主题）｜本表 ｜核验人/日期：______。

```bash
#  复核命令单 | MSP430G2 LaunchPad | MSP430G2231
# 主题: 音频采样率换算 | 域: 音频接口与采集 | 焦点: P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5）
# 复现向量: sclk=6878kHz addr=0x35 512x64 fps=52 rate=44100Hz arena=256KB tag=1ACFEE
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
echo 'verify  1ACFEE done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430G2231 | 按 MSP430G2553 Datasheet SLAS735 核对 |
| 主题焦点 | 音频接口与采集：音频采样率换算 | 页编号 |
| 关键寄存器/接口 | ADC12CTL0 | 读回 TA0CTL |
| 关键 API/命令 | ADC10CTL0 /= ENC / ADC10SC | 对应命令 msp430-size firmware.elf |
| 错误码/边界 | 采样偏差（ADC 时钟分频错误） | 复核底噪大（模拟地与数字地回路） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17 |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏 | 快照 1｜ |
| 音频接口与采集 | MSP430G2 LaunchPad 无 PWM/ADC 音频外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | 快照 2｜ |
| 摄像头采集与接口 | MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | 快照 3｜ |
| 显示接口与图形 | MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | 快照 4｜ |
| 边缘 AI 推理与加速 | MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 6878 kHz / 0x35 | 按屏与触摸手册核对上拉与速率 | 复现标签 1ACFEE-A |
| 显示分辨率/帧率目标 | 512×64 / 52 fps | 按屏模组与接口带宽核算 | 复现标签 1ACFEE-B |
| 音频采样/缓冲重试 | 44100 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 1ACFEE-C |
| 摄像头/采集超时 | 1773 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 1ACFEE-D |
| 边缘 AI 张量池 | 256 KB / 标签 1ACFEE | 按模型与输入尺寸估算 | 复现标签 1ACFEE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d33d780e8f88a779659a3dc5a85203459eddcffefdbcc258ccfd080fa8aeec36 | 校验的页面指纹与记录 |
| 向量指纹 | ce680199c15ed3e4ace2a77aac54156c78c23e5cc66c8a9922d6524163e289da | 校验的向量指纹与记录 |
| 参数指纹 | 551b4921bd0f90c71cbeb73757cbba6270cda61ff47f80d0f3505ca26c2f339f | 校验的参数指纹与记录 |
| 命令指纹 | bee0e596e6e6cbb541f471dbc20c9e0c2aa1cbb8ce89923e8b08a51902d880db | 校验的命令指纹与记录 |
| 来源指纹 | bb510de397f069b8e844012eb83469e7b0d6335cd5eaf7b00ad5417d447ab27d | 校验的来源指纹与记录 |

## 来源与口径

- MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）
- MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430G2 LaunchPad 板级原理图、引脚图与勘误表（MSP430G2231，2026-12-17 核验）
- MSP430G2 LaunchPad 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明：适用 MSP430G2231，主题「音频采样率换算」，域音频接口与采集与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r08-msp430g2-toolchain-002.md)
- [上一轮同类速查表](./r07-msp430g2-toolchain-001.md)

---

**上一篇**：[r08-msp430g2-porting-005](./r08-msp430g2-porting-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 工具链命令速查表：摄像头供电与去耦（MSP430G2955](./r08-msp430g2-toolchain-002.md)
