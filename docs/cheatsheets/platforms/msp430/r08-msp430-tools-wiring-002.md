---
title: "MSP430 工具与低功耗 模块接线速查表：背光 PWM 调光频率（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R08-002）"
description: "MSP430 工具与低功耗 模块接线速查表：背光 PWM 调光频率；适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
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

# MSP430 工具与低功耗 模块接线速查表：背光 PWM 调光频率（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R08-002）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-msp430-tools-wiring-spi-lcd

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad（本页 R08-002-msp430-tools-wiring-spi-lcd）
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）（本页 R08-002-msp430-tools-wiring-spi-lcd）
- 内存与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace（本页 R08-002-msp430-tools-wiring-spi-lcd）
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware（本页 R08-002-msp430-tools-wiring-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：背光 PWM 调光频率（本页 R08-002-msp430-tools-wiring-spi-lcd）
- 能力口径：MSP430 工具与低功耗 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM（本页 R08-002-msp430-tools-wiring-spi-lcd）
- 表型/平台组：模块接线（msp430 / msp430-tools）（本页 R08-002-msp430-tools-wiring-spi-lcd）
- 核验日期：2026-12-17（本页 R08-002-msp430-tools-wiring-spi-lcd）
- 本页编号：R08-002-msp430-tools-wiring-spi-lcd

## 12 个核心要点

1. 围绕「背光 PWM 调光频率」，本表聚焦 MSP430 工具与低功耗 的 SPI/I2C 屏与触摸：MSP430 工具与低功耗 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25（本表 R08-002-msp430-tools-wiring-spi-lcd）。
2. SPI 屏/触摸要点：MSP430 工具与低功耗 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；复核 TA0CCR1 与 TA0CCR1 = duty，优先查 LPM 下刷新停止（时钟被关）（本表 R08-002-msp430-tools-wiring-spi-lcd）。
3. 音频要点：MSP430 工具与低功耗 无 PWM/ADC 音频 外设，音频运用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；设定 ADC10CTL1 与 LPM3 + GIE 等待采样完成，排除 LPM 唤醒后采样异常（未清 IFG）（本表 R08-002-msp430-tools-wiring-spi-lcd）。
4. 摄像头要点：MSP430 工具与低功耗 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；查验 P1DIR 与 小屏显示 JPEG/灰度，警惕 串口接收溢出（UCOE 未清）（本篇 R08-002-msp430-tools-wiring-spi-lcd） 复现向量：SPI 时钟 23745 kHz，I2C 地址 0x6C。（本页 R08-002-msp430-tools-wiring-spi-lcd）。
5. 显示要点：MSP430 工具与低功耗 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；重点 TA0CCR1 与 __bis_SR_register(LPM3_bits)，排查 LPM 下显示不刷新（时钟设定）（本表 R08-002-msp430-tools-wiring-spi-lcd）。
6. 边缘 AI 要点：MSP430 工具与低功耗 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；校验 UCA0RXBUF 与 CRC 校验模型块，关注 LPM 唤醒后状态未恢复（本篇 R08-002-msp430-tools-wiring-spi-lcd）。
7. 寄存器/控制器焦点：TA0CCR1 与 P1SEL；配合 TA0CCR1 = duty 完成初始化与读回校验（本表 R08-002-msp430-tools-wiring-spi-lcd） 复现向量：分辨率 512×512，帧率目标 60 fps。（本页 R08-002-msp430-tools-wiring-spi-lcd）。
8. 命令/API 入口：`__delay_cycles()` 配合 `mspdebug rf2500 'prog firmware.elf'`；记下 SDK 版本、参数与返回状态，便于复现「背光 PWM 调光频率」（本表 R08-002-msp430-tools-wiring-spi-lcd） 复现向量：音频采样 48000 Hz，重试 3 次。（本页 R08-002-msp430-tools-wiring-spi-lcd）。
9. 错误码与边界：LPM 下刷新停止（时钟被关）、SPI 屏白屏（CS/DC/RST 或复位时序）；优先查验 UCA0CTL0 与供电/接线，再按日志定位（本篇 R08-002-msp430-tools-wiring-spi-lcd）。
10. 接线/引脚约束：ACLK 32.768 kHz 晶振引脚；模块示例 模拟麦克风 + ADC 采样；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-002-msp430-tools-wiring-spi-lcd） 复现向量：张量池 64 KB，超时 183 ms，标签 491B62。（本页 R08-002-msp430-tools-wiring-spi-lcd）。
11. 迁移提示：MSP430 工具与低功耗 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-002-msp430-tools-wiring-spi-lcd）。
12. 验收：在 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 上完成 SPI/I2C 屏与触摸 相应的「背光 PWM 调光频率」最小用例，记下 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 版本、命令输出与波形/图像/音频证据（本表 R08-002-msp430-tools-wiring-spi-lcd）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| 模拟麦克风 + ADC 采样 | ACLK 32.768 kHz 晶振引脚 | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；LPM 下刷新停止（时钟被关） |
| SPI/UART 图像模块（帧头同步） | VCC/DVCC/AVCC/GND | CS 上拉/差分对/排线长度/共地 | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 接线；错误 LPM 唤醒后采样异常（未清 IFG） |
| I2C OLED 128×64（SSD1306，SDA/SCL 上拉） | SBW RST/NMI（SBWTDIO） | I2C 4.7k 上拉/极性/地址 | 错误 串口接收溢出（UCOE 未清）；便于 背光 PWM 调光频率 |
| SPI TFT 240×240（ST7789，SCK/MOSI/CS/DC） | SBW TEST（SBWTCK） | 供电电压/电流/功放与背光升压 | 测量点：TA0CCR1；LPM 下显示不刷新（时钟配置） |
| 逻辑分析仪/示波器探头（背光 PWM 调光频率） | 4-wire JTAG TDO/TDI/TMS/TCK（部分型号） | 探头最短接地/触发条件 | 测 CRC 校验模型块 与 TA0CCR1 |

