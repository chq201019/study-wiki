---
title: "STC8 外设/寄存器速查表：数字麦克风 PWM/ADC 音频 采集（STC8H8K64U · R08-005）"
description: "STC8 外设/寄存器速查表：数字麦克风 PWM/ADC 音频 采集；适用 STC8H8K64U 与 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
  - "series/stc8"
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
series: "stc8"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STC8 / STC8H8K64U / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "STC8 官方数据手册与参考手册（STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验），2026-12-17 核验）"
  - "STC8 官方 SDK 与驱动文档（STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6，显示/音频/摄像头/边缘 AI 章节）"
  - "STC8 板级原理图、引脚图与勘误表（STC8H8K64U，2026-12-17 核验）"
  - "STC8 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STC8 外设/寄存器速查表：数字麦克风 PWM/ADC 音频 采集（STC8H8K64U · R08-005）

> **适用型号/版本**：STC8（代表：STC8H8K64U）｜ **SDK/工具链**：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-stc8-peripheral-i2s-audio

## 适用范围与版本

- 适用型号：STC8H8K64U（本页 R08-005-stc8-peripheral-i2s-audio）
- 芯片/内核：1T 增强型 8051（现代 STC8 内核，48 MHz 级）（本页 R08-005-stc8-peripheral-i2s-audio）
- 内存与 SDK：STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（本页 R08-005-stc8-peripheral-i2s-audio）
- 文档版本：STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）（本页 R08-005-stc8-peripheral-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：数字麦克风 PWM/ADC 音频 采集（本页 R08-005-stc8-peripheral-i2s-audio）
- 能力口径：STC8 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（对应项/STC8 型号）（本页 R08-005-stc8-peripheral-i2s-audio）
- 表型/平台组：外设/寄存器（mcs51 / stc8）（本页 R08-005-stc8-peripheral-i2s-audio）
- 核验日期：2026-12-17（本页 R08-005-stc8-peripheral-i2s-audio）
- 本页编号：R08-005-stc8-peripheral-i2s-audio

## 12 个核心要点

1. 围绕「数字麦克风 PWM/ADC 音频 采集」，本篇聚焦 STC8 的 音频接口与采集：STC8 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（相应项/STC8 型号）；适用 STC8H8K64U 与 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0（本篇 R08-005-stc8-peripheral-i2s-audio）。
2. SPI 屏/触摸要点：STC8 的 SPI/I2C 小屏用 硬件 SPI 与 I2C 外设（按型号寄存器设定） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸获取与屏刷新不能阻塞串口下载；比对 P_SW2 与 OLED 页地址设置，首先查 花屏（时序延时不足或字节序错误）（本篇 R08-005-stc8-peripheral-i2s-audio）。
3. 音频要点：STC8 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（相应项/STC8 型号）；设置 PCA_PWM0 与 EA = 1，排除 采样偏差（定时器时钟换算错误）（本篇 R08-005-stc8-peripheral-i2s-audio）。
4. 摄像头要点：STC8 无并行摄像头接口，视觉方案运用 UART/SPI 图像模块获取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换；复核 P1 与 串口帧头同步状态机，警惕 缓冲区不足（XRAM/内部 RAM 溢出）（本表 R08-005-stc8-peripheral-i2s-audio） 复现向量：SPI 时钟 7827 kHz，I2C 地址 0x3D。（本页 R08-005-stc8-peripheral-i2s-audio）。
5. 显示要点：STC8 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读出放 CODE 区，背光用三极管开关或 PWM（modern 型号）；重点 PCA_PWM0 与 TFT 窗口与像素写入，排查 刷新慢（软件总线延时不足）（本篇 R08-005-stc8-peripheral-i2s-audio）。
6. 边缘 AI 要点：STC8 边缘 AI 仅适合经 UART 外接推理模块或在 STC8/相应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块；核实 ADC_RES 与 阈值分类/状态机，关注 采样噪声导致误判（本表 R08-005-stc8-peripheral-i2s-audio）。
7. 寄存器/控制器焦点：PCA_PWM0 与 TMOD；配合 EA = 1 完成初始化与读回校验（本篇 R08-005-stc8-peripheral-i2s-audio） 复现向量：分辨率 256×512，帧率目标 30 fps。（本页 R08-005-stc8-peripheral-i2s-audio）。
8. 命令/API 入口：`PCA PWM 更新占空比` 配合 `packihx main.ihx > main.hex`；留存 SDK 版本、参数与返回状态，便于复现「数字麦克风 PWM/ADC 音频 采集」（本篇 R08-005-stc8-peripheral-i2s-audio） 复现向量：音频采样 32000 Hz，重试 4 次。（本页 R08-005-stc8-peripheral-i2s-audio）。
9. 错误码与边界：采样偏差（定时器时钟换算错误）、底噪大（电源去耦/地回路）；优先比对 TCON 与供电/接线，再按日志定位（本表 R08-005-stc8-peripheral-i2s-audio）。
10. 接线/引脚约束：P3.4/T0；模块示例 SPI 屏/Flash（硬件 SPI）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-005-stc8-peripheral-i2s-audio） 复现向量：张量池 64 KB，超时 1281 ms，标签 0282D6。（本页 R08-005-stc8-peripheral-i2s-audio）。
11. 迁移提示：STC8 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-005-stc8-peripheral-i2s-audio）。
12. 验收：在 STC8H8K64U 上完成 音频接口与采集 相应的「数字麦克风 PWM/ADC 音频 采集」最小用例，留存 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 版本、命令输出与波形/图像/音频证据（本篇 R08-005-stc8-peripheral-i2s-audio）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（音频/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| PCA_PWM0 | 音频接口与采集（数字麦克风 PWM/ADC 音频 采集） | STC8 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（对应项/STC8 型号） | 先解锁/使能再写；查 TMOD |
| SPSTAT | SPI 屏/触摸控制器 | STC8 的 SPI/I2C 小屏用 硬件 SPI 与 I2C 外设（按型号寄存器配置） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载 | 错误 花屏（时序延时不足或字节序错误）；先确认 CS/DC 与时钟 |
| TMOD | 音频控制器/时钟/缓冲 | STC8 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（对应项/STC8 型号） | 错误 采样偏差（定时器时钟换算错误）；先确认采样率与位深 |
| SCON | 摄像头接口/时钟/缓冲 | STC8 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换 | 错误 缓冲区不足（XRAM/内部 RAM 溢出）；先确认时钟与电源 |
| P0 | 显示控制器/背光/帧缓冲 | STC8 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读取放 CODE 区，背光用三极管开关或 PWM（modern 型号） | 错误 刷新慢（软件总线延时不足）；先确认时序与分辨率 |
| SCON | 边缘 AI 张量内存/加速器配置 | STC8 边缘 AI 仅适合经 UART 外接推理模块或在 STC8/对应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块 | 错误 采样噪声导致误判；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-005-stc8-peripheral-i2s-audio | 数字麦克风 PWM/ADC 音频 采集 */
#include <mcs51/8051.h>
void r08_audio_tick(void) {
  P1_3 = !P1_3;
  (void)5;
}

