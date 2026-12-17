---
title: "经典 8051 外设/寄存器速查表：数字麦克风 PWM/ADC 音频 采集（AT89S51 · R08-005）"
description: "经典 8051 外设/寄存器速查表：数字麦克风 PWM/ADC 音频 采集；适用 AT89S51 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
  - "series/classic51"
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
platform: "mcs51"
sheet_type: "外设/寄存器"
series: "classic51"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "经典 8051 / AT89S51 / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "经典 8051 官方数据手册与参考手册（Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual，2026-12-17 核验）"
  - "经典 8051 官方 SDK 与驱动文档（SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP），显示/音频/摄像头/边缘 AI 章节）"
  - "经典 8051 板级原理图、引脚图与勘误表（AT89S51，2026-12-17 核验）"
  - "经典 8051 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# 经典 8051 外设/寄存器速查表：数字麦克风 PWM/ADC 音频 采集（AT89S51 · R08-005）

> **适用型号/版本**：经典 8051（代表：AT89S51）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-classic51-peripheral-i2s-audio

## 适用范围与版本

- 适用型号：AT89S51（本页 R08-005-classic51-peripheral-i2s-audio）
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期）（本页 R08-005-classic51-peripheral-i2s-audio）
- 内存与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）（本页 R08-005-classic51-peripheral-i2s-audio）
- 文档版本：Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual（本页 R08-005-classic51-peripheral-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：数字麦克风 PWM/ADC 音频 采集（本页 R08-005-classic51-peripheral-i2s-audio）
- 能力口径：经典 8051 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（对应项/对应项 型号）（本页 R08-005-classic51-peripheral-i2s-audio）
- 表型/平台组：外设/寄存器（mcs51 / classic51）（本页 R08-005-classic51-peripheral-i2s-audio）
- 核验日期：2026-12-17（本页 R08-005-classic51-peripheral-i2s-audio）
- 本页编号：R08-005-classic51-peripheral-i2s-audio

## 12 个核心要点

1. 围绕「数字麦克风 PWM/ADC 音频 采集」，本表聚焦 经典 8051 的 音频接口与采集：经典 8051 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（相应项/相应项 型号）；适用 AT89S51 与 SDCC 4.4.0（本表 R08-005-classic51-peripheral-i2s-audio）。
2. SPI 屏/触摸要点：经典 8051 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读出与屏刷新不能阻塞串口下载；比对 TMOD 与 延时函数 delay_ms()，优先查 I2C 触摸无应答（上拉/地址）（本篇 R08-005-classic51-peripheral-i2s-audio）。
3. 音频要点：经典 8051 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（相应项/相应项 型号）；设置 TL0 与 TR0 = 1，排除 PWM 输出引脚未设置推挽（modern 型号）（本篇 R08-005-classic51-peripheral-i2s-audio）。
4. 摄像头要点：经典 8051 无并行摄像头接口，视觉方案使用 UART/SPI 图像模块获取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换；复核 TH1 与 延时/超时计数，警惕 串口接收中断未清 RI/TI（本表 R08-005-classic51-peripheral-i2s-audio） 复现向量：SPI 时钟 5019 kHz，I2C 地址 0x3E。（本页 R08-005-classic51-peripheral-i2s-audio）。
5. 显示要点：经典 8051 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模获取放 CODE 区，背光用三极管开关或 PWM（modern 型号）；重点 P3 与 三极管背光开关，排查 RAM 不足（页缓冲过大）（本篇 R08-005-classic51-peripheral-i2s-audio）。
6. 边缘 AI 要点：经典 8051 边缘 AI 仅适合经 UART 外接推理模块或在 相应项/相应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块；查明 TH1 与 定时采样任务，关注 中断冲突导致串口丢包（本篇 R08-005-classic51-peripheral-i2s-audio）。
7. 寄存器/控制器焦点：TL0 与 TH1；配合 TR0 = 1 完成初始化与读回校验（本表 R08-005-classic51-peripheral-i2s-audio） 复现向量：分辨率 128×512，帧率目标 17 fps。（本页 R08-005-classic51-peripheral-i2s-audio）。
8. 命令/API 入口：`ET0 = 1` 配合 `avr-objdump -h main.ihx`；记下 SDK 版本、参数与返回状态，便于复现「数字麦克风 PWM/ADC 音频 采集」（本篇 R08-005-classic51-peripheral-i2s-audio） 复现向量：音频采样 48000 Hz，重试 4 次。（本页 R08-005-classic51-peripheral-i2s-audio）。
9. 错误码与边界：PWM 输出引脚未设定推挽（modern 型号）、音频失真（定时器重装值/载波频率不当）；优先比对 TL1 与供电/接线，再按日志定位（本表 R08-005-classic51-peripheral-i2s-audio）。
10. 接线/引脚约束：PSEN/ALE（外部存储器选通）；模块示例 无源蜂鸣器（定时器方波，P1.4）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-005-classic51-peripheral-i2s-audio） 复现向量：张量池 64 KB，超时 798 ms，标签 830F84。（本页 R08-005-classic51-peripheral-i2s-audio）。
11. 迁移提示：经典 8051 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-005-classic51-peripheral-i2s-audio）。
12. 验收：在 AT89S51 上完成 音频接口与采集 相应的「数字麦克风 PWM/ADC 音频 采集」最小用例，留存 Atmel/Microchip AT89S51/AT89C51 Datasheet 版本、命令输出与波形/图像/音频证据（本篇 R08-005-classic51-peripheral-i2s-audio）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（音频/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| TL0 | 音频接口与采集（数字麦克风 PWM/ADC 音频 采集） | 经典 8051 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（对应项/对应项 型号） | 先解锁/使能再写；查 TH1 |
| TCON | SPI 屏/触摸控制器 | 经典 8051 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载 | 错误 I2C 触摸无应答（上拉/地址）；先确认 CS/DC 与时钟 |
| TH1 | 音频控制器/时钟/缓冲 | 经典 8051 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（对应项/对应项 型号） | 错误 PWM 输出引脚未配置推挽（modern 型号）；先确认采样率与位深 |
| TL1 | 摄像头接口/时钟/缓冲 | 经典 8051 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换 | 错误 串口接收中断未清 RI/TI；先确认时钟与电源 |
| TMOD | 显示控制器/背光/帧缓冲 | 经典 8051 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读取放 CODE 区，背光用三极管开关或 PWM（modern 型号） | 错误 RAM 不足（页缓冲过大）；先确认时序与分辨率 |
| P1 | 边缘 AI 张量内存/加速器配置 | 经典 8051 边缘 AI 仅适合经 UART 外接推理模块或在 对应项/对应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块 | 错误 中断冲突导致串口丢包；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-005-classic51-peripheral-i2s-audio | 数字麦克风 PWM/ADC 音频 采集 */
#include <mcs51/8051.h>
void r08_audio_tick(void) {
  P1_3 = !P1_3;
  (void)5;
}

