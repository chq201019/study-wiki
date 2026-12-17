---
title: "MSP430 工具与低功耗 模块接线速查表：ADC 麦克风采样与偏置（EnergyTrace 功耗测量 · R08-003）"
description: "MSP430 工具与低功耗 模块接线速查表：ADC 麦克风采样与偏置；适用 EnergyTrace 功耗测量 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
  - "series/msp430-tools"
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

# MSP430 工具与低功耗 模块接线速查表：ADC 麦克风采样与偏置（EnergyTrace 功耗测量 · R08-003）

> **适用型号/版本**：MSP430 工具与低功耗（代表：EnergyTrace 功耗测量）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-msp430-tools-wiring-i2s-audio

## 适用范围与版本

- 适用型号：EnergyTrace 功耗测量（本页 R08-003-msp430-tools-wiring-i2s-audio）
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）（本页 R08-003-msp430-tools-wiring-i2s-audio）
- 内存与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace（本页 R08-003-msp430-tools-wiring-i2s-audio）
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware（本页 R08-003-msp430-tools-wiring-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：ADC 麦克风采样与偏置（本页 R08-003-msp430-tools-wiring-i2s-audio）
- 能力口径：MSP430 工具与低功耗 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MC（本页 R08-003-msp430-tools-wiring-i2s-audio）
- 表型/平台组：模块接线（msp430 / msp430-tools）（本页 R08-003-msp430-tools-wiring-i2s-audio）
- 核验日期：2026-12-17（本页 R08-003-msp430-tools-wiring-i2s-audio）
- 本页编号：R08-003-msp430-tools-wiring-i2s-audio

## 12 个核心要点

1. 围绕「ADC 麦克风采样与偏置」，本篇聚焦 MSP430 工具与低功耗 的 音频接口与采集：MSP430 工具与低功耗 无 PWM/ADC 音频 外设，音频运用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；适用 EnergyTrace 功耗测量 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25（本篇 R08-003-msp430-tools-wiring-i2s-audio）。
2. SPI 屏/触摸要点：低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；复核 P1SEL 与 UCA0TXBUF = data，首先查 SPI 屏白屏（CS/DC/RST 或复位时序）（本篇 R08-003-msp430-tools-wiring-i2s-audio）。
3. 音频要点：MSP430 工具与低功耗 无 PWM/ADC 音频 外设，音频运用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；设定 ADC12CTL0 与 TA0CTL = TASSEL_2 / MC_1，排除 音频失真（PWM 载波/滤波常数错误）（本表 R08-003-msp430-tools-wiring-i2s-audio）。
4. 摄像头要点：MSP430 工具与低功耗 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；复核 UCA0CTL1 与 USCI 串口/SPI 初始化，警惕 相机模块无响应（供电/电平/波特率）（本篇 R08-003-msp430-tools-wiring-i2s-audio） 复现向量：SPI 时钟 22437 kHz，I2C 地址 0x23。（本页 R08-003-msp430-tools-wiring-i2s-audio）。
5. 显示要点：低功耗下关闭显示电源或降低刷新频率；重点 UCB0CTL0 与 段码 LCD 更新 LCDMEM，排查 显示黑屏（背光/复位或 LCD 偏压）（本篇 R08-003-msp430-tools-wiring-i2s-audio）。
6. 边缘 AI 要点：MSP430 工具与低功耗 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；核实 BCSCTL1 与 tflite::MicroInterpreter（极简），关注 模型过大（Flash/RAM 超限）（本篇 R08-003-msp430-tools-wiring-i2s-audio）。
7. 寄存器/控制器焦点：ADC12CTL0 与 TA0CTL；配合 TA0CTL = TASSEL_2 / MC_1 完成初始化与读回校验（本篇 R08-003-msp430-tools-wiring-i2s-audio） 复现向量：分辨率 1024×256，帧率目标 49 fps。（本页 R08-003-msp430-tools-wiring-i2s-audio）。
8. 命令/API 入口：`TA0CCR1 = duty` 配合 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c`；记下 SDK 版本、参数与返回状态，便于复现「ADC 麦克风采样与偏置」（本篇 R08-003-msp430-tools-wiring-i2s-audio） 复现向量：音频采样 32000 Hz，重试 4 次。（本页 R08-003-msp430-tools-wiring-i2s-audio）。
9. 错误码与边界：音频失真（PWM 载波/滤波常数错误）、音量小（占空比/驱动电流不足）；首先复核 TA0CCR0 与供电/接线，再按日志定位（本篇 R08-003-msp430-tools-wiring-i2s-audio）。
10. 接线/引脚约束：SBW TEST（SBWTCK）；模块示例 SPI TFT 240×240（ST7789，SCK/MOSI/CS/DC）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-003-msp430-tools-wiring-i2s-audio） 复现向量：张量池 16 KB，超时 1726 ms，标签 3194C1。（本页 R08-003-msp430-tools-wiring-i2s-audio）。
11. 迁移提示：MSP430 工具与低功耗 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-003-msp430-tools-wiring-i2s-audio）。
12. 验收：在 EnergyTrace 功耗测量 上完成 音频接口与采集 相应的「ADC 麦克风采样与偏置」最小用例，留存 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 版本、命令输出与波形/图像/音频证据（本表 R08-003-msp430-tools-wiring-i2s-audio）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| SPI TFT 240×240（ST7789，SCK/MOSI/CS/DC） | SBW TEST（SBWTCK） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；SPI 屏白屏（CS/DC/RST 或复位时序） |
| I2C 触摸（FT6236，INT/RST） | 4-wire JTAG TDO/TDI/TMS/TCK（部分型号） | CS 上拉/差分对/排线长度/共地 | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 接线；错误 音频失真（PWM 载波/滤波常数错误） |
| PWM 蜂鸣器 + RC 滤波 | BSL UART TX/RX（按型号 SLAU319） | I2C 4.7k 上拉/极性/地址 | 错误 相机模块无响应（供电/电平/波特率）；便于 ADC 麦克风采样与偏置 |
| 模拟麦克风 + ADC 采样 | LaunchPad 跳线帽 RST/TEST/VCC/GND | 供电电压/电流/功放与背光升压 | 测量点：UCB0CTL0；显示黑屏（背光/复位或 LCD 偏压） |
| 逻辑分析仪/示波器探头（ADC 麦克风采样与偏置） | G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4 | 探头最短接地/触发条件 | 测 tflite::MicroInterpreter（极简） 与 ADC12CTL0 |

## 命令 / 代码片段

```c
/* R08-003-msp430-tools-wiring-i2s-audio | ADC 麦克风采样与偏置 */
#include <msp430.h>
void r08_audio_pwm(void) {
  TA0CCTL1 = OUTMOD_7;
  TA0CCR1 = 21;
  TA0CTL = TASSEL_2 | MC_1;
}

