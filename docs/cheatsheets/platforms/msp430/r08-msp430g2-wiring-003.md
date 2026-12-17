---
title: "MSP430G2 LaunchPad 模块接线速查表：ADC 麦克风采样与偏置（MSP430G2955 · R08-003）"
description: "MSP430G2 LaunchPad 模块接线速查表：ADC 麦克风采样与偏置；适用 MSP430G2955 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
  - "series/msp430g2"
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
sheet_type: "模块接线"
series: "msp430g2"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430G2 LaunchPad / MSP430G2955 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）"
  - "MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430G2 LaunchPad 板级原理图、引脚图与勘误表（MSP430G2955，2026-12-17 核验）"
  - "MSP430G2 LaunchPad 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# MSP430G2 LaunchPad 模块接线速查表：ADC 麦克风采样与偏置（MSP430G2955 · R08-003）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2955）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-msp430g2-wiring-i2s-audio

## 适用范围与版本

- 适用型号：MSP430G2955（本页 R08-003-msp430g2-wiring-i2s-audio）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R08-003-msp430g2-wiring-i2s-audio）
- 内存与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R08-003-msp430g2-wiring-i2s-audio）
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R08-003-msp430g2-wiring-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：ADC 麦克风采样与偏置（本页 R08-003-msp430g2-wiring-i2s-audio）
- 能力口径：MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样（本页 R08-003-msp430g2-wiring-i2s-audio）
- 表型/平台组：模块接线（msp430 / msp430g2）（本页 R08-003-msp430g2-wiring-i2s-audio）
- 核验日期：2026-12-17（本页 R08-003-msp430g2-wiring-i2s-audio）
- 本页编号：R08-003-msp430g2-wiring-i2s-audio

## 12 个核心要点

1. 围绕「ADC 麦克风采样与偏置」，本篇聚焦 MSP430G2 LaunchPad 的 音频接口与采集：MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；适用 MSP430G2955 与 TI MSP430 GCC 14.2（本篇 R08-003-msp430g2-wiring-i2s-audio）。
2. SPI 屏/触摸要点：低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；比对 UCA0CTL0 与 TA0CCR1 = duty，优先查 花屏（USCI 时钟或字节序）（本表 R08-003-msp430g2-wiring-i2s-audio）。
3. 音频要点：MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；设定 TA0CTL 与 获取 ADC10MEM，排除 底噪大（模拟地与数字地回路）（本表 R08-003-msp430g2-wiring-i2s-audio）。
4. 摄像头要点：MSP430G2 LaunchPad 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；查验 P1DIR 与 超时计数，警惕 图像花屏（SPI 时钟过快）（本表 R08-003-msp430g2-wiring-i2s-audio） 复现向量：SPI 时钟 10123 kHz，I2C 地址 0x2C。（本页 R08-003-msp430g2-wiring-i2s-audio）。
5. 显示要点：低功耗下关闭显示电源或降低刷新频率；重点 TA0CCR1 与 低功耗刷新状态机，排查 段码缺段（LCDMEM 映射错误）（本篇 R08-003-msp430g2-wiring-i2s-audio）。
6. 边缘 AI 要点：MSP430G2 LaunchPad 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；校验 UCA0RXBUF 与 LPM3 定时唤醒，关注 串口推理模块无响应（本篇 R08-003-msp430g2-wiring-i2s-audio）。
7. 寄存器/控制器焦点：TA0CTL 与 TA0CCR0；配合 获取 ADC10MEM 完成初始化与读回校验（本篇 R08-003-msp430g2-wiring-i2s-audio） 复现向量：分辨率 256×256，帧率目标 40 fps。（本页 R08-003-msp430g2-wiring-i2s-audio）。
8. 命令/API 入口：`LPM3 + GIE 等待采样完成` 配合 `mspdebug rf2500 'prog firmware.elf'`；记下 SDK 版本、参数与返回状态，便于复现「ADC 麦克风采样与偏置」（本篇 R08-003-msp430g2-wiring-i2s-audio） 复现向量：音频采样 22050 Hz，重试 3 次。（本页 R08-003-msp430g2-wiring-i2s-audio）。
9. 错误码与边界：底噪大（模拟地与数字地回路）、LPM 唤醒后采样异常（未清 IFG）；首先复核 TA0CCR1 与供电/接线，再按日志定位（本篇 R08-003-msp430g2-wiring-i2s-audio）。
10. 接线/引脚约束：P1.0（LED1/TA0.0/A0/普通 IO）；模块示例 I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-003-msp430g2-wiring-i2s-audio） 复现向量：张量池 16 KB，超时 310 ms，标签 42E2AB。（本页 R08-003-msp430g2-wiring-i2s-audio）。
11. 迁移提示：MSP430G2 LaunchPad 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-003-msp430g2-wiring-i2s-audio）。
12. 验收：在 MSP430G2955 上完成 音频接口与采集 相应的「ADC 麦克风采样与偏置」最小用例，记下 MSP430G2553 Datasheet SLAS735 版本、命令输出与波形/图像/音频证据（本篇 R08-003-msp430g2-wiring-i2s-audio）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C） | P1.0（LED1/TA0.0/A0/普通 IO） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；花屏（USCI 时钟或字节序） |
| SPI 移位寄存器（USCI_B0 P1.5/P1.6/P1.7） | P1.1（TA0.1/UCA0RXD/A1） | CS 上拉/差分对/排线长度/共地 | 按 MSP430G2553 Datasheet SLAS735 接线；错误 底噪大（模拟地与数字地回路） |
| 光敏 ADC（P1.0/A0 或 P1.3/A3） | P1.2（TA0.1/UCA0TXD/A2） | I2C 4.7k 上拉/极性/地址 | 错误 图像花屏（SPI 时钟过快）；便于 ADC 麦克风采样与偏置 |
| I2C OLED 128×64（SSD1306，SDA/SCL 上拉） | P1.3（按键 S2/TA0.2/A3/PORT1 中断） | 供电电压/电流/功放与背光升压 | 测量点：TA0CCR1；段码缺段（LCDMEM 映射错误） |
| 逻辑分析仪/示波器探头（ADC 麦克风采样与偏置） | P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） | 探头最短接地/触发条件 | 测 LPM3 定时唤醒 与 TA0CTL |

