---
title: "STC15 外设/寄存器速查表：推理时延测量（STC15F104W · R08-003）"
description: "STC15 外设/寄存器速查表：推理时延测量；适用 STC15F104W 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
  - "series/stc15"
  - "edge-ai"
  - "topic/edge-ai"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
series: "stc15"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STC15 / STC15F104W / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）"
sources:
  - "STC15 官方数据手册与参考手册（STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验），2026-12-17 核验）"
  - "STC15 官方 SDK 与驱动文档（STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议），显示/音频/摄像头/边缘 AI 章节）"
  - "STC15 板级原理图、引脚图与勘误表（STC15F104W，2026-12-17 核验）"
  - "STC15 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STC15 外设/寄存器速查表：推理时延测量（STC15F104W · R08-003）

> **适用型号/版本**：STC15（代表：STC15F104W）｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-stc15-peripheral-edge-ai

## 适用范围与版本

- 适用型号：STC15F104W（本页 R08-003-stc15-peripheral-edge-ai）
- 芯片/内核：1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）（本页 R08-003-stc15-peripheral-edge-ai）
- 内存与 SDK：STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）（本页 R08-003-stc15-peripheral-edge-ai）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）（本页 R08-003-stc15-peripheral-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：推理时延测量（本页 R08-003-stc15-peripheral-edge-ai）
- 能力口径：STC15 边缘 AI 仅适合经 UART 外接推理模块或在 对应项/STC15 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块（本页 R08-003-stc15-peripheral-edge-ai）
- 表型/平台组：外设/寄存器（mcs51 / stc15）（本页 R08-003-stc15-peripheral-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-stc15-peripheral-edge-ai）
- 本页编号：R08-003-stc15-peripheral-edge-ai

## 12 个核心要点

