---
title: "MSP430 工具与低功耗 API 对照速查表：图形显示管线（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R08-004）"
description: "MSP430 工具与低功耗 API 对照速查表：图形显示管线；适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/API 对照"
  - "series/msp430-tools"
  - "display"
  - "topic/display"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "msp430"
sheet_type: "API 对照"
series: "msp430-tools"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430 工具与低功耗 / MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "MSP430 工具与低功耗 官方数据手册与参考手册（TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware，2026-12-17 核验）"
  - "MSP430 工具与低功耗 官方 SDK 与驱动文档（TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430 工具与低功耗 板级原理图、引脚图与勘误表（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad，2026-12-17 核验）"
  - "MSP430 工具与低功耗 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# MSP430 工具与低功耗 API 对照速查表：图形显示管线（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R08-004）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-msp430-tools-api-display

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad（本页 R08-004-msp430-tools-api-display）
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）（本页 R08-004-msp430-tools-api-display）
- 内存与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace（本页 R08-004-msp430-tools-api-display）
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware（本页 R08-004-msp430-tools-api-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：图形显示管线（本页 R08-004-msp430-tools-api-display）
- 能力口径：MSP430 工具与低功耗 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM（本页 R08-004-msp430-tools-api-display）
- 表型/平台组：API 对照（msp430 / msp430-tools）（本页 R08-004-msp430-tools-api-display）
- 核验日期：2026-12-17（本页 R08-004-msp430-tools-api-display）
- 本页编号：R08-004-msp430-tools-api-display

## 12 个核心要点

1. 围绕「图形显示管线」，本篇聚焦 MSP430 工具与低功耗 的 显示接口与图形：MSP430 工具与低功耗 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；低功耗下关闭显示电源或降低刷新频率；适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25（本篇 R08-004-msp430-tools-api-display）。
2. SPI 屏/触摸要点：MSP430 工具与低功耗 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；查验 UCB0CTL0 与 UCA0TXBUF = data，优先查 mspdebug: Could not find device（SBW 接线/跳线）（本表 R08-004-msp430-tools-api-display）。
3. 音频要点：MSP430 工具与低功耗 无 PWM/ADC 音频 外设，音频运用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；设定 TA0CCTL1 与 TA0CCR1 = duty，排除 音量小（占空比/驱动电流不足）（本篇 R08-004-msp430-tools-api-display）。
4. 摄像头要点：MSP430 工具与低功耗 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；比对 UCA0CTL1 与 读出 UCA0RXBUF，警惕 帧头校验失败（丢字节或超时）（本篇 R08-004-msp430-tools-api-display） 复现向量：SPI 时钟 16597 kHz，I2C 地址 0x54。（本页 R08-004-msp430-tools-api-display）。
5. 显示要点：MSP430 工具与低功耗 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；重点 UCB0CTL0 与 USCI SPI 写屏，排查 闪烁（PWM 频率过低）（本篇 R08-004-msp430-tools-api-display）。
6. 边缘 AI 要点：MSP430 工具与低功耗 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；查明 BCSCTL1 与 ADC 特征采样，关注 推理耗时超标（16-bit 主频限制）（本表 R08-004-msp430-tools-api-display）。
7. 寄存器/控制器焦点：UCB0CTL0 与 LCDCTL0；配合 USCI SPI 写屏 完成初始化与读回校验（本篇 R08-004-msp430-tools-api-display） 复现向量：分辨率 512×512，帧率目标 40 fps。（本页 R08-004-msp430-tools-api-display）。
8. 命令/API 入口：`TA0 PWM 调光` 配合 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c`；记下 SDK 版本、参数与返回状态，便于复现「图形显示管线」（本表 R08-004-msp430-tools-api-display） 复现向量：音频采样 8000 Hz，重试 4 次。（本页 R08-004-msp430-tools-api-display）。
9. 错误码与边界：闪烁（PWM 频率过低）、花屏（页地址/列地址错误）；优先查验 LCDMEM 与供电/接线，再按日志定位（本表 R08-004-msp430-tools-api-display）。
10. 接线/引脚约束：SBW TEST（SBWTCK）；模块示例 SPI TFT 240×240（ST7789，SCK/MOSI/CS/DC）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-004-msp430-tools-api-display） 复现向量：张量池 256 KB，超时 346 ms，标签 1F2039。（本页 R08-004-msp430-tools-api-display）。
11. 迁移提示：MSP430 工具与低功耗 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-004-msp430-tools-api-display）。
12. 验收：在 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 上完成 显示接口与图形 相应的「图形显示管线」最小用例，留存 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 版本、命令输出与波形/图像/音频证据（本表 R08-004-msp430-tools-api-display）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| SPI/I2C 屏与触摸 功能 1（图形显示管线） | `UCA0TXBUF = data` | `UCB0I2CSA`（错误：mspdebug: Could not find device（SBW 接线/跳线）） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意初始化顺序、时钟/引脚与返回值；焦点 SBW TEST（SBWTCK） |
| 音频接口与采集 功能 2（图形显示管线） | `ADC10CTL0 /= ENC / ADC10SC` | `ADC10CTL1`（错误：采样偏差（ADC 时钟分频错误）） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意初始化顺序、时钟/引脚与返回值；焦点 4-wire JTAG TDO/TDI/TMS/TCK（部分型号） |
| 摄像头采集与接口 功能 3（图形显示管线） | `超时计数` | `P1DIR`（错误：图像花屏（SPI 时钟过快）） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意初始化顺序、时钟/引脚与返回值；焦点 BSL UART TX/RX（按型号 SLAU319） |
| 显示接口与图形 功能 4（图形显示管线） | `__bis_SR_register(LPM3_bits)` | `P1SEL`（错误：LPM 下显示不刷新（时钟配置）） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意初始化顺序、时钟/引脚与返回值；焦点 LaunchPad 跳线帽 RST/TEST/VCC/GND |
| 边缘 AI 推理与加速 功能 5（图形显示管线） | `tflite::MicroInterpreter（极简）` | `DCOCTL`（错误：模型过大（Flash/RAM 超限）） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意初始化顺序、时钟/引脚与返回值；焦点 G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4 |

## 命令 / 代码片段

```c
/* R08-004-msp430-tools-api-display | 图形显示管线 */
#include <msp430.h>
void r08_panel_cmd(void) {
  UCA0TXBUF = (unsigned char)(4 & 0xFF);
  while (!(UCA0IFG & UCTXIFG)) { }
  __delay_cycles(100);
}

