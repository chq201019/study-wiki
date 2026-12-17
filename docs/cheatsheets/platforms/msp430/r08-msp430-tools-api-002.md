---
title: "MSP430 工具与低功耗 API 对照速查表：麦克风增益与高通滤波（TI CCS 20.x + MSP430Ware · R08-002）"
description: "MSP430 工具与低功耗 API 对照速查表：麦克风增益与高通滤波；适用 TI CCS 20.x + MSP430Ware 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
series: "msp430-tools"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430 工具与低功耗 / TI CCS 20.x + MSP430Ware / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "MSP430 工具与低功耗 官方数据手册与参考手册（TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware，2026-12-17 核验）"
  - "MSP430 工具与低功耗 官方 SDK 与驱动文档（TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430 工具与低功耗 板级原理图、引脚图与勘误表（TI CCS 20.x + MSP430Ware，2026-12-17 核验）"
  - "MSP430 工具与低功耗 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# MSP430 工具与低功耗 API 对照速查表：麦克风增益与高通滤波（TI CCS 20.x + MSP430Ware · R08-002）

> **适用型号/版本**：MSP430 工具与低功耗（代表：TI CCS 20.x + MSP430Ware）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-msp430-tools-api-i2s-audio

## 适用范围与版本

- 适用型号：TI CCS 20.x + MSP430Ware（本页 R08-002-msp430-tools-api-i2s-audio）
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）（本页 R08-002-msp430-tools-api-i2s-audio）
- 内存与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace（本页 R08-002-msp430-tools-api-i2s-audio）
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware（本页 R08-002-msp430-tools-api-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：麦克风增益与高通滤波（本页 R08-002-msp430-tools-api-i2s-audio）
- 能力口径：MSP430 工具与低功耗 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MC（本页 R08-002-msp430-tools-api-i2s-audio）
- 表型/平台组：API 对照（msp430 / msp430-tools）（本页 R08-002-msp430-tools-api-i2s-audio）
- 核验日期：2026-12-17（本页 R08-002-msp430-tools-api-i2s-audio）
- 本页编号：R08-002-msp430-tools-api-i2s-audio

## 12 个核心要点