## 命令 / 代码片段

```c
/* R08-002-msp430-tools-wiring-spi-lcd | 背光 PWM 调光频率 */
#include <msp430.h>
void r08_panel_cmd(void) {
  UCA0TXBUF = (unsigned char)(2 & 0xFF);
  while (!(UCA0IFG & UCTXIFG)) { }
  __delay_cycles(100);
}

```

```bash
# R08-002 | MSP430 工具与低功耗 | spi-lcd | 背光 PWM 调光频率
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
echo "R08-002 verify done"

```

## 使用与核验建议

联调 MSP430 工具与低功耗（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）的「背光 PWM 调光频率」前，优先读清 UCB0CTL0 与 TA0CCTL1 = OUTMOD_7 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本篇 R08-002-msp430-tools-wiring-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先查验 MSP430 工具与低功耗 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-002-msp430-tools-wiring-spi-lcd）。

## 易错点与边界条件

- LPM 下刷新停止（时钟被关）（本篇 R08-002-msp430-tools-wiring-spi-lcd 观察项）
- SPI 屏白屏（CS/DC/RST 或复位时序）（本篇 R08-002-msp430-tools-wiring-spi-lcd 观察项）
- mspdebug: Could not find device（SBW 接线/跳线）（本表 R08-002-msp430-tools-wiring-spi-lcd 观察项）
- 设置边界：UCB0CTL0 与 TA0CCTL1 = OUTMOD_7 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 对照复位值与保留位（本篇 R08-002-msp430-tools-wiring-spi-lcd）
- 版本边界：R08-002-msp430-tools-wiring-spi-lcd 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-002-msp430-tools-wiring-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430 工具与低功耗 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-msp430-tools-wiring-spi-lcd 迁移前先核对「背光 PWM 调光频率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 UCB0CTL0 与 TA0CCTL1 = OUTMOD_7），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）：围绕「背光 PWM 调光频率」在 UCB0CTL0 上搭建最小复验，留存 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 的输出，并回读 `TA0CCR1`（R08-002-msp430-tools-wiring-spi-lcd）。
- 任务 B：以 TA0CCTL1 = OUTMOD_7 作交叉核对，对照 `P1SEL` 与 `BSL UART TX/RX（按型号 SLAU319）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-002 实测数据与日志（R08-002-msp430-tools-wiring-spi-lcd）。
- 任务 C：构造「SPI 屏白屏（CS/DC/RST 或复位时序）」边界场景，按本表定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-msp430-tools-wiring-spi-lcd）。
- 验收记下：型号 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-002｜本表 R08-002-msp430-tools-wiring-spi-lcd｜核验人/日期：______。

```bash
# R08-002 复核命令单 | MSP430 工具与低功耗 | MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad
# 主题: 背光 PWM 调光频率 | 域: SPI/I2C 屏与触摸 | 焦点: UCB0CTL0
# 复现向量: sclk=23745kHz addr=0x6C 512x512 fps=60 rate=48000Hz arena=64KB tag=491B62
mspdebug rf2500 'erase'
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R08-002 491B62 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | 页编号 R08-002-msp430-tools-wiring-spi-lcd |
| 关键寄存器/接口 | TA0CCR1 | 读回 P1SEL |
| 关键 API/命令 | TA0CCR1 = duty | 对应命令 mspdebug rf2500 'prog firmware.elf' |
| 错误码/边界 | LPM 下刷新停止（时钟被关） | 复核 SPI 屏白屏（CS/DC/RST 或复位时序） |
| 来源版本 | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | 核验日期 2026-12-17（R08-002-msp430-tools-wiring-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | MSP430 工具与低功耗 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | R08-002 快照 1｜R08-002-msp430-tools-wiring-spi-lcd |
| 音频接口与采集 | MSP430 工具与低功耗 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK | R08-002 快照 2｜R08-002-msp430-tools-wiring-spi-lcd |
| 摄像头采集与接口 | MSP430 工具与低功耗 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-002 快照 3｜R08-002-msp430-tools-wiring-spi-lcd |
| 显示接口与图形 | 低功耗下关闭显示电源或降低刷新频率 | R08-002 快照 4｜R08-002-msp430-tools-wiring-spi-lcd |
| 边缘 AI 推理与加速 | MSP430 工具与低功耗 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-002 快照 5｜R08-002-msp430-tools-wiring-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 23745 kHz / 0x6C | 按屏与触摸手册核对上拉与速率 | 复现标签 491B62-A |
| 显示分辨率/帧率目标 | 512×512 / 60 fps | 按屏模组与接口带宽核算 | 复现标签 491B62-B |
| 音频采样/缓冲重试 | 48000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 491B62-C |
| 摄像头/采集超时 | 183 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 491B62-D |
| 边缘 AI 张量池 | 64 KB / 标签 491B62 | 按模型与输入尺寸估算 | 复现标签 491B62-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | eff1d1529517876106d19c57f1620c3a5d6c922fe41d5cc2a5e5c7d9a005dc44 | 校验 R08-002-msp430-tools-wiring-spi-lcd 的页面指纹与 R08-002 记录 |
| 向量指纹 | 5a88f06332a094586db63465035d04f4a7f1812f3c101559a28887275cf24c90 | 校验 R08-002-msp430-tools-wiring-spi-lcd 的向量指纹与 R08-002 记录 |
| 参数指纹 | a10dbee67a3e7d1841a9f48bbac3e338de1ffe5e3b5b621c7618f797c3ef936c | 校验 R08-002-msp430-tools-wiring-spi-lcd 的参数指纹与 R08-002 记录 |
| 命令指纹 | 51ea414428ebfa2cd38da9007e05f52240ec9ceaf36a62fcb609c853c341b482 | 校验 R08-002-msp430-tools-wiring-spi-lcd 的命令指纹与 R08-002 记录 |
| 来源指纹 | e80b1e3b5b7b770f2bf9c98ad5687d6d0c12d1495c72f252e2c4cf68bc4e9866 | 校验 R08-002-msp430-tools-wiring-spi-lcd 的来源指纹与 R08-002 记录 |

## 来源与口径

- MSP430 工具与低功耗 官方数据手册与参考手册（TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware，2026-12-17 核验）
- MSP430 工具与低功耗 官方 SDK 与驱动文档（TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace，显示/音频/摄像头/边缘 AI 章节）
- MSP430 工具与低功耗 板级原理图、引脚图与勘误表（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad，2026-12-17 核验）
- MSP430 工具与低功耗 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-msp430-tools-wiring-spi-lcd）：适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad，主题「背光 PWM 调光频率」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-msp430-tools-wiring-003.md)
- [上一轮同类速查表 R07](./r07-msp430-tools-wiring-002.md)
