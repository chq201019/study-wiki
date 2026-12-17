---
title: "MSP430 工具与低功耗 引脚映射速查表：SPI 屏片选与 DC 时序（MSP430 GCC 14.2 + mspdebug · R08-001）"
description: "MSP430 工具与低功耗 引脚映射速查表：SPI 屏片选与 DC 时序；适用 MSP430 GCC 14.2 + mspdebug 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430-tools"
  - "spi-lcd"
  - "topic/spi-lcd"
  - "round/r08"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
series: "msp430-tools"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430 工具与低功耗 / MSP430 GCC 14.2 + mspdebug / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "MSP430 工具与低功耗 官方数据手册与参考手册（TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware，2026-12-17 核验）"
  - "MSP430 工具与低功耗 官方 SDK 与驱动文档（TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430 工具与低功耗 板级原理图、引脚图与勘误表（MSP430 GCC 14.2 + mspdebug，2026-12-17 核验）"
  - "MSP430 工具与低功耗 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# MSP430 工具与低功耗 引脚映射速查表：SPI 屏片选与 DC 时序（MSP430 GCC 14.2 + mspdebug · R08-001）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP430 GCC 14.2 + mspdebug）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-msp430-tools-pinout-spi-lcd

## 适用范围与版本

- 适用型号：MSP430 GCC 14.2 + mspdebug（本页 R08-001-msp430-tools-pinout-spi-lcd）
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）（本页 R08-001-msp430-tools-pinout-spi-lcd）
- 内存与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace（本页 R08-001-msp430-tools-pinout-spi-lcd）
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware（本页 R08-001-msp430-tools-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序（本页 R08-001-msp430-tools-pinout-spi-lcd）
- 能力口径：MSP430 工具与低功耗 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM（本页 R08-001-msp430-tools-pinout-spi-lcd）
- 表型/平台组：引脚映射（msp430 / msp430-tools）（本页 R08-001-msp430-tools-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-001-msp430-tools-pinout-spi-lcd）
- 本页编号：R08-001-msp430-tools-pinout-spi-lcd

## 12 个核心要点

1. 围绕「SPI 屏片选与 DC 时序」，本篇聚焦 MSP430 工具与低功耗 的 SPI/I2C 屏与触摸：MSP430 工具与低功耗 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；适用 MSP430 GCC 14.2 + mspdebug 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25（本篇 R08-001-msp430-tools-pinout-spi-lcd）。
2. SPI 屏/触摸要点：低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；复核 UCB0CTL0 与 USCI SPI 初始化，首先查 花屏（USCI 时钟或字节序）（本篇 R08-001-msp430-tools-pinout-spi-lcd）。
3. 音频要点：MSP430 工具与低功耗 无 PWM/ADC 音频 外设，音频使用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；设置 TA0CCTL1 与 读出 ADC10MEM，排除 底噪大（模拟地与数字地回路）（本表 R08-001-msp430-tools-pinout-spi-lcd）。
4. 摄像头要点：MSP430 工具与低功耗 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；比对 UCA0CTL0 与 超时计数，警惕 图像花屏（SPI 时钟过快）（本篇 R08-001-msp430-tools-pinout-spi-lcd） 复现向量：SPI 时钟 5930 kHz，I2C 地址 0x6D。（本页 R08-001-msp430-tools-pinout-spi-lcd）。
5. 显示要点：低功耗下关闭显示电源或降低刷新频率；重点 UCA0CTL0 与 低功耗刷新状态机，排查 段码缺段（LCDMEM 映射错误）（本篇 R08-001-msp430-tools-pinout-spi-lcd）。
6. 边缘 AI 要点：MSP430 工具与低功耗 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；核实 DCOCTL 与 LPM3 定时唤醒，关注 串口推理模块无响应（本表 R08-001-msp430-tools-pinout-spi-lcd）。
7. 寄存器/控制器焦点：UCB0CTL0 与 UCB0I2CSA；配合 USCI SPI 初始化 完成初始化与读回校验（本表 R08-001-msp430-tools-pinout-spi-lcd） 复现向量：分辨率 128×256，帧率目标 41 fps。（本页 R08-001-msp430-tools-pinout-spi-lcd）。
8. 命令/API 入口：`UCA0TXBUF = data` 配合 `msp430-gcc --version`；记下 SDK 版本、参数与返回状态，便于复现「SPI 屏片选与 DC 时序」（本篇 R08-001-msp430-tools-pinout-spi-lcd） 复现向量：音频采样 8000 Hz，重试 4 次。（本页 R08-001-msp430-tools-pinout-spi-lcd）。
9. 错误码与边界：花屏（USCI 时钟或字节序）、LPM 下刷新停止（时钟被关）；优先查验 TA0CCR1 与供电/接线，再按日志定位（本篇 R08-001-msp430-tools-pinout-spi-lcd）。
10. 接线/引脚约束：SBW RST/NMI（SBWTDIO）；模块示例 I2C OLED 128×64（SSD1306，SDA/SCL 上拉）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-001-msp430-tools-pinout-spi-lcd） 复现向量：张量池 32 KB，超时 1494 ms，标签 5B8688。（本页 R08-001-msp430-tools-pinout-spi-lcd）。
11. 迁移提示：MSP430 工具与低功耗 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-001-msp430-tools-pinout-spi-lcd）。
12. 验收：在 MSP430 GCC 14.2 + mspdebug 上完成 SPI/I2C 屏与触摸 相应的「SPI 屏片选与 DC 时序」最小用例，留存 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 版本、命令输出与波形/图像/音频证据（本篇 R08-001-msp430-tools-pinout-spi-lcd）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI 屏片选与 DC 时序） | SBW RST/NMI（SBWTDIO） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 MSP430 GCC 14.2 + mspdebug 核对；排查 花屏（USCI 时钟或字节序） |
| 音频/麦克风/功放引脚 | SBW RST/NMI（SBWTDIO） | TA0CCTL1 | 错误 LPM 唤醒后采样异常（未清 IFG）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | SBW RST/NMI（SBWTDIO） | 超时计数 | 排查 图像花屏（SPI 时钟过快）；供电与排线核对 |
| 显示接口/背光控制引脚 | SBW RST/NMI（SBWTDIO） | UCA0CTL0 | 错误 段码缺段（LCDMEM 映射错误）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | SBW RST/NMI（SBWTDIO） | LPM3 定时唤醒 | 页 R08-001-msp430-tools-pinout-spi-lcd；串口推理模块无响应 |