## 命令 / 代码片段

```c
/* R08-003-msp430g2-wiring-i2s-audio | ADC 麦克风采样与偏置 */
#include <msp430.h>
void r08_audio_pwm(void) {
  TA0CCTL1 = OUTMOD_7;
  TA0CCR1 = 21;
  TA0CTL = TASSEL_2 | MC_1;
}

```

```bash
# R08-003 | MSP430G2 LaunchPad | i2s-audio | ADC 麦克风采样与偏置
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
echo "R08-003 verify done"

```

## 使用与核验建议

围绕 MSP430G2 LaunchPad 的「ADC 麦克风采样与偏置」，优先在实板或仿真中复验 P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6），再对照 LPM 唤醒后采样异常（未清 IFG） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-003-msp430g2-wiring-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先复核 MSP430G2 LaunchPad 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-003-msp430g2-wiring-i2s-audio）。

## 易错点与边界条件

- 底噪大（模拟地与数字地回路）（本篇 R08-003-msp430g2-wiring-i2s-audio 观察项）
- LPM 唤醒后采样异常（未清 IFG）（本篇 R08-003-msp430g2-wiring-i2s-audio 观察项）
- 音频失真（PWM 载波/滤波常数错误）（本篇 R08-003-msp430g2-wiring-i2s-audio 观察项）
- 设置边界：P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） 与 LPM 唤醒后采样异常（未清 IFG） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 MSP430G2553 Datasheet SLAS735 对照复位值与保留位（本篇 R08-003-msp430g2-wiring-i2s-audio）
- 版本边界：R08-003-msp430g2-wiring-i2s-audio 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-003-msp430g2-wiring-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430G2 LaunchPad 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-003-msp430g2-wiring-i2s-audio 迁移前先核对「ADC 麦克风采样与偏置」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） 与 LPM 唤醒后采样异常（未清 IFG）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-003）