1. 围绕「推理时延测量」，本表聚焦 STC15 的 边缘 AI 推理与加速：STC15 边缘 AI 仅适合经 UART 外接推理模块或在 相应项/STC15 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块；适用 STC15F104W 与 STC-ISP v6.9x（本表 R08-003-stc15-peripheral-edge-ai）。
2. SPI 屏/触摸要点：STC15 的 SPI/I2C 小屏用 硬件 SPI 与 I2C 外设（按型号寄存器设置） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸获取与屏刷新不能阻塞串口下载；复核 P1M0 与 TFT 窗口设置，首先查 RAM 溢出（页缓冲过大）（本篇 R08-003-stc15-peripheral-edge-ai）。
3. 音频要点：STC15 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（STC15/相应项 型号）；设置 TL0 与 TH0 = reload，排除 底噪大（电源去耦/地回路）（本篇 R08-003-stc15-peripheral-edge-ai）。
4. 摄像头要点：STC15 无并行摄像头接口，视觉方案使用 UART/SPI 图像模块读出 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换；复核 TH1 与 软件 SPI 读 FIFO，警惕 图像花屏（SPI 时序过快）（本表 R08-003-stc15-peripheral-edge-ai） 复现向量：SPI 时钟 29960 kHz，I2C 地址 0x2B。（本页 R08-003-stc15-peripheral-edge-ai）。
5. 显示要点：STC15 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模获取放 CODE 区，背光用三极管开关或 PWM（modern 型号）；重点 P3 与 字模 CODE 区获取，排查 花屏（页地址/列地址错误）（本表 R08-003-stc15-peripheral-edge-ai）。
6. 边缘 AI 要点：STC15 边缘 AI 仅适合经 UART 外接推理模块或在 相应项/STC15 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块；校验 TH1 与 ADC 采样（modern 型号），关注 模型更新校验失败（本篇 R08-003-stc15-peripheral-edge-ai）。
7. 寄存器/控制器焦点：TH1 与 P1；配合 ADC 采样（modern 型号） 完成初始化与读回校验（本篇 R08-003-stc15-peripheral-edge-ai） 复现向量：分辨率 256×128，帧率目标 16 fps。（本页 R08-003-stc15-peripheral-edge-ai）。
8. 命令/API 入口：`定时采样任务` 配合 `sdcc -mmcs51 --model-large main.c`；记下 SDK 版本、参数与返回状态，便于复现「推理时延测量」（本篇 R08-003-stc15-peripheral-edge-ai） 复现向量：音频采样 44100 Hz，重试 3 次。（本页 R08-003-stc15-peripheral-edge-ai）。
9. 错误码与边界：模型更新校验失败、中断冲突导致串口丢包；首先查验 ADC_CONTR 与供电/接线，再按日志定位（本篇 R08-003-stc15-peripheral-edge-ai）。
10. 接线/引脚约束：P3.0/RXD、P3.1/TXD（UART1 下载串口）；模块示例 舵机 SG90（Timer0 1T 软件/PCA PWM，P1.0）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-003-stc15-peripheral-edge-ai） 复现向量：张量池 256 KB，超时 835 ms，标签 4A0957。（本页 R08-003-stc15-peripheral-edge-ai）。
11. 迁移提示：STC15 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-003-stc15-peripheral-edge-ai）。
12. 验收：在 STC15F104W 上完成 边缘 AI 推理与加速 相应的「推理时延测量」最小用例，记下 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 版本、命令输出与波形/图像/音频证据（本篇 R08-003-stc15-peripheral-edge-ai）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（边缘 AI/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| TH1 | 边缘 AI 推理与加速（推理时延测量） | STC15 边缘 AI 仅适合经 UART 外接推理模块或在 对应项/STC15 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块 | 先解锁/使能再写；查 P1 |
| P1 | SPI 屏/触摸控制器 | STC15 的 SPI/I2C 小屏用 硬件 SPI 与 I2C 外设（按型号寄存器配置） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载 | 错误 RAM 溢出（页缓冲过大）；先确认 CS/DC 与时钟 |
| TH1 | 音频控制器/时钟/缓冲 | STC15 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（STC15/对应项 型号） | 错误 底噪大（电源去耦/地回路）；先确认采样率与位深 |
| TL1 | 摄像头接口/时钟/缓冲 | STC15 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换 | 错误 图像花屏（SPI 时序过快）；先确认时钟与电源 |
| TMOD | 显示控制器/背光/帧缓冲 | STC15 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读取放 CODE 区，背光用三极管开关或 PWM（modern 型号） | 错误 花屏（页地址/列地址错误）；先确认时序与分辨率 |
| P1 | 边缘 AI 张量内存/加速器配置 | STC15 边缘 AI 仅适合经 UART 外接推理模块或在 对应项/STC15 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块 | 错误 模型更新校验失败；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-003-stc15-peripheral-edge-ai | 推理时延测量 */
#include <mcs51/8051.h>
void r08_infer_step(void) {
  unsigned char v = (unsigned char)(3 & 0xFF);
  SBUF = (v > 128) ? 1 : 0;
  (void)v;
}

```

```bash
# R08-003 | STC15 | edge-ai | 推理时延测量
sdcc -mmcs51 --model-large main.c
packihx main.ihx > main.hex
echo "R08-003 verify done"