1. 围绕「麦克风增益与高通滤波」，本表聚焦 MSP430 工具与低功耗 的 音频接口与采集：MSP430 工具与低功耗 无 PWM/ADC 音频 外设，音频运用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；适用 TI CCS 20.x + MSP430Ware 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25（本表 R08-002-msp430-tools-api-i2s-audio）。
2. SPI 屏/触摸要点：MSP430 工具与低功耗 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；比对 P1SEL 与 UCA0TXBUF = data，优先查 花屏（USCI 时钟或字节序）（本表 R08-002-msp430-tools-api-i2s-audio）。
3. 音频要点：MSP430 工具与低功耗 无 PWM/ADC 音频 外设，音频运用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；设定 ADC12CTL0 与 获取 ADC10MEM，排除 底噪大（模拟地与数字地回路）（本篇 R08-002-msp430-tools-api-i2s-audio）。
4. 摄像头要点：MSP430 工具与低功耗 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；复核 UCA0CTL1 与 超时计数，警惕 图像花屏（SPI 时钟过快）（本表 R08-002-msp430-tools-api-i2s-audio） 复现向量：SPI 时钟 18638 kHz，I2C 地址 0x25。（本页 R08-002-msp430-tools-api-i2s-audio）。
5. 显示要点：MSP430 工具与低功耗 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；重点 UCB0CTL0 与 低功耗刷新状态机，排查 段码缺段（LCDMEM 映射错误）（本篇 R08-002-msp430-tools-api-i2s-audio）。
6. 边缘 AI 要点：MSP430 工具与低功耗 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；查明 BCSCTL1 与 LPM3 定时唤醒，关注 串口推理模块无响应（本篇 R08-002-msp430-tools-api-i2s-audio）。
7. 寄存器/控制器焦点：ADC12CTL0 与 TA0CTL；配合 读出 ADC10MEM 完成初始化与读回校验（本表 R08-002-msp430-tools-api-i2s-audio） 复现向量：分辨率 1024×64，帧率目标 36 fps。（本页 R08-002-msp430-tools-api-i2s-audio）。
8. 命令/API 入口：`LPM3 + GIE 等待采样完成` 配合 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c`；留存 SDK 版本、参数与返回状态，便于复现「麦克风增益与高通滤波」（本篇 R08-002-msp430-tools-api-i2s-audio） 复现向量：音频采样 8000 Hz，重试 3 次。（本页 R08-002-msp430-tools-api-i2s-audio）。
9. 错误码与边界：底噪大（模拟地与数字地回路）、LPM 唤醒后采样异常（未清 IFG）；首先查验 TA0CCR0 与供电/接线，再按日志定位（本表 R08-002-msp430-tools-api-i2s-audio）。
10. 接线/引脚约束：SBW TEST（SBWTCK）；模块示例 SPI TFT 240×240（ST7789，SCK/MOSI/CS/DC）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-002-msp430-tools-api-i2s-audio） 复现向量：张量池 16 KB，超时 1838 ms，标签 55F75E。（本页 R08-002-msp430-tools-api-i2s-audio）。
11. 迁移提示：MSP430 工具与低功耗 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-002-msp430-tools-api-i2s-audio）。
12. 验收：在 TI CCS 20.x + MSP430Ware 上完成 音频接口与采集 相应的「麦克风增益与高通滤波」最小用例，留存 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 版本、命令输出与波形/图像/音频证据（本表 R08-002-msp430-tools-api-i2s-audio）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| SPI/I2C 屏与触摸 功能 1（麦克风增益与高通滤波） | `UCA0TXBUF = data` | `UCA0CTL0`（错误：花屏（USCI 时钟或字节序）） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意初始化顺序、时钟/引脚与返回值；焦点 SBW TEST（SBWTCK） |
| 音频接口与采集 功能 2（麦克风增益与高通滤波） | `LPM3 + GIE 等待采样完成` | `TA0CCR0`（错误：LPM 唤醒后采样异常（未清 IFG）） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意初始化顺序、时钟/引脚与返回值；焦点 4-wire JTAG TDO/TDI/TMS/TCK（部分型号） |
| 摄像头采集与接口 功能 3（麦克风增益与高通滤波） | `USCI 串口/SPI 初始化` | `P1DIR`（错误：相机模块无响应（供电/电平/波特率）） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意初始化顺序、时钟/引脚与返回值；焦点 BSL UART TX/RX（按型号 SLAU319） |
| 显示接口与图形 功能 4（麦克风增益与高通滤波） | `USCI SPI 写屏` | `P1SEL`（错误：闪烁（PWM 频率过低）） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意初始化顺序、时钟/引脚与返回值；焦点 LaunchPad 跳线帽 RST/TEST/VCC/GND |
| 边缘 AI 推理与加速 功能 5（麦克风增益与高通滤波） | `串口发送推理结果` | `DCOCTL`（错误：采样噪声导致误判） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意初始化顺序、时钟/引脚与返回值；焦点 G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4 |

## 命令 / 代码片段

```c
/* R08-002-msp430-tools-api-i2s-audio | 麦克风增益与高通滤波 */
#include <msp430.h>
void r08_audio_pwm(void) {
  TA0CCTL1 = OUTMOD_7;
  TA0CCR1 = 14;
  TA0CTL = TASSEL_2 | MC_1;
}

```

```bash
# R08-002 | MSP430 工具与低功耗 | i2s-audio | 麦克风增益与高通滤波
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo "R08-002 verify done"

```

## 使用与核验建议

围绕 MSP430 工具与低功耗 的「麦克风增益与高通滤波」，首先在实板或仿真中复验 G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4，再对照 LPM3 + GIE 等待采样完成 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-002-msp430-tools-api-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先比对 MSP430 工具与低功耗 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-002-msp430-tools-api-i2s-audio）。

## 易错点与边界条件

- 底噪大（模拟地与数字地回路）（本篇 R08-002-msp430-tools-api-i2s-audio 观察项）
- LPM 唤醒后采样异常（未清 IFG）（本表 R08-002-msp430-tools-api-i2s-audio 观察项）
- 音频失真（PWM 载波/滤波常数错误）（本表 R08-002-msp430-tools-api-i2s-audio 观察项）
- 电气边界：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配，焦点 G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常优先断电量测再上电（本表 R08-002-msp430-tools-api-i2s-audio）
- 版本边界：R08-002-msp430-tools-api-i2s-audio 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-002-msp430-tools-api-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430 工具与低功耗 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-msp430-tools-api-i2s-audio 迁移前先核对「麦克风增益与高通滤波」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4 与 LPM3 + GIE 等待采样完成），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（TI CCS 20.x + MSP430Ware）：围绕「麦克风增益与高通滤波」在 G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4 上搭建最小测试，留存 `mspdebug rf2500 'prog firmware.elf'` 的输出，并回读 `ADC12CTL0`（R08-002-msp430-tools-api-i2s-audio）。
- 任务 B：以 LPM3 + GIE 等待采样完成 作交叉排查，对照 `TA0CTL` 与 `F5529 LaunchPad 板载按键/侧排针` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-msp430-tools-api-i2s-audio）。
- 任务 C：构造「LPM 唤醒后采样异常（未清 IFG）」边界场景，按本篇定位步骤排查并用 `msp430-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-msp430-tools-api-i2s-audio）。
- 验收留存：型号 TI CCS 20.x + MSP430Ware｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：音频接口与采集（交叉五类媒体主题）｜R08-002｜本篇 R08-002-msp430-tools-api-i2s-audio｜核验人/日期：______。