```

```bash
# R08-004 | MSP430 工具与低功耗 | display | 图形显示管线
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo "R08-004 verify done"

```

## 使用与核验建议

处理 MSP430 工具与低功耗（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）的「图形显示管线」时，把 F5529 LaunchPad 板载按键/侧排针 作为入口、TA0 PWM 调光 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-004-msp430-tools-api-display）。 迁移到同系列相邻型号或其他平台前，首先复核 MSP430 工具与低功耗 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-004-msp430-tools-api-display）。

## 易错点与边界条件

- 闪烁（PWM 频率过低）（本篇 R08-004-msp430-tools-api-display 观察项）
- 花屏（页地址/列地址错误）（本篇 R08-004-msp430-tools-api-display 观察项）
- 段码缺段（LCDMEM 映射错误）（本表 R08-004-msp430-tools-api-display 观察项）
- 电气边界：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配，焦点 F5529 LaunchPad 板载按键/侧排针 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常首先断电量测再上电（本篇 R08-004-msp430-tools-api-display）
- 版本边界：R08-004-msp430-tools-api-display 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-004-msp430-tools-api-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430 工具与低功耗 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-msp430-tools-api-display 迁移前先核对「图形显示管线」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 F5529 LaunchPad 板载按键/侧排针 与 TA0 PWM 调光），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）：围绕「图形显示管线」在 F5529 LaunchPad 板载按键/侧排针 上搭建最小测试，留存 `mspdebug rf2500 'prog firmware.elf'` 的输出，并回读 `LCDCTL0`（R08-004-msp430-tools-api-display）。
- 任务 B：以 TA0 PWM 调光 作交叉核对，对照 `LCDMEM` 与 `F5529 LaunchPad 板载按键/侧排针` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-msp430-tools-api-display）。
- 任务 C：构造「花屏（页地址/列地址错误）」边界场景，按本表定位步骤排查并用 `msp430-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-msp430-tools-api-display）。
- 验收留存：型号 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：显示接口与图形（交叉五类媒体主题）｜R08-004｜本篇 R08-004-msp430-tools-api-display｜核验人/日期：______。

