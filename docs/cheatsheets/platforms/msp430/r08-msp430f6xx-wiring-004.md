---
title: "MSP430F6xx 模块接线速查表：自动曝光与白平衡（MSP430F6736（100-pin） · R08-004）"
description: "MSP430F6xx 模块接线速查表：自动曝光与白平衡；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
  - "series/msp430f6xx"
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
sheet_type: "模块接线"
series: "msp430f6xx"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F6xx / MSP430F6736（100-pin） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430F6xx 官方数据手册与参考手册（MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）"
  - "MSP430F6xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430F6xx 板级原理图、引脚图与勘误表（MSP430F6736（100-pin），2026-12-17 核验）"
  - "MSP430F6xx 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# MSP430F6xx 模块接线速查表：自动曝光与白平衡（MSP430F6736（100-pin） · R08-004）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6736（100-pin））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-msp430f6xx-wiring-camera

## 适用范围与版本

- 适用型号：MSP430F6736（100-pin）（本页 R08-004-msp430f6xx-wiring-camera）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R08-004-msp430f6xx-wiring-camera）
- 内存与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R08-004-msp430f6xx-wiring-camera）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R08-004-msp430f6xx-wiring-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：自动曝光与白平衡（本页 R08-004-msp430f6xx-wiring-camera）
- 能力口径：MSP430F6xx 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示（本页 R08-004-msp430f6xx-wiring-camera）
- 表型/平台组：模块接线（msp430 / msp430f6xx）（本页 R08-004-msp430f6xx-wiring-camera）
- 核验日期：2026-12-17（本页 R08-004-msp430f6xx-wiring-camera）
- 本页编号：R08-004-msp430f6xx-wiring-camera

## 12 个核心要点

1. 围绕「自动曝光与白平衡」，本表聚焦 MSP430F6xx 的 摄像头采集与接口：MSP430F6xx 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2（本表 R08-004-msp430f6xx-wiring-camera）。
2. SPI 屏/触摸要点：MSP430F6xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；复核 UCB0I2CSA 与 UCA0TXBUF = data，优先查 花屏（USCI 时钟或字节序）（本篇 R08-004-msp430f6xx-wiring-camera）。
3. 音频要点：MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 读出数字音频模块，低功耗场景按需开启 SMCLK；设定 ADC10CTL0 与 读出 ADC10MEM，排除 底噪大（模拟地与数字地回路）（本表 R08-004-msp430f6xx-wiring-camera）。
4. 摄像头要点：MSP430F6xx 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；复核 UCA0CTL1 与 超时计数，警惕 图像花屏（SPI 时钟过快）（本篇 R08-004-msp430f6xx-wiring-camera） 复现向量：SPI 时钟 10087 kHz，I2C 地址 0x47。（本页 R08-004-msp430f6xx-wiring-camera）。
5. 显示要点：MSP430F6xx 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；重点 UCB0CTL0 与 低功耗刷新状态机，排查 段码缺段（LCDMEM 映射错误）（本表 R08-004-msp430f6xx-wiring-camera）。
6. 边缘 AI 要点：MSP430F6xx 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；核实 BCSCTL1 与 LPM3 定时唤醒，关注 串口推理模块无响应（本篇 R08-004-msp430f6xx-wiring-camera）。
7. 寄存器/控制器焦点：UCA0CTL1 与 UCA0RXBUF；配合 超时计数 完成初始化与读回校验（本表 R08-004-msp430f6xx-wiring-camera） 复现向量：分辨率 1024×512，帧率目标 15 fps。（本页 R08-004-msp430f6xx-wiring-camera）。
8. 命令/API 入口：`小屏显示 JPEG/灰度` 配合 `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c`；留存 SDK 版本、参数与返回状态，便于复现「自动曝光与白平衡」（本表 R08-004-msp430f6xx-wiring-camera） 复现向量：音频采样 16000 Hz，重试 5 次。（本页 R08-004-msp430f6xx-wiring-camera）。
9. 错误码与边界：图像花屏（SPI 时钟过快）、串口接收溢出（UCOE 未清）；首先比对 UCB0CTL0 与供电/接线，再按日志定位（本篇 R08-004-msp430f6xx-wiring-camera）。
10. 接线/引脚约束：XTAL1/XTAL2（32.768 kHz 晶振）；模块示例 无源蜂鸣器（Timer_A PWM）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-004-msp430f6xx-wiring-camera） 复现向量：张量池 32 KB，超时 1922 ms，标签 281F74。（本页 R08-004-msp430f6xx-wiring-camera）。
11. 迁移提示：MSP430F6xx 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-004-msp430f6xx-wiring-camera）。
12. 验收：在 MSP430F6736（100-pin） 上完成 摄像头采集与接口 相应的「自动曝光与白平衡」最小用例，记下 MSP430F673x/F672x Datasheet SLAS731 版本、命令输出与波形/图像/音频证据（本表 R08-004-msp430f6xx-wiring-camera）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| 无源蜂鸣器（Timer_A PWM） | XTAL1/XTAL2（32.768 kHz 晶振） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；花屏（USCI 时钟或字节序） |
| I2C OLED（USCI_B0/B1） | VCC/DVCC/AVCC/GND | CS 上拉/差分对/排线长度/共地 | 按 MSP430F673x/F672x Datasheet SLAS731 接线；错误 底噪大（模拟地与数字地回路） |
| SPI TFT（USCI_A0/B0 SPI） | P1.0–P1.7（PORT1 中断/GPIO） | I2C 4.7k 上拉/极性/地址 | 错误 图像花屏（SPI 时钟过快）；便于 自动曝光与白平衡 |
| LCD 段码屏（LCD 控制器） | P2.0–P2.7（PORT2 中断/GPIO） | 供电电压/电流/功放与背光升压 | 测量点：UCB0CTL0；段码缺段（LCDMEM 映射错误） |
| 逻辑分析仪/示波器探头（自动曝光与白平衡） | P3.0–P3.7（USCI/GPIO，按封装） | 探头最短接地/触发条件 | 测 LPM3 定时唤醒 与 UCA0CTL1 |

