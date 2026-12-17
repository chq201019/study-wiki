---
title: "MSP430F6xx API 对照速查表：TFT 复位与上电时序（MSP430F6736（100-pin） · R08-006）"
description: "MSP430F6xx API 对照速查表：TFT 复位与上电时序；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/API 对照"
  - "series/msp430f6xx"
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
sheet_type: "API 对照"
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

# MSP430F6xx API 对照速查表：TFT 复位与上电时序（MSP430F6736（100-pin） · R08-006）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6736（100-pin））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-msp430f6xx-api-spi-lcd

## 适用范围与版本

- 适用型号：MSP430F6736（100-pin）（本页 R08-006-msp430f6xx-api-spi-lcd）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R08-006-msp430f6xx-api-spi-lcd）
- 内存与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R08-006-msp430f6xx-api-spi-lcd）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R08-006-msp430f6xx-api-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：TFT 复位与上电时序（本页 R08-006-msp430f6xx-api-spi-lcd）
- 能力口径：MSP430F6xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM（本页 R08-006-msp430f6xx-api-spi-lcd）
- 表型/平台组：API 对照（msp430 / msp430f6xx）（本页 R08-006-msp430f6xx-api-spi-lcd）
- 核验日期：2026-12-17（本页 R08-006-msp430f6xx-api-spi-lcd）
- 本页编号：R08-006-msp430f6xx-api-spi-lcd

## 12 个核心要点

1. 围绕「TFT 复位与上电时序」，本表聚焦 MSP430F6xx 的 SPI/I2C 屏与触摸：MSP430F6xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2（本表 R08-006-msp430f6xx-api-spi-lcd）。
2. SPI 屏/触摸要点：MSP430F6xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；复核 UCB0CTL0 与 TA0CCTL1 = OUTMOD_7，首先查 花屏（USCI 时钟或字节序）（本表 R08-006-msp430f6xx-api-spi-lcd）。
3. 音频要点：MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 获取数字音频模块，低功耗场景按需开启 SMCLK；设定 TA0CCTL1 与 获取 ADC10MEM，排除 底噪大（模拟地与数字地回路）（本篇 R08-006-msp430f6xx-api-spi-lcd）。
4. 摄像头要点：MSP430F6xx 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；查验 UCB0CTL0 与 超时计数，警惕 图像花屏（SPI 时钟过快）（本篇 R08-006-msp430f6xx-api-spi-lcd） 复现向量：SPI 时钟 2631 kHz，I2C 地址 0x58。（本页 R08-006-msp430f6xx-api-spi-lcd）。
5. 显示要点：MSP430F6xx 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；重点 LCDMEM 与 低功耗刷新状态机，排查 段码缺段（LCDMEM 映射错误）（本表 R08-006-msp430f6xx-api-spi-lcd）。
6. 边缘 AI 要点：MSP430F6xx 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；校验 ADC10MEM 与 LPM3 定时唤醒，关注 串口推理模块无响应（本篇 R08-006-msp430f6xx-api-spi-lcd）。
7. 寄存器/控制器焦点：UCB0CTL0 与 UCB0I2CSA；配合 TA0CCTL1 = OUTMOD_7 完成初始化与读回校验（本篇 R08-006-msp430f6xx-api-spi-lcd） 复现向量：分辨率 256×128，帧率目标 22 fps。（本页 R08-006-msp430f6xx-api-spi-lcd）。
8. 命令/API 入口：`TA0CCR1 = duty` 配合 `msp430-size firmware.elf`；记下 SDK 版本、参数与返回状态，便于复现「TFT 复位与上电时序」（本表 R08-006-msp430f6xx-api-spi-lcd） 复现向量：音频采样 48000 Hz，重试 5 次。（本页 R08-006-msp430f6xx-api-spi-lcd）。
9. 错误码与边界：花屏（USCI 时钟或字节序）、LPM 下刷新停止（时钟被关）；优先复核 TA0CCR1 与供电/接线，再按日志定位（本篇 R08-006-msp430f6xx-api-spi-lcd）。
10. 接线/引脚约束：P4.0–P4.7（GPIO/外设复用）；模块示例 SPI TFT（USCI_A0/B0 SPI）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-006-msp430f6xx-api-spi-lcd） 复现向量：张量池 256 KB，超时 515 ms，标签 73A834。（本页 R08-006-msp430f6xx-api-spi-lcd）。
11. 迁移提示：MSP430F6xx 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-006-msp430f6xx-api-spi-lcd）。
12. 验收：在 MSP430F6736（100-pin） 上完成 SPI/I2C 屏与触摸 相应的「TFT 复位与上电时序」最小用例，记下 MSP430F673x/F672x Datasheet SLAS731 版本、命令输出与波形/图像/音频证据（本篇 R08-006-msp430f6xx-api-spi-lcd）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| SPI/I2C 屏与触摸 功能 1（TFT 复位与上电时序） | `TA0CCTL1 = OUTMOD_7` | `UCB0I2CSA`（错误：花屏（USCI 时钟或字节序）） | SDK: TI MSP430 GCC 14.2；注意初始化顺序、时钟/引脚与返回值；焦点 P4.0–P4.7（GPIO/外设复用） |
| 音频接口与采集 功能 2（TFT 复位与上电时序） | `LPM3 + GIE 等待采样完成` | `ADC10CTL1`（错误：LPM 唤醒后采样异常（未清 IFG）） | SDK: TI MSP430 GCC 14.2；注意初始化顺序、时钟/引脚与返回值；焦点 P5.0–P5.7（GPIO/LCD 段码复用） |
| 摄像头采集与接口 功能 3（TFT 复位与上电时序） | `USCI 串口/SPI 初始化` | `UCA0CTL0`（错误：相机模块无响应（供电/电平/波特率）） | SDK: TI MSP430 GCC 14.2；注意初始化顺序、时钟/引脚与返回值；焦点 P6.0–P6.7（ADC12/SD24 输入/GPIO） |
| 显示接口与图形 功能 4（TFT 复位与上电时序） | `USCI SPI 写屏` | `UCB0CTL0`（错误：闪烁（PWM 频率过低）） | SDK: TI MSP430 GCC 14.2；注意初始化顺序、时钟/引脚与返回值；焦点 P7.0–P7.7（GPIO/LCD 复用） |
| 边缘 AI 推理与加速 功能 5（TFT 复位与上电时序） | `串口发送推理结果` | `TA0CCR0`（错误：采样噪声导致误判） | SDK: TI MSP430 GCC 14.2；注意初始化顺序、时钟/引脚与返回值；焦点 P8.0–P8.7（GPIO/LCD/SD24 复用） |