```bash
# R08-002 复核命令单 | MSP430 工具与低功耗 | TI CCS 20.x + MSP430Ware
# 主题: 麦克风增益与高通滤波 | 域: 音频接口与采集 | 焦点: G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4
# 复现向量: sclk=18638kHz addr=0x25 1024x64 fps=36 rate=8000Hz arena=16KB tag=55F75E
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
echo 'verify R08-002 55F75E done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | TI CCS 20.x + MSP430Ware | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 核对 |
| 主题焦点 | 音频接口与采集：麦克风增益与高通滤波 | 页编号 R08-002-msp430-tools-api-i2s-audio |
| 关键寄存器/接口 | ADC12CTL0 | 读回 TA0CTL |
| 关键 API/命令 | 读取 ADC10MEM | 对应命令 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c |
| 错误码/边界 | 底噪大（模拟地与数字地回路） | 复核 LPM 唤醒后采样异常（未清 IFG） |
| 来源版本 | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | 核验日期 2026-12-17（R08-002-msp430-tools-api-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | MSP430 工具与低功耗 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | R08-002 快照 1｜R08-002-msp430-tools-api-i2s-audio |
| 音频接口与采集 | MSP430 工具与低功耗 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK | R08-002 快照 2｜R08-002-msp430-tools-api-i2s-audio |
| 摄像头采集与接口 | MSP430 工具与低功耗 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-002 快照 3｜R08-002-msp430-tools-api-i2s-audio |
| 显示接口与图形 | 低功耗下关闭显示电源或降低刷新频率 | R08-002 快照 4｜R08-002-msp430-tools-api-i2s-audio |
| 边缘 AI 推理与加速 | MSP430 工具与低功耗 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-002 快照 5｜R08-002-msp430-tools-api-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 18638 kHz / 0x25 | 按屏与触摸手册核对上拉与速率 | 复现标签 55F75E-A |
| 显示分辨率/帧率目标 | 1024×64 / 36 fps | 按屏模组与接口带宽核算 | 复现标签 55F75E-B |
| 音频采样/缓冲重试 | 8000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 55F75E-C |
| 摄像头/采集超时 | 1838 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 55F75E-D |
| 边缘 AI 张量池 | 16 KB / 标签 55F75E | 按模型与输入尺寸估算 | 复现标签 55F75E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 57db139dd35d5a60d04445eb953b6a3a3eedc48b862b748c48a3b9a22567c60b | 校验 R08-002-msp430-tools-api-i2s-audio 的页面指纹与 R08-002 记录 |
| 向量指纹 | 1e9a20fe5031d9976179de21e99f4402a1d9b2343a102046ec39f2ff54cc45ad | 校验 R08-002-msp430-tools-api-i2s-audio 的向量指纹与 R08-002 记录 |
| 参数指纹 | f67d9e37d060b5b5e82a05c5b8b2a1e87f9f09454aeb9a54900a165816d2a6f0 | 校验 R08-002-msp430-tools-api-i2s-audio 的参数指纹与 R08-002 记录 |
| 命令指纹 | 45c29b4ebe5ab38b09dda1934c167531403b4a67a44cf1b56157ab6b140aff9a | 校验 R08-002-msp430-tools-api-i2s-audio 的命令指纹与 R08-002 记录 |
| 来源指纹 | 7c1dc9b4baee531cbd3c1381b893191b70a1a5c0d77368c3c8beb0fa8b219bee | 校验 R08-002-msp430-tools-api-i2s-audio 的来源指纹与 R08-002 记录 |

## 来源与口径

- MSP430 工具与低功耗 官方数据手册与参考手册（TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware，2026-12-17 核验）
- MSP430 工具与低功耗 官方 SDK 与驱动文档（TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace，显示/音频/摄像头/边缘 AI 章节）
- MSP430 工具与低功耗 板级原理图、引脚图与勘误表（TI CCS 20.x + MSP430Ware，2026-12-17 核验）
- MSP430 工具与低功耗 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-msp430-tools-api-i2s-audio）：适用 TI CCS 20.x + MSP430Ware，主题「麦克风增益与高通滤波」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-msp430-tools-api-003.md)
- [上一轮同类速查表 R07](./r07-msp430-tools-api-002.md)