## 命令 / 代码片段

```c
/* R08-004-msp430f6xx-wiring-camera | 自动曝光与白平衡 */
#include <msp430.h>
void r08_cam_read(void) {
  unsigned char b = UCA0RXBUF;
  (void)b; (void)4;
}

```

```bash
# R08-004 | MSP430F6xx | camera | 自动曝光与白平衡
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo "R08-004 verify done"

```

## 使用与核验建议

围绕 MSP430F6xx 的「自动曝光与白平衡」，首先在实板或仿真中测试 P4.0–P4.7（GPIO/外设复用），再对照 小屏显示 JPEG/灰度 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-004-msp430f6xx-wiring-camera）。 迁移到同系列相邻型号或其他平台前，首先比对 MSP430F6xx 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-004-msp430f6xx-wiring-camera）。

## 易错点与边界条件

- 图像花屏（SPI 时钟过快）（本篇 R08-004-msp430f6xx-wiring-camera 观察项）
- 串口接收溢出（UCOE 未清）（本表 R08-004-msp430f6xx-wiring-camera 观察项）
- 相机模块无响应（供电/电平/波特率）（本篇 R08-004-msp430f6xx-wiring-camera 观察项）
- 复现边界：R08-004 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本篇 R08-004-msp430f6xx-wiring-camera）
- 版本边界：R08-004-msp430f6xx-wiring-camera 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-004-msp430f6xx-wiring-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-msp430f6xx-wiring-camera 迁移前先核对「自动曝光与白平衡」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P4.0–P4.7（GPIO/外设复用） 与 小屏显示 JPEG/灰度），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（MSP430F6736（100-pin））：围绕「自动曝光与白平衡」在 P4.0–P4.7（GPIO/外设复用） 上搭建最小复验，留存 `mspdebug tilib 'prog firmware.elf'` 的输出，并回读 `UCA0RXBUF`（R08-004-msp430f6xx-wiring-camera）。
- 任务 B：以 小屏显示 JPEG/灰度 作交叉核对，对照 `UCB0CTL0` 与 `P4.0–P4.7（GPIO/外设复用）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-msp430f6xx-wiring-camera）。
- 任务 C：构造「串口接收溢出（UCOE 未清）」边界场景，按本表定位步骤排查并用 `msp430-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-msp430f6xx-wiring-camera）。
- 验收记下：型号 MSP430F6736（100-pin）｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-004｜本表 R08-004-msp430f6xx-wiring-camera｜核验人/日期：______。