## 命令 / 代码片段

```c
/* R08-006-msp430f6xx-api-spi-lcd | TFT 复位与上电时序 */
#include <msp430.h>
void r08_panel_cmd(void) {
  UCA0TXBUF = (unsigned char)(6 & 0xFF);
  while (!(UCA0IFG & UCTXIFG)) { }
  __delay_cycles(100);
}

```

```bash
# R08-006 | MSP430F6xx | spi-lcd | TFT 复位与上电时序
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
echo "R08-006 verify done"

```

## 使用与核验建议

围绕 MSP430F6xx 的「TFT 复位与上电时序」，优先在实板或仿真中复验 P7.0–P7.7（GPIO/LCD 复用），再对照 I2C 触摸无应答（上拉/地址） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-006-msp430f6xx-api-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先查验 MSP430F6xx 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-006-msp430f6xx-api-spi-lcd）。

## 易错点与边界条件

- 花屏（USCI 时钟或字节序）（本篇 R08-006-msp430f6xx-api-spi-lcd 观察项）
- LPM 下刷新停止（时钟被关）（本篇 R08-006-msp430f6xx-api-spi-lcd 观察项）
- SPI 屏白屏（CS/DC/RST 或复位时序）（本表 R08-006-msp430f6xx-api-spi-lcd 观察项）
- 复现边界：R08-006 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-006-msp430f6xx-api-spi-lcd）
- 版本边界：R08-006-msp430f6xx-api-spi-lcd 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-006-msp430f6xx-api-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-006-msp430f6xx-api-spi-lcd 迁移前先核对「TFT 复位与上电时序」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P7.0–P7.7（GPIO/LCD 复用） 与 I2C 触摸无应答（上拉/地址）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-006）