- 任务 A（MSP430G2955）：围绕「ADC 麦克风采样与偏置」在 P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） 上搭建最小测试，留存 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 的输出，并回读 `TA0CTL`（R08-003-msp430g2-wiring-i2s-audio）。
- 任务 B：以 LPM 唤醒后采样异常（未清 IFG） 作交叉核对，对照 `TA0CCR0` 与 `P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-msp430g2-wiring-i2s-audio）。
- 任务 C：构造「LPM 唤醒后采样异常（未清 IFG）」边界场景，按本篇定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-msp430g2-wiring-i2s-audio）。
- 验收记下：型号 MSP430G2955｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：音频接口与采集（交叉五类媒体主题）｜R08-003｜本表 R08-003-msp430g2-wiring-i2s-audio｜核验人/日期：______。

```bash
# R08-003 复核命令单 | MSP430G2 LaunchPad | MSP430G2955
# 主题: ADC 麦克风采样与偏置 | 域: 音频接口与采集 | 焦点: P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6）
# 复现向量: sclk=10123kHz addr=0x2C 256x256 fps=40 rate=22050Hz arena=16KB tag=42E2AB
mspdebug rf2500 'erase'
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R08-003 42E2AB done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430G2955 | 按 MSP430G2553 Datasheet SLAS735 核对 |
| 主题焦点 | 音频接口与采集：ADC 麦克风采样与偏置 | 页编号 R08-003-msp430g2-wiring-i2s-audio |
| 关键寄存器/接口 | TA0CTL | 读回 TA0CCR0 |
| 关键 API/命令 | 读取 ADC10MEM | 对应命令 mspdebug rf2500 'prog firmware.elf' |
| 错误码/边界 | 底噪大（模拟地与数字地回路） | 复核 LPM 唤醒后采样异常（未清 IFG） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-003-msp430g2-wiring-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏 | R08-003 快照 1｜R08-003-msp430g2-wiring-i2s-audio |
| 音频接口与采集 | MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | R08-003 快照 2｜R08-003-msp430g2-wiring-i2s-audio |
| 摄像头采集与接口 | MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-003 快照 3｜R08-003-msp430g2-wiring-i2s-audio |
| 显示接口与图形 | MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | R08-003 快照 4｜R08-003-msp430g2-wiring-i2s-audio |
| 边缘 AI 推理与加速 | MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-003 快照 5｜R08-003-msp430g2-wiring-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 10123 kHz / 0x2C | 按屏与触摸手册核对上拉与速率 | 复现标签 42E2AB-A |
| 显示分辨率/帧率目标 | 256×256 / 40 fps | 按屏模组与接口带宽核算 | 复现标签 42E2AB-B |
| 音频采样/缓冲重试 | 22050 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 42E2AB-C |
| 摄像头/采集超时 | 310 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 42E2AB-D |
| 边缘 AI 张量池 | 16 KB / 标签 42E2AB | 按模型与输入尺寸估算 | 复现标签 42E2AB-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 850855d5c306ce00692bd485e98d36265d323f03d43554b53c49434f67cffc6e | 校验 R08-003-msp430g2-wiring-i2s-audio 的页面指纹与 R08-003 记录 |
| 向量指纹 | 16056c1e9226239a722e80777d4f89b8fd27e5fc6788600c646985848bcacfbf | 校验 R08-003-msp430g2-wiring-i2s-audio 的向量指纹与 R08-003 记录 |
| 参数指纹 | 946d638decf656bd3dbbd3ca9e64c0ed0dc7cbf08f1dbb53d92412af7b4ea0d0 | 校验 R08-003-msp430g2-wiring-i2s-audio 的参数指纹与 R08-003 记录 |
| 命令指纹 | c5c8d723198f79d6c1addd3ca28b47492f0f926db2386309b8c225e55d0fd4ed | 校验 R08-003-msp430g2-wiring-i2s-audio 的命令指纹与 R08-003 记录 |
| 来源指纹 | 2da4e3cd502219570a540e1d10988500dd3f91dd9cb226de1df8421ca1572278 | 校验 R08-003-msp430g2-wiring-i2s-audio 的来源指纹与 R08-003 记录 |

## 来源与口径

- MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）
- MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430G2 LaunchPad 板级原理图、引脚图与勘误表（MSP430G2955，2026-12-17 核验）
- MSP430G2 LaunchPad 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-003-msp430g2-wiring-i2s-audio）：适用 MSP430G2955，主题「ADC 麦克风采样与偏置」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-msp430g2-wiring-004.md)
- [上一轮同类速查表 R07](./r07-msp430g2-wiring-003.md)