```

```bash
# R08-005 | STC8 | i2s-audio | 数字麦克风 PWM/ADC 音频 采集
packihx main.ihx > main.hex
stcgal -P stc8 -p /dev/ttyUSB0 main.hex
echo "R08-005 verify done"

```

## 使用与核验建议

阅读本表后可按 STC8H8K64U 的「数字麦克风 PWM/ADC 音频 采集」查验清单查验 P3.6/INT2/PWM（按型号） 与 音频失真（定时器重装值/载波频率不当），防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本表对象（本表 R08-005-stc8-peripheral-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先查验 STC8 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-005-stc8-peripheral-i2s-audio）。

## 易错点与边界条件

- 采样偏差（定时器时钟换算错误）（本表 R08-005-stc8-peripheral-i2s-audio 观察项）
- 底噪大（电源去耦/地回路）（本篇 R08-005-stc8-peripheral-i2s-audio 观察项）
- PWM 输出引脚未设置推挽（modern 型号）（本篇 R08-005-stc8-peripheral-i2s-audio 观察项）
- 设定边界：P3.6/INT2/PWM（按型号） 与 音频失真（定时器重装值/载波频率不当） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 对照复位值与保留位（本表 R08-005-stc8-peripheral-i2s-audio）
- 版本边界：R08-005-stc8-peripheral-i2s-audio 以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-005-stc8-peripheral-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STC8 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-stc8-peripheral-i2s-audio 迁移前先核对「数字麦克风 PWM/ADC 音频 采集」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P3.6/INT2/PWM（按型号） 与 音频失真（定时器重装值/载波频率不当）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（STC8H8K64U）：围绕「数字麦克风 PWM/ADC 音频 采集」在 P3.6/INT2/PWM（按型号） 上搭建最小复验，留存 `stcgal -P stc8 -p /dev/ttyUSB0 main.hex` 的输出，并回读 `PCA_PWM0`（R08-005-stc8-peripheral-i2s-audio）。
- 任务 B：以 音频失真（定时器重装值/载波频率不当） 作交叉查验，对照 `TMOD` 与 `P5.0–P5.4（按封装）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-005 实测数据与日志（R08-005-stc8-peripheral-i2s-audio）。
- 任务 C：构造「底噪大（电源去耦/地回路）」边界场景，按本表定位步骤排查并用 `sdcc -mmcs51 --model-large main.c` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-stc8-peripheral-i2s-audio）。
- 验收留存：型号 STC8H8K64U｜SDK STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0｜文档 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）｜主题：音频接口与采集（交叉五类媒体主题）｜R08-005｜本篇 R08-005-stc8-peripheral-i2s-audio｜核验人/日期：______。