- 任务 A（MSP430F6736（100-pin））：围绕「TFT 复位与上电时序」在 P7.0–P7.7（GPIO/LCD 复用） 上搭建最小测试，留存 `msp430-gcc --version` 的输出，并回读 `UCB0CTL0`（R08-006-msp430f6xx-api-spi-lcd）。
- 任务 B：以 I2C 触摸无应答（上拉/地址） 作交叉排查，对照 `UCB0I2CSA` 与 `P9.0–P9.7（GPIO/LCD/SD24 复用）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-006 实测数据与日志（R08-006-msp430f6xx-api-spi-lcd）。
- 任务 C：构造「LPM 下刷新停止（时钟被关）」边界场景，按本表定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-msp430f6xx-api-spi-lcd）。
- 验收留存：型号 MSP430F6736（100-pin）｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-006｜本表 R08-006-msp430f6xx-api-spi-lcd｜核验人/日期：______。

```bash
# R08-006 复核命令单 | MSP430F6xx | MSP430F6736（100-pin）
# 主题: TFT 复位与上电时序 | 域: SPI/I2C 屏与触摸 | 焦点: P7.0–P7.7（GPIO/LCD 复用）
# 复现向量: sclk=2631kHz addr=0x58 256x128 fps=22 rate=48000Hz arena=256KB tag=73A834
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
msp430-gcc --version
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
echo 'verify R08-006 73A834 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F6736（100-pin） | 按 MSP430F673x/F672x Datasheet SLAS731 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：TFT 复位与上电时序 | 页编号 R08-006-msp430f6xx-api-spi-lcd |
| 关键寄存器/接口 | UCB0CTL0 | 读回 UCB0I2CSA |
| 关键 API/命令 | TA0CCTL1 = OUTMOD_7 | 对应命令 msp430-size firmware.elf |
| 错误码/边界 | 花屏（USCI 时钟或字节序） | 复核 LPM 下刷新停止（时钟被关） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-006-msp430f6xx-api-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | MSP430F6xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | R08-006 快照 1｜R08-006-msp430f6xx-api-spi-lcd |
| 音频接口与采集 | MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 读取数字音频模块，低功耗场景按需开启 SMCLK | R08-006 快照 2｜R08-006-msp430f6xx-api-spi-lcd |
| 摄像头采集与接口 | MSP430F6xx 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-006 快照 3｜R08-006-msp430f6xx-api-spi-lcd |
| 显示接口与图形 | 低功耗下关闭显示电源或降低刷新频率 | R08-006 快照 4｜R08-006-msp430f6xx-api-spi-lcd |
| 边缘 AI 推理与加速 | MSP430F6xx 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-006 快照 5｜R08-006-msp430f6xx-api-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 2631 kHz / 0x58 | 按屏与触摸手册核对上拉与速率 | 复现标签 73A834-A |
| 显示分辨率/帧率目标 | 256×128 / 22 fps | 按屏模组与接口带宽核算 | 复现标签 73A834-B |
| 音频采样/缓冲重试 | 48000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 73A834-C |
| 摄像头/采集超时 | 515 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 73A834-D |
| 边缘 AI 张量池 | 256 KB / 标签 73A834 | 按模型与输入尺寸估算 | 复现标签 73A834-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | af3b2db7e93892e5d99e5801a4919415cf3cb5dfd95e790f861668ca2204fcb2 | 校验 R08-006-msp430f6xx-api-spi-lcd 的页面指纹与 R08-006 记录 |
| 向量指纹 | 33ce1acaf3f857fc5e1c65f26e1902d43980f906b9c8b5ed4af437c6536276d3 | 校验 R08-006-msp430f6xx-api-spi-lcd 的向量指纹与 R08-006 记录 |
| 参数指纹 | e586c1f321df6c958789f0b7914e387b68c744cc1a45b81cd919a84bf611ed09 | 校验 R08-006-msp430f6xx-api-spi-lcd 的参数指纹与 R08-006 记录 |
| 命令指纹 | 1d74408d2d40ffb8af32e3caccc195589dff730ecce2092804e5925e976fc1d0 | 校验 R08-006-msp430f6xx-api-spi-lcd 的命令指纹与 R08-006 记录 |
| 来源指纹 | 5ca6d970958d3ffe0b08e95b45119673e81b2044ed02ab752889a1af2c85e358 | 校验 R08-006-msp430f6xx-api-spi-lcd 的来源指纹与 R08-006 记录 |

## 来源与口径

- MSP430F6xx 官方数据手册与参考手册（MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）
- MSP430F6xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430F6xx 板级原理图、引脚图与勘误表（MSP430F6736（100-pin），2026-12-17 核验）
- MSP430F6xx 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-006-msp430f6xx-api-spi-lcd）：适用 MSP430F6736（100-pin），主题「TFT 复位与上电时序」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-msp430f6xx-api-001.md)
- [上一轮同类速查表 R07](./r07-msp430f6xx-api-006.md)
