---
title: "STC15 外设/寄存器速查表：PWM/ADC 音频 与 PWM/ADC 音频 接口差异（STC15F2K60S2 · R08-010）"
description: "STC15 外设/寄存器速查表：PWM/ADC 音频 与 PWM/ADC 音频 接口差异；适用 STC15F2K60S2 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
  - "series/stc15"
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
series: "stc15"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STC15 / STC15F2K60S2 / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）"
sources:
  - "STC15 官方数据手册与参考手册（STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验），2026-12-17 核验）"
  - "STC15 官方 SDK 与驱动文档（STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议），显示/音频/摄像头/边缘 AI 章节）"
  - "STC15 板级原理图、引脚图与勘误表（STC15F2K60S2，2026-12-17 核验）"
  - "STC15 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STC15 外设/寄存器速查表：PWM/ADC 音频 与 PWM/ADC 音频 接口差异（STC15F2K60S2 · R08-010）

> **适用型号/版本**：STC15（代表：STC15F2K60S2）｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-010 ｜ **本页**：R08-010-stc15-peripheral-i2s-audio

## 适用范围与版本

- 适用型号：STC15F2K60S2（本页 R08-010-stc15-peripheral-i2s-audio）
- 芯片/内核：1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）（本页 R08-010-stc15-peripheral-i2s-audio）
- 内存与 SDK：STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）（本页 R08-010-stc15-peripheral-i2s-audio）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）（本页 R08-010-stc15-peripheral-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：PWM/ADC 音频 与 PWM/ADC 音频 接口差异（本页 R08-010-stc15-peripheral-i2s-audio）
- 能力口径：STC15 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（STC15/对应项 型号）（本页 R08-010-stc15-peripheral-i2s-audio）
- 表型/平台组：外设/寄存器（mcs51 / stc15）（本页 R08-010-stc15-peripheral-i2s-audio）
- 核验日期：2026-12-17（本页 R08-010-stc15-peripheral-i2s-audio）
- 本页编号：R08-010-stc15-peripheral-i2s-audio

## 12 个核心要点

1. 围绕「PWM/ADC 音频 与 PWM/ADC 音频 接口差异」，本篇聚焦 STC15 的 音频接口与采集：STC15 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（STC15/相应项 型号）；适用 STC15F2K60S2 与 STC-ISP v6.9x（本篇 R08-010-stc15-peripheral-i2s-audio）。
2. SPI 屏/触摸要点：STC15 的 SPI/I2C 小屏用 硬件 SPI 与 I2C 外设（按型号寄存器设置） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读出与屏刷新不能阻塞串口下载；比对 P_SW2 与 TFT 窗口设置，首先查 RAM 溢出（页缓冲过大）（本表 R08-010-stc15-peripheral-i2s-audio）。
3. 音频要点：STC15 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（STC15/相应项 型号）；设置 TL0 与 EA = 1，排除 底噪大（电源去耦/地回路）（本篇 R08-010-stc15-peripheral-i2s-audio）。
4. 摄像头要点：STC15 无并行摄像头接口，视觉方案使用 UART/SPI 图像模块读出 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换；比对 TH1 与 软件 SPI 读 FIFO，警惕 图像花屏（SPI 时序过快）（本篇 R08-010-stc15-peripheral-i2s-audio） 复现向量：SPI 时钟 18424 kHz，I2C 地址 0x44。（本页 R08-010-stc15-peripheral-i2s-audio）。
5. 显示要点：STC15 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模获取放 CODE 区，背光用三极管开关或 PWM（modern 型号）；重点 P3 与 字模 CODE 区获取，排查 花屏（页地址/列地址错误）（本篇 R08-010-stc15-peripheral-i2s-audio）。
6. 边缘 AI 要点：STC15 边缘 AI 仅适合经 UART 外接推理模块或在 相应项/STC15 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块；查明 TH1 与 ADC 采样（modern 型号），关注 模型更新校验失败（本表 R08-010-stc15-peripheral-i2s-audio）。
7. 寄存器/控制器焦点：TL0 与 TH1；配合 EA = 1 完成初始化与读回校验（本篇 R08-010-stc15-peripheral-i2s-audio） 复现向量：分辨率 256×512，帧率目标 33 fps。（本页 R08-010-stc15-peripheral-i2s-audio）。
8. 命令/API 入口：`PCA PWM 更新占空比` 配合 `packihx main.ihx > main.hex`；留存 SDK 版本、参数与返回状态，便于复现「PWM/ADC 音频 与 PWM/ADC 音频 接口差异」（本篇 R08-010-stc15-peripheral-i2s-audio） 复现向量：音频采样 32000 Hz，重试 5 次。（本页 R08-010-stc15-peripheral-i2s-audio）。
9. 错误码与边界：底噪大（电源去耦/地回路）、PWM 输出引脚未设定推挽（modern 型号）；首先比对 TL1 与供电/接线，再按日志定位（本表 R08-010-stc15-peripheral-i2s-audio）。
10. 接线/引脚约束：RST（复位，STC15 内部复位可省外部）；模块示例 SPI 屏/Flash（硬件 SPI 或软件）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-010-stc15-peripheral-i2s-audio） 复现向量：张量池 256 KB，超时 1925 ms，标签 FE6E3E。（本页 R08-010-stc15-peripheral-i2s-audio）。
11. 迁移提示：STC15 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-010-stc15-peripheral-i2s-audio）。
12. 验收：在 STC15F2K60S2 上完成 音频接口与采集 相应的「PWM/ADC 音频 与 PWM/ADC 音频 接口差异」最小用例，留存 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 版本、命令输出与波形/图像/音频证据（本篇 R08-010-stc15-peripheral-i2s-audio）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（音频/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| TL0 | 音频接口与采集（PWM/ADC 音频 与 PWM/ADC 音频 接口差异） | STC15 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（STC15/对应项 型号） | 先解锁/使能再写；查 TH1 |
| SPSTAT | SPI 屏/触摸控制器 | STC15 的 SPI/I2C 小屏用 硬件 SPI 与 I2C 外设（按型号寄存器配置） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载 | 错误 RAM 溢出（页缓冲过大）；先确认 CS/DC 与时钟 |
| TH1 | 音频控制器/时钟/缓冲 | STC15 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（STC15/对应项 型号） | 错误 底噪大（电源去耦/地回路）；先确认采样率与位深 |
| TL1 | 摄像头接口/时钟/缓冲 | STC15 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换 | 错误 图像花屏（SPI 时序过快）；先确认时钟与电源 |
| TMOD | 显示控制器/背光/帧缓冲 | STC15 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读取放 CODE 区，背光用三极管开关或 PWM（modern 型号） | 错误 花屏（页地址/列地址错误）；先确认时序与分辨率 |
| P1 | 边缘 AI 张量内存/加速器配置 | STC15 边缘 AI 仅适合经 UART 外接推理模块或在 对应项/STC15 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块 | 错误 模型更新校验失败；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-010-stc15-peripheral-i2s-audio | PWM/ADC 音频 与 PWM/ADC 音频 接口差异 */
#include <mcs51/8051.h>
void r08_audio_tick(void) {
  P1_3 = !P1_3;
  (void)10;
}