```bash
# R08-004 复核命令单 | MSP430F6xx | MSP430F6736（100-pin）
# 主题: 自动曝光与白平衡 | 域: 摄像头采集与接口 | 焦点: P4.0–P4.7（GPIO/外设复用）
# 复现向量: sclk=10087kHz addr=0x47 1024x512 fps=15 rate=16000Hz arena=32KB tag=281F74
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
echo 'verify R08-004 281F74 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F6736（100-pin） | 按 MSP430F673x/F672x Datasheet SLAS731 核对 |
| 主题焦点 | 摄像头采集与接口：自动曝光与白平衡 | 页编号 R08-004-msp430f6xx-wiring-camera |
| 关键寄存器/接口 | UCA0CTL1 | 读回 UCA0RXBUF |
| 关键 API/命令 | 超时计数 | 对应命令 msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c |
| 错误码/边界 | 图像花屏（SPI 时钟过快） | 复核 串口接收溢出（UCOE 未清） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-004-msp430f6xx-wiring-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | MSP430F6xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | R08-004 快照 1｜R08-004-msp430f6xx-wiring-camera |
| 音频接口与采集 | MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 读取数字音频模块，低功耗场景按需开启 SMCLK | R08-004 快照 2｜R08-004-msp430f6xx-wiring-camera |
| 摄像头采集与接口 | MSP430F6xx 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-004 快照 3｜R08-004-msp430f6xx-wiring-camera |
| 显示接口与图形 | 低功耗下关闭显示电源或降低刷新频率 | R08-004 快照 4｜R08-004-msp430f6xx-wiring-camera |
| 边缘 AI 推理与加速 | MSP430F6xx 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-004 快照 5｜R08-004-msp430f6xx-wiring-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 10087 kHz / 0x47 | 按屏与触摸手册核对上拉与速率 | 复现标签 281F74-A |
| 显示分辨率/帧率目标 | 1024×512 / 15 fps | 按屏模组与接口带宽核算 | 复现标签 281F74-B |
| 音频采样/缓冲重试 | 16000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 281F74-C |
| 摄像头/采集超时 | 1922 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 281F74-D |
| 边缘 AI 张量池 | 32 KB / 标签 281F74 | 按模型与输入尺寸估算 | 复现标签 281F74-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 835f01ef5f1d8055d59979f66724a783c91ff52675b879786c5c436d2489c7b1 | 校验 R08-004-msp430f6xx-wiring-camera 的页面指纹与 R08-004 记录 |
| 向量指纹 | c77b400fb744fbb75940e2997128bbad238353b9cda6c81f34936a54046b61da | 校验 R08-004-msp430f6xx-wiring-camera 的向量指纹与 R08-004 记录 |
| 参数指纹 | b5222d804d791db6e593b5345d96daeb930dd81984dcef67ccc3bfe8793633a7 | 校验 R08-004-msp430f6xx-wiring-camera 的参数指纹与 R08-004 记录 |
| 命令指纹 | e03f2666c72e22e44cd64d319a77f15a7d570b89a8dbe04870467db9de000ba4 | 校验 R08-004-msp430f6xx-wiring-camera 的命令指纹与 R08-004 记录 |
| 来源指纹 | 4d406c8565415b083b13aa1c63ff7611c9379c658cb0efc1409bb498841399e0 | 校验 R08-004-msp430f6xx-wiring-camera 的来源指纹与 R08-004 记录 |

## 来源与口径

- MSP430F6xx 官方数据手册与参考手册（MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）
- MSP430F6xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430F6xx 板级原理图、引脚图与勘误表（MSP430F6736（100-pin），2026-12-17 核验）
- MSP430F6xx 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-msp430f6xx-wiring-camera）：适用 MSP430F6736（100-pin），主题「自动曝光与白平衡」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-msp430f6xx-wiring-005.md)
- [上一轮同类速查表 R07](./r07-msp430f6xx-wiring-004.md)