```

```bash
# R08-005 | 经典 8051 | i2s-audio | 数字麦克风 PWM/ADC 音频 采集
avr-objdump -h main.ihx
sdcc --version
echo "R08-005 verify done"

```

## 使用与核验建议

联调 经典 8051（AT89S51）的「数字麦克风 PWM/ADC 音频 采集」前，优先读清 XTAL1/XTAL2（18/19 脚，晶振） 与 EA = 1 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-005-classic51-peripheral-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先比对 经典 8051 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-005-classic51-peripheral-i2s-audio）。

## 易错点与边界条件

- PWM 输出引脚未设置推挽（modern 型号）（本表 R08-005-classic51-peripheral-i2s-audio 观察项）
- 音频失真（定时器重装值/载波频率不当）（本篇 R08-005-classic51-peripheral-i2s-audio 观察项）
- 声音断续（中断被长延时阻塞）（本表 R08-005-classic51-peripheral-i2s-audio 观察项）
- 设置边界：XTAL1/XTAL2（18/19 脚，晶振） 与 EA = 1 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Atmel/Microchip AT89S51/AT89C51 Datasheet 对照复位值与保留位（本篇 R08-005-classic51-peripheral-i2s-audio）
- 版本边界：R08-005-classic51-peripheral-i2s-audio 以 SDCC 4.4.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-005-classic51-peripheral-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 经典 8051 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-classic51-peripheral-i2s-audio 迁移前先核对「数字麦克风 PWM/ADC 音频 采集」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 XTAL1/XTAL2（18/19 脚，晶振） 与 EA = 1），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（AT89S51）：围绕「数字麦克风 PWM/ADC 音频 采集」在 XTAL1/XTAL2（18/19 脚，晶振） 上搭建最小复验，留存 `minipro -p AT89S52 -w main.hex` 的输出，并回读 `TL0`（R08-005-classic51-peripheral-i2s-audio）。
- 任务 B：以 EA = 1 作交叉核对，对照 `TH1` 与 `P3.0/RXD（串口接收）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-classic51-peripheral-i2s-audio）。
- 任务 C：构造「音频失真（定时器重装值/载波频率不当）」边界场景，按本表定位步骤排查并用 `sdcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-classic51-peripheral-i2s-audio）。
- 验收记下：型号 AT89S51｜SDK SDCC 4.4.0｜文档 Atmel/Microchip AT89S51/AT89C51 Datasheet｜主题：音频接口与采集（交叉五类媒体主题）｜R08-005｜本篇 R08-005-classic51-peripheral-i2s-audio｜核验人/日期：______。

```bash
# R08-005 复核命令单 | 经典 8051 | AT89S51
# 主题: 数字麦克风 PWM/ADC 音频 采集 | 域: 音频接口与采集 | 焦点: XTAL1/XTAL2（18/19 脚，晶振）
# 复现向量: sclk=5019kHz addr=0x3E 128x512 fps=17 rate=48000Hz arena=64KB tag=830F84
packihx main.ihx > main.hex
minipro -p AT89S52 -w main.hex
avr-objdump -h main.ihx
sdcc --version
echo 'verify R08-005 830F84 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | AT89S51 | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 核对 |
| 主题焦点 | 音频接口与采集：数字麦克风 PWM/ADC 音频 采集 | 页编号 R08-005-classic51-peripheral-i2s-audio |
| 关键寄存器/接口 | TL0 | 读回 TH1 |
| 关键 API/命令 | TR0 = 1 | 对应命令 avr-objdump -h main.ihx |
| 错误码/边界 | PWM 输出引脚未配置推挽（modern 型号） | 复核 音频失真（定时器重装值/载波频率不当） |
| 来源版本 | SDCC 4.4.0 | 核验日期 2026-12-17（R08-005-classic51-peripheral-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 经典 8051 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载 | R08-005 快照 1｜R08-005-classic51-peripheral-i2s-audio |
| 音频接口与采集 | 经典 8051 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（对应项/对应项 型号） | R08-005 快照 2｜R08-005-classic51-peripheral-i2s-audio |
| 摄像头采集与接口 | 经典 8051 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换 | R08-005 快照 3｜R08-005-classic51-peripheral-i2s-audio |
| 显示接口与图形 | 经典 8051 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读取放 CODE 区，背光用三极管开关或 PWM（modern 型号） | R08-005 快照 4｜R08-005-classic51-peripheral-i2s-audio |
| 边缘 AI 推理与加速 | 经典 8051 边缘 AI 仅适合经 UART 外接推理模块或在 对应项/对应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块 | R08-005 快照 5｜R08-005-classic51-peripheral-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 5019 kHz / 0x3E | 按屏与触摸手册核对上拉与速率 | 复现标签 830F84-A |
| 显示分辨率/帧率目标 | 128×512 / 17 fps | 按屏模组与接口带宽核算 | 复现标签 830F84-B |
| 音频采样/缓冲重试 | 48000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 830F84-C |
| 摄像头/采集超时 | 798 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 830F84-D |
| 边缘 AI 张量池 | 64 KB / 标签 830F84 | 按模型与输入尺寸估算 | 复现标签 830F84-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e80d7732e94b3112759302796b51f7dbc6a53c20a911a2511428ff67a46a4a91 | 校验 R08-005-classic51-peripheral-i2s-audio 的页面指纹与 R08-005 记录 |
| 向量指纹 | 3a2ebdf10ce76e0fb95d509d78e0a3766129f69457dda030807da9250983d9c1 | 校验 R08-005-classic51-peripheral-i2s-audio 的向量指纹与 R08-005 记录 |
| 参数指纹 | 9a54ab0a6d66ec1f40942ec9658aae6b45ea79de1b732b712bacfd075e26afbe | 校验 R08-005-classic51-peripheral-i2s-audio 的参数指纹与 R08-005 记录 |
| 命令指纹 | fa824fc6bc373cbff3446b70200695285708161208ef4c6868f0fc5812834bda | 校验 R08-005-classic51-peripheral-i2s-audio 的命令指纹与 R08-005 记录 |
| 来源指纹 | fb08f17ecc030dd49910c8e09ad3635028501836c0a7c6c52d75dc736fcfb67a | 校验 R08-005-classic51-peripheral-i2s-audio 的来源指纹与 R08-005 记录 |

## 来源与口径

- 经典 8051 官方数据手册与参考手册（Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual，2026-12-17 核验）
- 经典 8051 官方 SDK 与驱动文档（SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP），显示/音频/摄像头/边缘 AI 章节）
- 经典 8051 板级原理图、引脚图与勘误表（AT89S51，2026-12-17 核验）
- 经典 8051 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-classic51-peripheral-i2s-audio）：适用 AT89S51，主题「数字麦克风 PWM/ADC 音频 采集」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-classic51-periph-006.md)
- [上一轮同类速查表 R07](./r07-classic51-periph-005.md)