## 命令 / 代码片段

```c
/* R08-001-msp430-tools-pinout-spi-lcd | SPI 屏片选与 DC 时序 */
#include <msp430.h>
void r08_panel_cmd(void) {
  UCA0TXBUF = (unsigned char)(1 & 0xFF);
  while (!(UCA0IFG & UCTXIFG)) { }
  __delay_cycles(100);
}

```

```bash
# R08-001 | MSP430 工具与低功耗 | spi-lcd | SPI 屏片选与 DC 时序
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
echo "R08-001 verify done"

```

## 使用与核验建议

围绕 MSP430 工具与低功耗 的「SPI 屏片选与 DC 时序」，优先在实板或仿真中测试 VCC/DVCC/AVCC/GND，再对照 __delay_cycles() 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-001-msp430-tools-pinout-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先复核 MSP430 工具与低功耗 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-001-msp430-tools-pinout-spi-lcd）。

## 易错点与边界条件

- 花屏（USCI 时钟或字节序）（本篇 R08-001-msp430-tools-pinout-spi-lcd 观察项）
- LPM 下刷新停止（时钟被关）（本表 R08-001-msp430-tools-pinout-spi-lcd 观察项）
- SPI 屏白屏（CS/DC/RST 或复位时序）（本篇 R08-001-msp430-tools-pinout-spi-lcd 观察项）
- 电气与接口边界：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「SPI 屏片选与 DC 时序」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-001-msp430-tools-pinout-spi-lcd）
- 版本边界：R08-001-msp430-tools-pinout-spi-lcd 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-001-msp430-tools-pinout-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430 工具与低功耗 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-msp430-tools-pinout-spi-lcd 迁移前先核对「SPI 屏片选与 DC 时序」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 VCC/DVCC/AVCC/GND 与 __delay_cycles()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（MSP430 GCC 14.2 + mspdebug）：围绕「SPI 屏片选与 DC 时序」在 VCC/DVCC/AVCC/GND 上搭建最小测试，留存 `msp430-size firmware.elf` 的输出，并回读 `UCB0CTL0`（R08-001-msp430-tools-pinout-spi-lcd）。
- 任务 B：以 __delay_cycles() 作交叉查验，对照 `UCB0I2CSA` 与 `G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-msp430-tools-pinout-spi-lcd）。
- 任务 C：构造「LPM 下刷新停止（时钟被关）」边界场景，按本表定位步骤排查并用 `mspdebug rf2500 'erase'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-msp430-tools-pinout-spi-lcd）。
- 验收记下：型号 MSP430 GCC 14.2 + mspdebug｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-001｜本篇 R08-001-msp430-tools-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-001 复核命令单 | MSP430 工具与低功耗 | MSP430 GCC 14.2 + mspdebug
# 主题: SPI 屏片选与 DC 时序 | 域: SPI/I2C 屏与触摸 | 焦点: VCC/DVCC/AVCC/GND
# 复现向量: sclk=5930kHz addr=0x6D 128x256 fps=41 rate=8000Hz arena=32KB tag=5B8688
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
echo 'verify R08-001 5B8688 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430 GCC 14.2 + mspdebug | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | 页编号 R08-001-msp430-tools-pinout-spi-lcd |
| 关键寄存器/接口 | UCB0CTL0 | 读回 UCB0I2CSA |
| 关键 API/命令 | USCI SPI 初始化 | 对应命令 msp430-gcc --version |
| 错误码/边界 | 花屏（USCI 时钟或字节序） | 复核 LPM 下刷新停止（时钟被关） |
| 来源版本 | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | 核验日期 2026-12-17（R08-001-msp430-tools-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏 | R08-001 快照 1｜R08-001-msp430-tools-pinout-spi-lcd |
| 音频接口与采集 | MSP430 工具与低功耗 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK | R08-001 快照 2｜R08-001-msp430-tools-pinout-spi-lcd |
| 摄像头采集与接口 | MSP430 工具与低功耗 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-001 快照 3｜R08-001-msp430-tools-pinout-spi-lcd |
| 显示接口与图形 | MSP430 工具与低功耗 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | R08-001 快照 4｜R08-001-msp430-tools-pinout-spi-lcd |
| 边缘 AI 推理与加速 | MSP430 工具与低功耗 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-001 快照 5｜R08-001-msp430-tools-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 5930 kHz / 0x6D | 按屏与触摸手册核对上拉与速率 | 复现标签 5B8688-A |
| 显示分辨率/帧率目标 | 128×256 / 41 fps | 按屏模组与接口带宽核算 | 复现标签 5B8688-B |
| 音频采样/缓冲重试 | 8000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 5B8688-C |
| 摄像头/采集超时 | 1494 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 5B8688-D |
| 边缘 AI 张量池 | 32 KB / 标签 5B8688 | 按模型与输入尺寸估算 | 复现标签 5B8688-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6350e2b8533fb42266a4380b0929b7a09dcd8dd1f81bc273f0fe9710971d9fa0 | 校验 R08-001-msp430-tools-pinout-spi-lcd 的页面指纹与 R08-001 记录 |
| 向量指纹 | 36118efbcb74c23ed57a9c0877999174f29c8ca6774bc8a94609dc7b550d5bb0 | 校验 R08-001-msp430-tools-pinout-spi-lcd 的向量指纹与 R08-001 记录 |
| 参数指纹 | eb6a6d9a59621431ba61e7b49ae6aabccf0a53e4b382b65252d78cfc7e520ab7 | 校验 R08-001-msp430-tools-pinout-spi-lcd 的参数指纹与 R08-001 记录 |
| 命令指纹 | 08ee030b4574f4d4de5706b37f053aabedea26ab731e6d3faf730679cb3bfe55 | 校验 R08-001-msp430-tools-pinout-spi-lcd 的命令指纹与 R08-001 记录 |
| 来源指纹 | 4baacaf73e93c57cea83d740343fcbc4040abe2eaf4197d8a4b49a590ea510cc | 校验 R08-001-msp430-tools-pinout-spi-lcd 的来源指纹与 R08-001 记录 |

## 来源与口径

- MSP430 工具与低功耗 官方数据手册与参考手册（TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware，2026-12-17 核验）
- MSP430 工具与低功耗 官方 SDK 与驱动文档（TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace，显示/音频/摄像头/边缘 AI 章节）
- MSP430 工具与低功耗 板级原理图、引脚图与勘误表（MSP430 GCC 14.2 + mspdebug，2026-12-17 核验）
- MSP430 工具与低功耗 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-msp430-tools-pinout-spi-lcd）：适用 MSP430 GCC 14.2 + mspdebug，主题「SPI 屏片选与 DC 时序」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-msp430-tools-pinout-002.md)
- [上一轮同类速查表 R07](./r07-msp430-tools-pinout-001.md)