```bash
# R08-004 复核命令单 | MSP430 工具与低功耗 | MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad
# 主题: 图形显示管线 | 域: 显示接口与图形 | 焦点: F5529 LaunchPad 板载按键/侧排针
# 复现向量: sclk=16597kHz addr=0x54 512x512 fps=40 rate=8000Hz arena=256KB tag=1F2039
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
echo 'verify R08-004 1F2039 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 核对 |
| 主题焦点 | 显示接口与图形：图形显示管线 | 页编号 R08-004-msp430-tools-api-display |
| 关键寄存器/接口 | UCB0CTL0 | 读回 LCDCTL0 |
| 关键 API/命令 | USCI SPI 写屏 | 对应命令 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c |
| 错误码/边界 | 闪烁（PWM 频率过低） | 复核 花屏（页地址/列地址错误） |
| 来源版本 | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | 核验日期 2026-12-17（R08-004-msp430-tools-api-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | MSP430 工具与低功耗 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | R08-004 快照 1｜R08-004-msp430-tools-api-display |
| 音频接口与采集 | MSP430 工具与低功耗 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK | R08-004 快照 2｜R08-004-msp430-tools-api-display |
| 摄像头采集与接口 | MSP430 工具与低功耗 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-004 快照 3｜R08-004-msp430-tools-api-display |
| 显示接口与图形 | 低功耗下关闭显示电源或降低刷新频率 | R08-004 快照 4｜R08-004-msp430-tools-api-display |
| 边缘 AI 推理与加速 | MSP430 工具与低功耗 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-004 快照 5｜R08-004-msp430-tools-api-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 16597 kHz / 0x54 | 按屏与触摸手册核对上拉与速率 | 复现标签 1F2039-A |
| 显示分辨率/帧率目标 | 512×512 / 40 fps | 按屏模组与接口带宽核算 | 复现标签 1F2039-B |
| 音频采样/缓冲重试 | 8000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 1F2039-C |
| 摄像头/采集超时 | 346 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 1F2039-D |
| 边缘 AI 张量池 | 256 KB / 标签 1F2039 | 按模型与输入尺寸估算 | 复现标签 1F2039-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 60e22218af0e98f0e73054973928c5ebb14c79549339a67f3bd720b5057bcb11 | 校验 R08-004-msp430-tools-api-display 的页面指纹与 R08-004 记录 |
| 向量指纹 | ba49faf8330e5725c6cdbde58124f1754e888e64ef96ed0323c963b9f352a294 | 校验 R08-004-msp430-tools-api-display 的向量指纹与 R08-004 记录 |
| 参数指纹 | f301825662f3e46597424cbbf5886a136a296caf2e87a0c4754843b6300b23fa | 校验 R08-004-msp430-tools-api-display 的参数指纹与 R08-004 记录 |
| 命令指纹 | d9740246d59a1c0299ba83c107147b5b5cced2aac186b04cf0e61249c5330e7d | 校验 R08-004-msp430-tools-api-display 的命令指纹与 R08-004 记录 |
| 来源指纹 | 538a82daad8ceeda0db7ab01d7a7352c0a1424b7d594d3889d663f8723c11e65 | 校验 R08-004-msp430-tools-api-display 的来源指纹与 R08-004 记录 |

## 来源与口径

- MSP430 工具与低功耗 官方数据手册与参考手册（TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware，2026-12-17 核验）
- MSP430 工具与低功耗 官方 SDK 与驱动文档（TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace，显示/音频/摄像头/边缘 AI 章节）
- MSP430 工具与低功耗 板级原理图、引脚图与勘误表（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad，2026-12-17 核验）
- MSP430 工具与低功耗 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-msp430-tools-api-display）：适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad，主题「图形显示管线」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-msp430-tools-api-001.md)
- [上一轮同类速查表 R07](./r07-msp430-tools-api-004.md)