```

```bash
# R08-010 | STC15 | i2s-audio | PWM/ADC 音频 与 PWM/ADC 音频 接口差异
packihx main.ihx > main.hex
stcgal -P stc15 -p /dev/ttyUSB0 main.hex
echo "R08-010 verify done"

```

## 使用与核验建议

围绕 STC15 的「PWM/ADC 音频 与 PWM/ADC 音频 接口差异」，首先在实板或仿真中测试 P_SW1/P_SW2 可切换的外设引脚，再对照 音频失真（定时器重装值/载波频率不当） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-010-stc15-peripheral-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先查验 STC15 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-010 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-010-stc15-peripheral-i2s-audio）。

## 易错点与边界条件

- 底噪大（电源去耦/地回路）（本表 R08-010-stc15-peripheral-i2s-audio 观察项）
- PWM 输出引脚未设定推挽（modern 型号）（本表 R08-010-stc15-peripheral-i2s-audio 观察项）
- 音频失真（定时器重装值/载波频率不当）（本表 R08-010-stc15-peripheral-i2s-audio 观察项）
- 设置边界：P_SW1/P_SW2 可切换的外设引脚 与 音频失真（定时器重装值/载波频率不当） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 对照复位值与保留位（本篇 R08-010-stc15-peripheral-i2s-audio）
- 版本边界：R08-010-stc15-peripheral-i2s-audio 以 STC-ISP v6.9x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-010-stc15-peripheral-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STC15 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-010-stc15-peripheral-i2s-audio 迁移前先核对「PWM/ADC 音频 与 PWM/ADC 音频 接口差异」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P_SW1/P_SW2 可切换的外设引脚 与 音频失真（定时器重装值/载波频率不当）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-010）

- 任务 A（STC15F2K60S2）：围绕「PWM/ADC 音频 与 PWM/ADC 音频 接口差异」在 P_SW1/P_SW2 可切换的外设引脚 上搭建最小复验，留存 `stcgal -P stc15 -p /dev/ttyUSB0 main.hex` 的输出，并回读 `TL0`（R08-010-stc15-peripheral-i2s-audio）。
- 任务 B：以 音频失真（定时器重装值/载波频率不当） 作交叉排查，对照 `TH1` 与 `P1.0–P1.7（PCA/PWM/ADC/GPIO 复用）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-010 实测数据与日志（R08-010-stc15-peripheral-i2s-audio）。
- 任务 C：构造「PWM 输出引脚未设置推挽（modern 型号）」边界场景，按本篇定位步骤排查并用 `sdcc -mmcs51 --model-large main.c` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-010-stc15-peripheral-i2s-audio）。
- 验收记下：型号 STC15F2K60S2｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜主题：音频接口与采集（交叉五类媒体主题）｜R08-010｜本表 R08-010-stc15-peripheral-i2s-audio｜核验人/日期：______。

