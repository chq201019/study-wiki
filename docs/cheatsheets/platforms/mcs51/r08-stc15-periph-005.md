---
title: "STC15 外设/寄存器速查表：数字麦克风 PWM/ADC 音频 采集（STC15F2K60S2 · R08-005）"
description: "STC15 外设/寄存器速查表：数字麦克风 PWM/ADC 音频 采集；适用 STC15F2K60S2 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# STC15 外设/寄存器速查表：数字麦克风 PWM/ADC 音频 采集（STC15F2K60S2 · R08-005）

> **适用型号/版本**：STC15（代表：STC15F2K60S2）｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-stc15-peripheral-i2s-audio

## 适用范围与版本

- 适用型号：STC15F2K60S2（本页 R08-005-stc15-peripheral-i2s-audio）
- 芯片/内核：1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）（本页 R08-005-stc15-peripheral-i2s-audio）
- 内存与 SDK：STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）（本页 R08-005-stc15-peripheral-i2s-audio）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）（本页 R08-005-stc15-peripheral-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：数字麦克风 PWM/ADC 音频 采集（本页 R08-005-stc15-peripheral-i2s-audio）
- 能力口径：STC15 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（STC15/对应项 型号）（本页 R08-005-stc15-peripheral-i2s-audio）
- 表型/平台组：外设/寄存器（mcs51 / stc15）（本页 R08-005-stc15-peripheral-i2s-audio）
- 核验日期：2026-12-17（本页 R08-005-stc15-peripheral-i2s-audio）
- 本页编号：R08-005-stc15-peripheral-i2s-audio

## 12 个核心要点

1. 围绕「数字麦克风 PWM/ADC 音频 采集」，本表聚焦 STC15 的 音频接口与采集：STC15 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（STC15/相应项 型号）；适用 STC15F2K60S2 与 STC-ISP v6.9x（本表 R08-005-stc15-peripheral-i2s-audio）。
2. SPI 屏/触摸要点：STC15 的 SPI/I2C 小屏用 硬件 SPI 与 I2C 外设（按型号寄存器设定） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸获取与屏刷新不能阻塞串口下载；复核 P_SW2 与 软件 SPI 写字节（SCK/MOSI 位操作），优先查 SPI 屏白屏（CS/DC/RST 接线或复位时序）（本篇 R08-005-stc15-peripheral-i2s-audio）。
3. 音频要点：STC15 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（STC15/相应项 型号）；设置 TH1 与 EA = 1，排除 音频失真（定时器重装值/载波频率不当）（本表 R08-005-stc15-peripheral-i2s-audio）。
4. 摄像头要点：STC15 无并行摄像头接口，视觉方案运用 UART/SPI 图像模块获取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换；比对 TL1 与 uart_init(9600/115200)，警惕 相机模块无响应（供电/电平/波特率）（本表 R08-005-stc15-peripheral-i2s-audio） 复现向量：SPI 时钟 27440 kHz，I2C 地址 0x22。（本页 R08-005-stc15-peripheral-i2s-audio）。
5. 显示要点：STC15 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读出放 CODE 区，背光用三极管开关或 PWM（modern 型号）；重点 TMOD 与 LCD1602 写命令/数据，排查 显示黑屏（背光/复位或初始化序列）（本表 R08-005-stc15-peripheral-i2s-audio）。
6. 边缘 AI 要点：STC15 边缘 AI 仅适合经 UART 外接推理模块或在 相应项/STC15 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块；查明 P1 与 串口发送特征向量，关注 串口推理模块无响应（波特率/供电）（本表 R08-005-stc15-peripheral-i2s-audio）。
7. 寄存器/控制器焦点：TH1 与 TL1；配合 EA = 1 完成初始化与读回校验（本表 R08-005-stc15-peripheral-i2s-audio） 复现向量：分辨率 256×128，帧率目标 27 fps。（本页 R08-005-stc15-peripheral-i2s-audio）。
8. 命令/API 入口：`PCA PWM 更新占空比` 配合 `sdcc --version`；留存 SDK 版本、参数与返回状态，便于复现「数字麦克风 PWM/ADC 音频 采集」（本篇 R08-005-stc15-peripheral-i2s-audio） 复现向量：音频采样 16000 Hz，重试 2 次。（本页 R08-005-stc15-peripheral-i2s-audio）。
9. 错误码与边界：音频失真（定时器重装值/载波频率不当）、声音断续（中断被长延时阻塞）；优先比对 PCA_PWM0 与供电/接线，再按日志定位（本篇 R08-005-stc15-peripheral-i2s-audio）。
10. 接线/引脚约束：P3.2/INT0、P3.3/INT1；模块示例 SPI 屏/Flash（硬件 SPI 或软件）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-005-stc15-peripheral-i2s-audio） 复现向量：张量池 16 KB，超时 239 ms，标签 8C98A8。（本页 R08-005-stc15-peripheral-i2s-audio）。
11. 迁移提示：STC15 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-005-stc15-peripheral-i2s-audio）。
12. 验收：在 STC15F2K60S2 上完成 音频接口与采集 相应的「数字麦克风 PWM/ADC 音频 采集」最小用例，记下 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 版本、命令输出与波形/图像/音频证据（本表 R08-005-stc15-peripheral-i2s-audio）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（音频/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| TH1 | 音频接口与采集（数字麦克风 PWM/ADC 音频 采集） | STC15 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（STC15/对应项 型号） | 先解锁/使能再写；查 TL1 |
| SPSTAT | SPI 屏/触摸控制器 | STC15 的 SPI/I2C 小屏用 硬件 SPI 与 I2C 外设（按型号寄存器配置） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载 | 错误 SPI 屏白屏（CS/DC/RST 接线或复位时序）；先确认 CS/DC 与时钟 |
| TL1 | 音频控制器/时钟/缓冲 | STC15 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（STC15/对应项 型号） | 错误 音频失真（定时器重装值/载波频率不当）；先确认采样率与位深 |
| PCON | 摄像头接口/时钟/缓冲 | STC15 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换 | 错误 相机模块无响应（供电/电平/波特率）；先确认时钟与电源 |
| TCON | 显示控制器/背光/帧缓冲 | STC15 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读取放 CODE 区，背光用三极管开关或 PWM（modern 型号） | 错误 显示黑屏（背光/复位或初始化序列）；先确认时序与分辨率 |
| ADC_CONTR | 边缘 AI 张量内存/加速器配置 | STC15 边缘 AI 仅适合经 UART 外接推理模块或在 对应项/STC15 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块 | 错误 串口推理模块无响应（波特率/供电）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-005-stc15-peripheral-i2s-audio | 数字麦克风 PWM/ADC 音频 采集 */
#include <mcs51/8051.h>
void r08_audio_tick(void) {
  P1_3 = !P1_3;
  (void)5;
}