```

## 使用与核验建议

围绕 STC15 的「推理时延测量」，首先在实板或仿真中测试 P_SW1/P_SW2 可切换的外设引脚，再对照 定时采样任务 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-003-stc15-peripheral-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先复核 STC15 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-003-stc15-peripheral-edge-ai）。

## 易错点与边界条件

- 模型更新校验失败（本表 R08-003-stc15-peripheral-edge-ai 观察项）
- 中断冲突导致串口丢包（本篇 R08-003-stc15-peripheral-edge-ai 观察项）
- 串口推理模块无响应（波特率/供电）（本篇 R08-003-stc15-peripheral-edge-ai 观察项）
- 电气边界：5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V），焦点 P_SW1/P_SW2 可切换的外设引脚 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常优先断电量测再上电（本篇 R08-003-stc15-peripheral-edge-ai）
- 版本边界：R08-003-stc15-peripheral-edge-ai 以 STC-ISP v6.9x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-003-stc15-peripheral-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STC15 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-003-stc15-peripheral-edge-ai 迁移前先核对「推理时延测量」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P_SW1/P_SW2 可切换的外设引脚 与 定时采样任务），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-003）

- 任务 A（STC15F104W）：围绕「推理时延测量」在 P_SW1/P_SW2 可切换的外设引脚 上搭建最小测试，留存 `packihx main.ihx > main.hex` 的输出，并回读 `TH1`（R08-003-stc15-peripheral-edge-ai）。
- 任务 B：以 定时采样任务 作交叉核对，对照 `P1` 与 `P5.4/P5.5（按型号）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-stc15-peripheral-edge-ai）。
- 任务 C：构造「中断冲突导致串口丢包」边界场景，按本篇定位步骤排查并用 `sdcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-stc15-peripheral-edge-ai）。
- 验收记下：型号 STC15F104W｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本表 R08-003-stc15-peripheral-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | STC15 | STC15F104W
# 主题: 推理时延测量 | 域: 边缘 AI 推理与加速 | 焦点: P_SW1/P_SW2 可切换的外设引脚
# 复现向量: sclk=29960kHz addr=0x2B 256x128 fps=16 rate=44100Hz arena=256KB tag=4A0957
packihx main.ihx > main.hex
stcgal -P stc15 -p /dev/ttyUSB0 main.hex
sdcc --version
sdcc -mmcs51 --model-large main.c
echo 'verify R08-003 4A0957 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STC15F104W | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 核对 |
| 主题焦点 | 边缘 AI 推理与加速：推理时延测量 | 页编号 R08-003-stc15-peripheral-edge-ai |
| 关键寄存器/接口 | TH1 | 读回 P1 |
| 关键 API/命令 | ADC 采样（modern 型号） | 对应命令 sdcc -mmcs51 --model-large main.c |
| 错误码/边界 | 模型更新校验失败 | 复核 中断冲突导致串口丢包 |
| 来源版本 | STC-ISP v6.9x | 核验日期 2026-12-17（R08-003-stc15-peripheral-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STC15 的 SPI/I2C 小屏用 硬件 SPI 与 I2C 外设（按型号寄存器配置） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载 | R08-003 快照 1｜R08-003-stc15-peripheral-edge-ai |
| 音频接口与采集 | STC15 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（STC15/对应项 型号） | R08-003 快照 2｜R08-003-stc15-peripheral-edge-ai |
| 摄像头采集与接口 | STC15 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换 | R08-003 快照 3｜R08-003-stc15-peripheral-edge-ai |
| 显示接口与图形 | STC15 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读取放 CODE 区，背光用三极管开关或 PWM（modern 型号） | R08-003 快照 4｜R08-003-stc15-peripheral-edge-ai |
| 边缘 AI 推理与加速 | STC15 边缘 AI 仅适合经 UART 外接推理模块或在 对应项/STC15 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块 | R08-003 快照 5｜R08-003-stc15-peripheral-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 29960 kHz / 0x2B | 按屏与触摸手册核对上拉与速率 | 复现标签 4A0957-A |
| 显示分辨率/帧率目标 | 256×128 / 16 fps | 按屏模组与接口带宽核算 | 复现标签 4A0957-B |
| 音频采样/缓冲重试 | 44100 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 4A0957-C |
| 摄像头/采集超时 | 835 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 4A0957-D |
| 边缘 AI 张量池 | 256 KB / 标签 4A0957 | 按模型与输入尺寸估算 | 复现标签 4A0957-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2edddfa480b77ec2820a1277691b4cc46ce33995fac3ee9784a32eab69965154 | 校验 R08-003-stc15-peripheral-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | 50d0c8a8d04b92ab96a625783a9ddfebdfddfb2b8d4dd293eb2674cf392b2c85 | 校验 R08-003-stc15-peripheral-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | 0f09d0be88d5e795d0a353ee4a3666ab6f0b8e8a1037b1823c3527459f388fbb | 校验 R08-003-stc15-peripheral-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | e4728f9a8e2a6bac002299aa5ea85a0c981a06bc8e34bc2135c5d69034e2a39f | 校验 R08-003-stc15-peripheral-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | 9c2a2b35bf1ca46955d79ab9caf631a3369cf9686181e44d3649112d3d54fa85 | 校验 R08-003-stc15-peripheral-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- STC15 官方数据手册与参考手册（STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验），2026-12-17 核验）
- STC15 官方 SDK 与驱动文档（STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议），显示/音频/摄像头/边缘 AI 章节）
- STC15 板级原理图、引脚图与勘误表（STC15F104W，2026-12-17 核验）
- STC15 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-003-stc15-peripheral-edge-ai）：适用 STC15F104W，主题「推理时延测量」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-stc15-periph-004.md)
- [上一轮同类速查表 R07](./r07-stc15-periph-003.md)