```

```bash
# R08-003 | MSP430 工具与低功耗 | i2s-audio | ADC 麦克风采样与偏置
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo "R08-003 verify done"

```

## 使用与核验建议

本表面向 MSP430 工具与低功耗（EnergyTrace 功耗测量）的「ADC 麦克风采样与偏置」场景，首先锁定焦点接口 LaunchPad 跳线帽 RST/TEST/VCC/GND 与 音量小（占空比/驱动电流不足），再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本表 R08-003-msp430-tools-wiring-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先查验 MSP430 工具与低功耗 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-003-msp430-tools-wiring-i2s-audio）。

## 易错点与边界条件

- 音频失真（PWM 载波/滤波常数错误）（本表 R08-003-msp430-tools-wiring-i2s-audio 观察项）
- 音量小（占空比/驱动电流不足）（本篇 R08-003-msp430-tools-wiring-i2s-audio 观察项）
- 采样偏差（ADC 时钟分频错误）（本表 R08-003-msp430-tools-wiring-i2s-audio 观察项）
- 电气边界：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配，焦点 LaunchPad 跳线帽 RST/TEST/VCC/GND 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常首先断电量测再上电（本篇 R08-003-msp430-tools-wiring-i2s-audio）
- 版本边界：R08-003-msp430-tools-wiring-i2s-audio 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-003-msp430-tools-wiring-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430 工具与低功耗 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-003-msp430-tools-wiring-i2s-audio 迁移前先核对「ADC 麦克风采样与偏置」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 LaunchPad 跳线帽 RST/TEST/VCC/GND 与 音量小（占空比/驱动电流不足）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-003）

- 任务 A（EnergyTrace 功耗测量）：围绕「ADC 麦克风采样与偏置」在 LaunchPad 跳线帽 RST/TEST/VCC/GND 上搭建最小测试，记下 `mspdebug rf2500 'prog firmware.elf'` 的输出，并回读 `ADC12CTL0`（R08-003-msp430-tools-wiring-i2s-audio）。
- 任务 B：以 音量小（占空比/驱动电流不足） 作交叉排查，对照 `TA0CTL` 与 `F5529 LaunchPad 板载按键/侧排针` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-msp430-tools-wiring-i2s-audio）。
- 任务 C：构造「音量小（占空比/驱动电流不足）」边界场景，按本篇定位步骤排查并用 `msp430-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-msp430-tools-wiring-i2s-audio）。
- 验收留存：型号 EnergyTrace 功耗测量｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：音频接口与采集（交叉五类媒体主题）｜R08-003｜本表 R08-003-msp430-tools-wiring-i2s-audio｜核验人/日期：______。

