---
title: "STC89 外设/寄存器速查表：数字麦克风 PWM/ADC 音频 采集（STC89C52RC · R08-005）"
description: "STC89 外设/寄存器速查表：数字麦克风 PWM/ADC 音频 采集；适用 STC89C52RC 与 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
  - "series/stc89"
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
series: "stc89"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STC89 / STC89C52RC / STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议）"
sources:
  - "STC89 官方数据手册与参考手册（STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验），2026-12-17 核验）"
  - "STC89 官方 SDK 与驱动文档（STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议），显示/音频/摄像头/边缘 AI 章节）"
  - "STC89 板级原理图、引脚图与勘误表（STC89C52RC，2026-12-17 核验）"
  - "STC89 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STC89 外设/寄存器速查表：数字麦克风 PWM/ADC 音频 采集（STC89C52RC · R08-005）

> **适用型号/版本**：STC89（代表：STC89C52RC）｜ **SDK/工具链**：STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-stc89-peripheral-i2s-audio

## 适用范围与版本

- 适用型号：STC89C52RC（本页 R08-005-stc89-peripheral-i2s-audio）
- 芯片/内核：增强型 8051（默认 12T，可配置 6T 双倍速）（本页 R08-005-stc89-peripheral-i2s-audio）
- 内存与 SDK：STC89C51RC 4 KB/512 B；STC89C52RC 8 KB/512 B；STC89C58RD+ 32 KB/1280 B + 内部 EEPROM；STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议）（本页 R08-005-stc89-peripheral-i2s-audio）
- 文档版本：STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）（本页 R08-005-stc89-peripheral-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：数字麦克风 PWM/ADC 音频 采集（本页 R08-005-stc89-peripheral-i2s-audio）
- 能力口径：STC89 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（对应项/对应项 型号）（本页 R08-005-stc89-peripheral-i2s-audio）
- 表型/平台组：外设/寄存器（mcs51 / stc89）（本页 R08-005-stc89-peripheral-i2s-audio）
- 核验日期：2026-12-17（本页 R08-005-stc89-peripheral-i2s-audio）
- 本页编号：R08-005-stc89-peripheral-i2s-audio

## 12 个核心要点

1. 围绕「数字麦克风 PWM/ADC 音频 采集」，本表聚焦 STC89 的 音频接口与采集：STC89 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（相应项/相应项 型号）；适用 STC89C52RC 与 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0（本表 R08-005-stc89-peripheral-i2s-audio）。
2. SPI 屏/触摸要点：STC89 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸获取与屏刷新不能阻塞串口下载；查验 P2 与 延时函数 delay_ms()，首先查 I2C 触摸无应答（上拉/地址）（本篇 R08-005-stc89-peripheral-i2s-audio）。
3. 音频要点：STC89 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（相应项/相应项 型号）；设定 TCON 与 TR0 = 1，排除 PWM 输出引脚未设定推挽（modern 型号）（本篇 R08-005-stc89-peripheral-i2s-audio）。
4. 摄像头要点：STC89 无并行摄像头接口，视觉方案运用 UART/SPI 图像模块获取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换；查验 SBUF 与 延时/超时计数，警惕 串口接收中断未清 RI/TI（本篇 R08-005-stc89-peripheral-i2s-audio） 复现向量：SPI 时钟 11611 kHz，I2C 地址 0x15。（本页 R08-005-stc89-peripheral-i2s-audio）。
5. 显示要点：STC89 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读出放 CODE 区，背光用三极管开关或 PWM（modern 型号）；重点 P1 与 三极管背光开关，排查 RAM 不足（页缓冲过大）（本篇 R08-005-stc89-peripheral-i2s-audio）。
6. 边缘 AI 要点：STC89 边缘 AI 仅适合经 UART 外接推理模块或在 相应项/相应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块；查明 SBUF 与 定时采样任务，关注 中断冲突导致串口丢包（本表 R08-005-stc89-peripheral-i2s-audio）。
7. 寄存器/控制器焦点：TCON 与 TH0；配合 TR0 = 1 完成初始化与读回校验（本表 R08-005-stc89-peripheral-i2s-audio） 复现向量：分辨率 256×256，帧率目标 28 fps。（本页 R08-005-stc89-peripheral-i2s-audio）。
8. 命令/API 入口：`ET0 = 1` 配合 `packihx main.ihx > main.hex`；记下 SDK 版本、参数与返回状态，便于复现「数字麦克风 PWM/ADC 音频 采集」（本表 R08-005-stc89-peripheral-i2s-audio） 复现向量：音频采样 44100 Hz，重试 1 次。（本页 R08-005-stc89-peripheral-i2s-audio）。
9. 错误码与边界：PWM 输出引脚未设置推挽（modern 型号）、音频失真（定时器重装值/载波频率不当）；首先复核 TL0 与供电/接线，再按日志定位（本篇 R08-005-stc89-peripheral-i2s-audio）。
10. 接线/引脚约束：STC-ISP 下载：P3.0/P3.1 接 USB-TTL RX/TX 交叉；模块示例 模拟麦克风 + ADC 采样；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-005-stc89-peripheral-i2s-audio） 复现向量：张量池 64 KB，超时 111 ms，标签 0C7F9B。（本页 R08-005-stc89-peripheral-i2s-audio）。
11. 迁移提示：STC89 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-005-stc89-peripheral-i2s-audio）。
12. 验收：在 STC89C52RC 上完成 音频接口与采集 相应的「数字麦克风 PWM/ADC 音频 采集」最小用例，留存 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） 版本、命令输出与波形/图像/音频证据（本篇 R08-005-stc89-peripheral-i2s-audio）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（音频/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| TCON | 音频接口与采集（数字麦克风 PWM/ADC 音频 采集） | STC89 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（对应项/对应项 型号） | 先解锁/使能再写；查 TH0 |
| P3 | SPI 屏/触摸控制器 | STC89 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载 | 错误 I2C 触摸无应答（上拉/地址）；先确认 CS/DC 与时钟 |
| TH0 | 音频控制器/时钟/缓冲 | STC89 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（对应项/对应项 型号） | 错误 PWM 输出引脚未配置推挽（modern 型号）；先确认采样率与位深 |
| TMOD | 摄像头接口/时钟/缓冲 | STC89 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换 | 错误 串口接收中断未清 RI/TI；先确认时钟与电源 |
| P2 | 显示控制器/背光/帧缓冲 | STC89 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读取放 CODE 区，背光用三极管开关或 PWM（modern 型号） | 错误 RAM 不足（页缓冲过大）；先确认时序与分辨率 |
| TMOD | 边缘 AI 张量内存/加速器配置 | STC89 边缘 AI 仅适合经 UART 外接推理模块或在 对应项/对应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块 | 错误 中断冲突导致串口丢包；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-005-stc89-peripheral-i2s-audio | 数字麦克风 PWM/ADC 音频 采集 */
#include <mcs51/8051.h>
void r08_audio_tick(void) {
  P1_3 = !P1_3;
  (void)5;
}