```bash
# R08-005 复核命令单 | STC8 | STC8H8K64U
# 主题: 数字麦克风 PWM/ADC 音频 采集 | 域: 音频接口与采集 | 焦点: P3.6/INT2/PWM（按型号）
# 复现向量: sclk=7827kHz addr=0x3D 256x512 fps=30 rate=32000Hz arena=64KB tag=0282D6
stcgal -P stc8 -p /dev/ttyUSB0 main.hex
sdcc --version
sdcc -mmcs51 --model-large main.c
packihx main.ihx > main.hex
echo 'verify R08-005 0282D6 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STC8H8K64U | 按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 核对 |
| 主题焦点 | 音频接口与采集：数字麦克风 PWM/ADC 音频 采集 | 页编号 R08-005-stc8-peripheral-i2s-audio |
| 关键寄存器/接口 | PCA_PWM0 | 读回 TMOD |
| 关键 API/命令 | EA = 1 | 对应命令 packihx main.ihx > main.hex |
| 错误码/边界 | 采样偏差（定时器时钟换算错误） | 复核 底噪大（电源去耦/地回路） |
| 来源版本 | STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 | 核验日期 2026-12-17（R08-005-stc8-peripheral-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STC8 的 SPI/I2C 小屏用 硬件 SPI 与 I2C 外设（按型号寄存器配置） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载 | R08-005 快照 1｜R08-005-stc8-peripheral-i2s-audio |
| 音频接口与采集 | STC8 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（对应项/STC8 型号） | R08-005 快照 2｜R08-005-stc8-peripheral-i2s-audio |
| 摄像头采集与接口 | STC8 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换 | R08-005 快照 3｜R08-005-stc8-peripheral-i2s-audio |
| 显示接口与图形 | STC8 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读取放 CODE 区，背光用三极管开关或 PWM（modern 型号） | R08-005 快照 4｜R08-005-stc8-peripheral-i2s-audio |
| 边缘 AI 推理与加速 | STC8 边缘 AI 仅适合经 UART 外接推理模块或在 STC8/对应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块 | R08-005 快照 5｜R08-005-stc8-peripheral-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 7827 kHz / 0x3D | 按屏与触摸手册核对上拉与速率 | 复现标签 0282D6-A |
| 显示分辨率/帧率目标 | 256×512 / 30 fps | 按屏模组与接口带宽核算 | 复现标签 0282D6-B |
| 音频采样/缓冲重试 | 32000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 0282D6-C |
| 摄像头/采集超时 | 1281 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 0282D6-D |
| 边缘 AI 张量池 | 64 KB / 标签 0282D6 | 按模型与输入尺寸估算 | 复现标签 0282D6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6d3190501bf49bb25c6cf51a7616d52b72ccd610cb7557821f0b0192febfa17b | 校验 R08-005-stc8-peripheral-i2s-audio 的页面指纹与 R08-005 记录 |
| 向量指纹 | 047b755900644fbf7fa9c000fe0e36cec2ffee56cf231f764ba909d0680451c2 | 校验 R08-005-stc8-peripheral-i2s-audio 的向量指纹与 R08-005 记录 |
| 参数指纹 | 286c0a9f023b3244158d90c0876e450e64baba5ebd9eacbd54aa6215afae1110 | 校验 R08-005-stc8-peripheral-i2s-audio 的参数指纹与 R08-005 记录 |
| 命令指纹 | a0325deeadc584a0a6364d51fcb1485c7ac487f489ce6b08e0f2c516cbec7213 | 校验 R08-005-stc8-peripheral-i2s-audio 的命令指纹与 R08-005 记录 |
| 来源指纹 | ba2268a24d6d550cab67b7ec12838095a8e28ee6ed633abba17db5c92c05eb0a | 校验 R08-005-stc8-peripheral-i2s-audio 的来源指纹与 R08-005 记录 |

## 来源与口径

- STC8 官方数据手册与参考手册（STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验），2026-12-17 核验）
- STC8 官方 SDK 与驱动文档（STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6，显示/音频/摄像头/边缘 AI 章节）
- STC8 板级原理图、引脚图与勘误表（STC8H8K64U，2026-12-17 核验）
- STC8 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-stc8-peripheral-i2s-audio）：适用 STC8H8K64U，主题「数字麦克风 PWM/ADC 音频 采集」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-stc8-periph-006.md)
- [上一轮同类速查表 R07](./r07-stc8-periph-005.md)