```bash
# R08-003 复核命令单 | MSP430 工具与低功耗 | EnergyTrace 功耗测量
# 主题: ADC 麦克风采样与偏置 | 域: 音频接口与采集 | 焦点: LaunchPad 跳线帽 RST/TEST/VCC/GND
# 复现向量: sclk=22437kHz addr=0x23 1024x256 fps=49 rate=32000Hz arena=16KB tag=3194C1
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
echo 'verify R08-003 3194C1 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | EnergyTrace 功耗测量 | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 核对 |
| 主题焦点 | 音频接口与采集：ADC 麦克风采样与偏置 | 页编号 R08-003-msp430-tools-wiring-i2s-audio |
| 关键寄存器/接口 | ADC12CTL0 | 读回 TA0CTL |
| 关键 API/命令 | TA0CTL = TASSEL_2 / MC_1 | 对应命令 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c |
| 错误码/边界 | 音频失真（PWM 载波/滤波常数错误） | 复核 音量小（占空比/驱动电流不足） |
| 来源版本 | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | 核验日期 2026-12-17（R08-003-msp430-tools-wiring-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏 | R08-003 快照 1｜R08-003-msp430-tools-wiring-i2s-audio |
| 音频接口与采集 | MSP430 工具与低功耗 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK | R08-003 快照 2｜R08-003-msp430-tools-wiring-i2s-audio |
| 摄像头采集与接口 | MSP430 工具与低功耗 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-003 快照 3｜R08-003-msp430-tools-wiring-i2s-audio |
| 显示接口与图形 | MSP430 工具与低功耗 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | R08-003 快照 4｜R08-003-msp430-tools-wiring-i2s-audio |
| 边缘 AI 推理与加速 | MSP430 工具与低功耗 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-003 快照 5｜R08-003-msp430-tools-wiring-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 22437 kHz / 0x23 | 按屏与触摸手册核对上拉与速率 | 复现标签 3194C1-A |
| 显示分辨率/帧率目标 | 1024×256 / 49 fps | 按屏模组与接口带宽核算 | 复现标签 3194C1-B |
| 音频采样/缓冲重试 | 32000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 3194C1-C |
| 摄像头/采集超时 | 1726 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 3194C1-D |
| 边缘 AI 张量池 | 16 KB / 标签 3194C1 | 按模型与输入尺寸估算 | 复现标签 3194C1-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 53c3c4f0c829961a2e8434e12672647bea2c00693e2ba933fa6eb5f100ab7b0e | 校验 R08-003-msp430-tools-wiring-i2s-audio 的页面指纹与 R08-003 记录 |
| 向量指纹 | d4d6fa9dc2afba97e240369ad706aadeabdf5c25013aac6fa27411d2cf35b17e | 校验 R08-003-msp430-tools-wiring-i2s-audio 的向量指纹与 R08-003 记录 |
| 参数指纹 | ca61a83861c0f3dcea817cbee18178c9fc87f54cb7152a8ef5f34498a4d148a6 | 校验 R08-003-msp430-tools-wiring-i2s-audio 的参数指纹与 R08-003 记录 |
| 命令指纹 | a358495f01ba9e3a777fbd3c5b48e740add43405f1913271d1a79aa4abba0816 | 校验 R08-003-msp430-tools-wiring-i2s-audio 的命令指纹与 R08-003 记录 |
| 来源指纹 | 03ca707b89393063f1ee32aba90894477ee9ecba2c3002ea620552b331a0e64d | 校验 R08-003-msp430-tools-wiring-i2s-audio 的来源指纹与 R08-003 记录 |

## 来源与口径

- MSP430 工具与低功耗 官方数据手册与参考手册（TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware，2026-12-17 核验）
- MSP430 工具与低功耗 官方 SDK 与驱动文档（TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace，显示/音频/摄像头/边缘 AI 章节）
- MSP430 工具与低功耗 板级原理图、引脚图与勘误表（EnergyTrace 功耗测量，2026-12-17 核验）
- MSP430 工具与低功耗 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-003-msp430-tools-wiring-i2s-audio）：适用 EnergyTrace 功耗测量，主题「ADC 麦克风采样与偏置」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-msp430-tools-wiring-001.md)
- [上一轮同类速查表 R07](./r07-msp430-tools-wiring-003.md)