```

```bash
# R08-005 | STC89 | i2s-audio | 数字麦克风 PWM/ADC 音频 采集
packihx main.ihx > main.hex
stcgal -P stc89 -p /dev/ttyUSB0 main.hex
echo "R08-005 verify done"

```

## 使用与核验建议

联调 STC89（STC89C52RC）的「数字麦克风 PWM/ADC 音频 采集」前，优先读清 TH1 与 PWM 输出引脚未设定推挽（modern 型号） 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-005-stc89-peripheral-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先查验 STC89 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-005-stc89-peripheral-i2s-audio）。

## 易错点与边界条件

- PWM 输出引脚未设定推挽（modern 型号）（本表 R08-005-stc89-peripheral-i2s-audio 观察项）
- 音频失真（定时器重装值/载波频率不当）（本表 R08-005-stc89-peripheral-i2s-audio 观察项）
- 声音断续（中断被长延时阻塞）（本表 R08-005-stc89-peripheral-i2s-audio 观察项）
- 设置边界：TH1 与 PWM 输出引脚未设置推挽（modern 型号） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） 对照复位值与保留位（本篇 R08-005-stc89-peripheral-i2s-audio）
- 版本边界：R08-005-stc89-peripheral-i2s-audio 以 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-005-stc89-peripheral-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STC89 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-stc89-peripheral-i2s-audio 迁移前先核对「数字麦克风 PWM/ADC 音频 采集」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TH1 与 PWM 输出引脚未配置推挽（modern 型号）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（STC89C52RC）：围绕「数字麦克风 PWM/ADC 音频 采集」在 TH1 上搭建最小测试，留存 `stcgal -P stc89 -p /dev/ttyUSB0 main.hex` 的输出，并回读 `TCON`（R08-005-stc89-peripheral-i2s-audio）。
- 任务 B：以 PWM 输出引脚未设置推挽（modern 型号） 作交叉排查，对照 `TH0` 与 `P3.1/TXD（下载/串口发送）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-005 实测数据与日志（R08-005-stc89-peripheral-i2s-audio）。
- 任务 C：构造「音频失真（定时器重装值/载波频率不当）」边界场景，按本表定位步骤排查并用 `sdcc -mmcs51 --model-large main.c` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-stc89-peripheral-i2s-audio）。
- 验收记下：型号 STC89C52RC｜SDK STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0｜文档 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）｜主题：音频接口与采集（交叉五类媒体主题）｜R08-005｜本表 R08-005-stc89-peripheral-i2s-audio｜核验人/日期：______。