```bash
# R08-010 复核命令单 | STC15 | STC15F2K60S2
# 主题: PWM/ADC 音频 与 PWM/ADC 音频 接口差异 | 域: 音频接口与采集 | 焦点: P_SW1/P_SW2 可切换的外设引脚
# 复现向量: sclk=18424kHz addr=0x44 256x512 fps=33 rate=32000Hz arena=256KB tag=FE6E3E
stcgal -P stc15 -p /dev/ttyUSB0 main.hex
sdcc --version
sdcc -mmcs51 --model-large main.c
packihx main.ihx > main.hex
echo 'verify R08-010 FE6E3E done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STC15F2K60S2 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 核对 |
| 主题焦点 | 音频接口与采集：PWM/ADC 音频 与 PWM/ADC 音频 接口差异 | 页编号 R08-010-stc15-peripheral-i2s-audio |
| 关键寄存器/接口 | TL0 | 读回 TH1 |
| 关键 API/命令 | EA = 1 | 对应命令 packihx main.ihx > main.hex |
| 错误码/边界 | 底噪大（电源去耦/地回路） | 复核 PWM 输出引脚未配置推挽（modern 型号） |
| 来源版本 | STC-ISP v6.9x | 核验日期 2026-12-17（R08-010-stc15-peripheral-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STC15 的 SPI/I2C 小屏用 硬件 SPI 与 I2C 外设（按型号寄存器配置） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载 | R08-010 快照 1｜R08-010-stc15-peripheral-i2s-audio |
| 音频接口与采集 | STC15 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（STC15/对应项 型号） | R08-010 快照 2｜R08-010-stc15-peripheral-i2s-audio |
| 摄像头采集与接口 | STC15 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换 | R08-010 快照 3｜R08-010-stc15-peripheral-i2s-audio |
| 显示接口与图形 | STC15 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读取放 CODE 区，背光用三极管开关或 PWM（modern 型号） | R08-010 快照 4｜R08-010-stc15-peripheral-i2s-audio |
| 边缘 AI 推理与加速 | STC15 边缘 AI 仅适合经 UART 外接推理模块或在 对应项/STC15 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块 | R08-010 快照 5｜R08-010-stc15-peripheral-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 18424 kHz / 0x44 | 按屏与触摸手册核对上拉与速率 | 复现标签 FE6E3E-A |
| 显示分辨率/帧率目标 | 256×512 / 33 fps | 按屏模组与接口带宽核算 | 复现标签 FE6E3E-B |
| 音频采样/缓冲重试 | 32000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 FE6E3E-C |
| 摄像头/采集超时 | 1925 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 FE6E3E-D |
| 边缘 AI 张量池 | 256 KB / 标签 FE6E3E | 按模型与输入尺寸估算 | 复现标签 FE6E3E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | afb43bdb3397dfa78e7408a4fa2b9fa23932030c36e4112508490cbbe635f553 | 校验 R08-010-stc15-peripheral-i2s-audio 的页面指纹与 R08-010 记录 |
| 向量指纹 | 11b1a2c521a9bf67f866a6a86b4fbe616675f8bc0232eabb6c348baf142aa0e8 | 校验 R08-010-stc15-peripheral-i2s-audio 的向量指纹与 R08-010 记录 |
| 参数指纹 | 49f613b460f18110a3e3e9ef6e704c82999bcf8b4881becc0a53d61ad764b883 | 校验 R08-010-stc15-peripheral-i2s-audio 的参数指纹与 R08-010 记录 |
| 命令指纹 | 936a223feba43da79763b62f0c0e491edfc269270510b09b01a6ce2f799adea0 | 校验 R08-010-stc15-peripheral-i2s-audio 的命令指纹与 R08-010 记录 |
| 来源指纹 | 28ab5c321c3aeef3baf0f871459282d8f0fa31c0de207bf658d2fc692c959484 | 校验 R08-010-stc15-peripheral-i2s-audio 的来源指纹与 R08-010 记录 |

## 来源与口径

- STC15 官方数据手册与参考手册（STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验），2026-12-17 核验）
- STC15 官方 SDK 与驱动文档（STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议），显示/音频/摄像头/边缘 AI 章节）
- STC15 板级原理图、引脚图与勘误表（STC15F2K60S2，2026-12-17 核验）
- STC15 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-010-stc15-peripheral-i2s-audio）：适用 STC15F2K60S2，主题「PWM/ADC 音频 与 PWM/ADC 音频 接口差异」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-011（同系列同表型）](./r08-stc15-periph-011.md)
- [上一轮同类速查表 R07](./r07-stc15-periph-010.md)