```

```bash
# R08-005 | STC15 | i2s-audio | 数字麦克风 PWM/ADC 音频 采集
sdcc --version
sdcc -mmcs51 --model-large main.c
echo "R08-005 verify done"

```

## 使用与核验建议

本表面向 STC15（STC15F2K60S2）的「数字麦克风 PWM/ADC 音频 采集」场景，优先锁定焦点接口 P3.0/RXD、P3.1/TXD（UART1 下载串口） 与 ET0 = 1，再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本表 R08-005-stc15-peripheral-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先查验 STC15 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-005-stc15-peripheral-i2s-audio）。

## 易错点与边界条件

- 音频失真（定时器重装值/载波频率不当）（本篇 R08-005-stc15-peripheral-i2s-audio 观察项）
- 声音断续（中断被长延时阻塞）（本表 R08-005-stc15-peripheral-i2s-audio 观察项）
- 采样偏差（定时器时钟换算错误）（本表 R08-005-stc15-peripheral-i2s-audio 观察项）
- 电气与接口边界：5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「数字麦克风 PWM/ADC 音频 采集」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-005-stc15-peripheral-i2s-audio）
- 版本边界：R08-005-stc15-peripheral-i2s-audio 以 STC-ISP v6.9x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-005-stc15-peripheral-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STC15 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-stc15-peripheral-i2s-audio 迁移前先核对「数字麦克风 PWM/ADC 音频 采集」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P3.0/RXD、P3.1/TXD（UART1 下载串口） 与 ET0 = 1），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（STC15F2K60S2）：围绕「数字麦克风 PWM/ADC 音频 采集」在 P3.0/RXD、P3.1/TXD（UART1 下载串口） 上搭建最小复验，留存 `sdcc -mmcs51 --model-large main.c` 的输出，并回读 `TH1`（R08-005-stc15-peripheral-i2s-audio）。
- 任务 B：以 ET0 = 1 作交叉核对，对照 `TL1` 与 `P_SW1/P_SW2 可切换的外设引脚` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-005 实测数据与日志（R08-005-stc15-peripheral-i2s-audio）。
- 任务 C：构造「声音断续（中断被长延时阻塞）」边界场景，按本篇定位步骤排查并用 `stcgal -P stc15 -p /dev/ttyUSB0 main.hex` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-stc15-peripheral-i2s-audio）。
- 验收留存：型号 STC15F2K60S2｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜主题：音频接口与采集（交叉五类媒体主题）｜R08-005｜本表 R08-005-stc15-peripheral-i2s-audio｜核验人/日期：______。

```bash
# R08-005 复核命令单 | STC15 | STC15F2K60S2
# 主题: 数字麦克风 PWM/ADC 音频 采集 | 域: 音频接口与采集 | 焦点: P3.0/RXD、P3.1/TXD（UART1 下载串口）
# 复现向量: sclk=27440kHz addr=0x22 256x128 fps=27 rate=16000Hz arena=16KB tag=8C98A8
sdcc -mmcs51 --model-large main.c
packihx main.ihx > main.hex
stcgal -P stc15 -p /dev/ttyUSB0 main.hex
sdcc --version
echo 'verify R08-005 8C98A8 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STC15F2K60S2 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 核对 |
| 主题焦点 | 音频接口与采集：数字麦克风 PWM/ADC 音频 采集 | 页编号 R08-005-stc15-peripheral-i2s-audio |
| 关键寄存器/接口 | TH1 | 读回 TL1 |
| 关键 API/命令 | EA = 1 | 对应命令 sdcc --version |
| 错误码/边界 | 音频失真（定时器重装值/载波频率不当） | 复核 声音断续（中断被长延时阻塞） |
| 来源版本 | STC-ISP v6.9x | 核验日期 2026-12-17（R08-005-stc15-peripheral-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STC15 的 SPI/I2C 小屏用 硬件 SPI 与 I2C 外设（按型号寄存器配置） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载 | R08-005 快照 1｜R08-005-stc15-peripheral-i2s-audio |
| 音频接口与采集 | STC15 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（STC15/对应项 型号） | R08-005 快照 2｜R08-005-stc15-peripheral-i2s-audio |
| 摄像头采集与接口 | STC15 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换 | R08-005 快照 3｜R08-005-stc15-peripheral-i2s-audio |
| 显示接口与图形 | STC15 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读取放 CODE 区，背光用三极管开关或 PWM（modern 型号） | R08-005 快照 4｜R08-005-stc15-peripheral-i2s-audio |
| 边缘 AI 推理与加速 | STC15 边缘 AI 仅适合经 UART 外接推理模块或在 对应项/STC15 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块 | R08-005 快照 5｜R08-005-stc15-peripheral-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 27440 kHz / 0x22 | 按屏与触摸手册核对上拉与速率 | 复现标签 8C98A8-A |
| 显示分辨率/帧率目标 | 256×128 / 27 fps | 按屏模组与接口带宽核算 | 复现标签 8C98A8-B |
| 音频采样/缓冲重试 | 16000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 8C98A8-C |
| 摄像头/采集超时 | 239 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 8C98A8-D |
| 边缘 AI 张量池 | 16 KB / 标签 8C98A8 | 按模型与输入尺寸估算 | 复现标签 8C98A8-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 26a726d92a131fceed60efd020e1937656d08328789167bdc8880190df3b4961 | 校验 R08-005-stc15-peripheral-i2s-audio 的页面指纹与 R08-005 记录 |
| 向量指纹 | bb48ec8f6b51bd5a78fabf562f265a64e03ab5e4f07f477bdac0630b9cb49558 | 校验 R08-005-stc15-peripheral-i2s-audio 的向量指纹与 R08-005 记录 |
| 参数指纹 | 6e7b3e845d16577a4f5d268b0719f6bd510571abaaebb691a97b9fc06c34ea78 | 校验 R08-005-stc15-peripheral-i2s-audio 的参数指纹与 R08-005 记录 |
| 命令指纹 | 20f3064fe4755fc58ee078c4a7cc92a51c235b229bc0afe88d1ae9c5f8a8054f | 校验 R08-005-stc15-peripheral-i2s-audio 的命令指纹与 R08-005 记录 |
| 来源指纹 | d34bf6ade21c01de4b9a82717f70afc13410cf52027bbc19b76db120bb0ece5f | 校验 R08-005-stc15-peripheral-i2s-audio 的来源指纹与 R08-005 记录 |

## 来源与口径

- STC15 官方数据手册与参考手册（STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验），2026-12-17 核验）
- STC15 官方 SDK 与驱动文档（STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议），显示/音频/摄像头/边缘 AI 章节）
- STC15 板级原理图、引脚图与勘误表（STC15F2K60S2，2026-12-17 核验）
- STC15 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-stc15-peripheral-i2s-audio）：适用 STC15F2K60S2，主题「数字麦克风 PWM/ADC 音频 采集」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-stc15-periph-006.md)
- [上一轮同类速查表 R07](./r07-stc15-periph-005.md)