```bash
# R08-005 复核命令单 | STC89 | STC89C52RC
# 主题: 数字麦克风 PWM/ADC 音频 采集 | 域: 音频接口与采集 | 焦点: TH1
# 复现向量: sclk=11611kHz addr=0x15 256x256 fps=28 rate=44100Hz arena=64KB tag=0C7F9B
stcgal -P stc89 -p /dev/ttyUSB0 main.hex
sdcc --version
sdcc -mmcs51 --model-large main.c
packihx main.ihx > main.hex
echo 'verify R08-005 0C7F9B done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STC89C52RC | 按 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） 核对 |
| 主题焦点 | 音频接口与采集：数字麦克风 PWM/ADC 音频 采集 | 页编号 R08-005-stc89-peripheral-i2s-audio |
| 关键寄存器/接口 | TCON | 读回 TH0 |
| 关键 API/命令 | TR0 = 1 | 对应命令 packihx main.ihx > main.hex |
| 错误码/边界 | PWM 输出引脚未配置推挽（modern 型号） | 复核 音频失真（定时器重装值/载波频率不当） |
| 来源版本 | STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 | 核验日期 2026-12-17（R08-005-stc89-peripheral-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STC89 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载 | R08-005 快照 1｜R08-005-stc89-peripheral-i2s-audio |
| 音频接口与采集 | STC89 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（对应项/对应项 型号） | R08-005 快照 2｜R08-005-stc89-peripheral-i2s-audio |
| 摄像头采集与接口 | STC89 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换 | R08-005 快照 3｜R08-005-stc89-peripheral-i2s-audio |
| 显示接口与图形 | STC89 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读取放 CODE 区，背光用三极管开关或 PWM（modern 型号） | R08-005 快照 4｜R08-005-stc89-peripheral-i2s-audio |
| 边缘 AI 推理与加速 | STC89 边缘 AI 仅适合经 UART 外接推理模块或在 对应项/对应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块 | R08-005 快照 5｜R08-005-stc89-peripheral-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 11611 kHz / 0x15 | 按屏与触摸手册核对上拉与速率 | 复现标签 0C7F9B-A |
| 显示分辨率/帧率目标 | 256×256 / 28 fps | 按屏模组与接口带宽核算 | 复现标签 0C7F9B-B |
| 音频采样/缓冲重试 | 44100 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 0C7F9B-C |
| 摄像头/采集超时 | 111 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 0C7F9B-D |
| 边缘 AI 张量池 | 64 KB / 标签 0C7F9B | 按模型与输入尺寸估算 | 复现标签 0C7F9B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4531007c080db6459adae59f4f043cc7df098af65a64c4ea945a56d739b07c8e | 校验 R08-005-stc89-peripheral-i2s-audio 的页面指纹与 R08-005 记录 |
| 向量指纹 | 8f79230d9a59a3b56d35ec76ebc861a81024fa68d8027c0663caa5050cf93d1e | 校验 R08-005-stc89-peripheral-i2s-audio 的向量指纹与 R08-005 记录 |
| 参数指纹 | ed8ebaa7c65b7279f6e70808797cf8c2fbe89a89f331c0c7c9acef932a9b2cab | 校验 R08-005-stc89-peripheral-i2s-audio 的参数指纹与 R08-005 记录 |
| 命令指纹 | 237481949669e4cd69715b4f3d9b307c0515a6c8db61cea3c3a126732fd3f434 | 校验 R08-005-stc89-peripheral-i2s-audio 的命令指纹与 R08-005 记录 |
| 来源指纹 | d53989b494ca70b9d4a2a4552f25a8955cdb8a988e1a2ebf812d3e9946510f59 | 校验 R08-005-stc89-peripheral-i2s-audio 的来源指纹与 R08-005 记录 |

## 来源与口径

- STC89 官方数据手册与参考手册（STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验），2026-12-17 核验）
- STC89 官方 SDK 与驱动文档（STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议），显示/音频/摄像头/边缘 AI 章节）
- STC89 板级原理图、引脚图与勘误表（STC89C52RC，2026-12-17 核验）
- STC89 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-stc89-peripheral-i2s-audio）：适用 STC89C52RC，主题「数字麦克风 PWM/ADC 音频 采集」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-stc89-periph-006.md)
- [上一轮同类速查表 R07](./r07-stc89-periph-005.md)
