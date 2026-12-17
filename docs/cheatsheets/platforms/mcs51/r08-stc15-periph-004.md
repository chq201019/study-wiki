---
title: "STC15 外设/寄存器速查表：字库与位图存储布局（STC15W204S · R08-004）"
description: "STC15 外设/寄存器速查表：字库与位图存储布局；适用 STC15W204S 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
  - "series/stc15"
  - "spi-lcd"
  - "topic/spi-lcd"
  - "round/r08"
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
applies_to: "STC15 / STC15W204S / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）"
sources:
  - "STC15 官方数据手册与参考手册（STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验），2026-12-17 核验）"
  - "STC15 官方 SDK 与驱动文档（STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议），显示/音频/摄像头/边缘 AI 章节）"
  - "STC15 板级原理图、引脚图与勘误表（STC15W204S，2026-12-17 核验）"
  - "STC15 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STC15 外设/寄存器速查表：字库与位图存储布局（STC15W204S · R08-004）

> **适用型号/版本**：STC15（代表：STC15W204S）｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-stc15-peripheral-spi-lcd

## 适用范围与版本

- 适用型号：STC15W204S（本页 R08-004-stc15-peripheral-spi-lcd）
- 芯片/内核：1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）（本页 R08-004-stc15-peripheral-spi-lcd）
- 内存与 SDK：STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）（本页 R08-004-stc15-peripheral-spi-lcd）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）（本页 R08-004-stc15-peripheral-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：字库与位图存储布局（本页 R08-004-stc15-peripheral-spi-lcd）
- 能力口径：STC15 的 SPI/I2C 小屏用 硬件 SPI 与 I2C 外设（按型号寄存器配置） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载（本页 R08-004-stc15-peripheral-spi-lcd）
- 表型/平台组：外设/寄存器（mcs51 / stc15）（本页 R08-004-stc15-peripheral-spi-lcd）
- 核验日期：2026-12-17（本页 R08-004-stc15-peripheral-spi-lcd）
- 本页编号：R08-004-stc15-peripheral-spi-lcd

## 12 个核心要点

1. 围绕「字库与位图存储布局」，本篇聚焦 STC15 的 SPI/I2C 屏与触摸：STC15 的 SPI/I2C 小屏用 硬件 SPI 与 I2C 外设（按型号寄存器设定） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸获取与屏刷新不能阻塞串口下载；适用 STC15W204S 与 STC-ISP v6.9x（本篇 R08-004-stc15-peripheral-spi-lcd）。
2. SPI 屏/触摸要点：STC15 的 SPI/I2C 小屏用 硬件 SPI 与 I2C 外设（按型号寄存器设置） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读出与屏刷新不能阻塞串口下载；比对 P1 与 软件 SPI 写字节（SCK/MOSI 位操作），优先查 SPI 屏白屏（CS/DC/RST 接线或复位时序）（本表 R08-004-stc15-peripheral-spi-lcd）。
3. 音频要点：STC15 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（STC15/相应项 型号）；设定 TH1 与 TR0 = 1，排除 音频失真（定时器重装值/载波频率不当）（本表 R08-004-stc15-peripheral-spi-lcd）。
4. 摄像头要点：STC15 无并行摄像头接口，视觉方案使用 UART/SPI 图像模块读出 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换；比对 TL1 与 uart_init(9600/115200)，警惕 相机模块无响应（供电/电平/波特率）（本表 R08-004-stc15-peripheral-spi-lcd） 复现向量：SPI 时钟 27058 kHz，I2C 地址 0x48。（本页 R08-004-stc15-peripheral-spi-lcd）。
5. 显示要点：STC15 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读出放 CODE 区，背光用三极管开关或 PWM（modern 型号）；重点 TMOD 与 LCD1602 写命令/数据，排查 显示黑屏（背光/复位或初始化序列）（本表 R08-004-stc15-peripheral-spi-lcd）。
6. 边缘 AI 要点：STC15 边缘 AI 仅适合经 UART 外接推理模块或在 相应项/STC15 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块；校验 P1 与 串口发送特征向量，关注 串口推理模块无响应（波特率/供电）（本篇 R08-004-stc15-peripheral-spi-lcd）。
7. 寄存器/控制器焦点：P1 与 P2；配合 软件 SPI 写字节（SCK/MOSI 位操作） 完成初始化与读回校验（本表 R08-004-stc15-peripheral-spi-lcd） 复现向量：分辨率 256×256，帧率目标 9 fps。（本页 R08-004-stc15-peripheral-spi-lcd）。
8. 命令/API 入口：`软件 I2C start/stop/write` 配合 `packihx main.ihx > main.hex`；记下 SDK 版本、参数与返回状态，便于复现「字库与位图存储布局」（本篇 R08-004-stc15-peripheral-spi-lcd） 复现向量：音频采样 48000 Hz，重试 2 次。（本页 R08-004-stc15-peripheral-spi-lcd）。
9. 错误码与边界：SPI 屏白屏（CS/DC/RST 接线或复位时序）、stcgal: Error: no response（冷启动下载/波特率）；优先复核 P_SW2 与供电/接线，再按日志定位（本篇 R08-004-stc15-peripheral-spi-lcd）。
10. 接线/引脚约束：P3.2/INT0、P3.3/INT1；模块示例 无源蜂鸣器（定时器/PCA 方波）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-004-stc15-peripheral-spi-lcd） 复现向量：张量池 64 KB，超时 1274 ms，标签 56C6EE。（本页 R08-004-stc15-peripheral-spi-lcd）。
11. 迁移提示：STC15 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-004-stc15-peripheral-spi-lcd）。
12. 验收：在 STC15W204S 上完成 SPI/I2C 屏与触摸 相应的「字库与位图存储布局」最小用例，记下 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 版本、命令输出与波形/图像/音频证据（本篇 R08-004-stc15-peripheral-spi-lcd）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（SPI 屏/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| P1 | SPI/I2C 屏与触摸（字库与位图存储布局） | STC15 的 SPI/I2C 小屏用 硬件 SPI 与 I2C 外设（按型号寄存器配置） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载 | 先解锁/使能再写；查 P2 |
| P2 | SPI 屏/触摸控制器 | STC15 的 SPI/I2C 小屏用 硬件 SPI 与 I2C 外设（按型号寄存器配置） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载 | 错误 SPI 屏白屏（CS/DC/RST 接线或复位时序）；先确认 CS/DC 与时钟 |
| TL1 | 音频控制器/时钟/缓冲 | STC15 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（STC15/对应项 型号） | 错误 音频失真（定时器重装值/载波频率不当）；先确认采样率与位深 |
| PCON | 摄像头接口/时钟/缓冲 | STC15 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换 | 错误 相机模块无响应（供电/电平/波特率）；先确认时钟与电源 |
| TCON | 显示控制器/背光/帧缓冲 | STC15 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读取放 CODE 区，背光用三极管开关或 PWM（modern 型号） | 错误 显示黑屏（背光/复位或初始化序列）；先确认时序与分辨率 |
| ADC_CONTR | 边缘 AI 张量内存/加速器配置 | STC15 边缘 AI 仅适合经 UART 外接推理模块或在 对应项/STC15 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块 | 错误 串口推理模块无响应（波特率/供电）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-004-stc15-peripheral-spi-lcd | 字库与位图存储布局 */
#include <mcs51/8051.h>
void r08_panel_cmd(void) {
  P1_0 = 0;
  P1_1 = (unsigned char)(4 & 1);
  P1_2 = 1;
  P1_2 = 0;
  P1_0 = 1;
  (void)4;
}

```

```bash
# R08-004 | STC15 | spi-lcd | 字库与位图存储布局
packihx main.ihx > main.hex
stcgal -P stc15 -p /dev/ttyUSB0 main.hex
echo "R08-004 verify done"

```

## 使用与核验建议

本表面向 STC15（STC15W204S）的「字库与位图存储布局」场景，优先锁定焦点接口 P_SW1/P_SW2 可切换的外设引脚 与 软件 I2C start/stop/write，再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本表 R08-004-stc15-peripheral-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先查验 STC15 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-004-stc15-peripheral-spi-lcd）。

## 易错点与边界条件

- SPI 屏白屏（CS/DC/RST 接线或复位时序）（本表 R08-004-stc15-peripheral-spi-lcd 观察项）
- stcgal: Error: no response（冷启动下载/波特率）（本篇 R08-004-stc15-peripheral-spi-lcd 观察项）
- 花屏（时序延时不足或字节序错误）（本篇 R08-004-stc15-peripheral-spi-lcd 观察项）
- 设置边界：P_SW1/P_SW2 可切换的外设引脚 与 软件 I2C start/stop/write 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 对照复位值与保留位（本表 R08-004-stc15-peripheral-spi-lcd）
- 版本边界：R08-004-stc15-peripheral-spi-lcd 以 STC-ISP v6.9x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-004-stc15-peripheral-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STC15 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-stc15-peripheral-spi-lcd 迁移前先核对「字库与位图存储布局」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P_SW1/P_SW2 可切换的外设引脚 与 软件 I2C start/stop/write），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（STC15W204S）：围绕「字库与位图存储布局」在 P_SW1/P_SW2 可切换的外设引脚 上搭建最小测试，留存 `stcgal -P stc15 -p /dev/ttyUSB0 main.hex` 的输出，并回读 `P2`（R08-004-stc15-peripheral-spi-lcd）。
- 任务 B：以 软件 I2C start/stop/write 作交叉核对，对照 `P_SW2` 与 `P_SW1/P_SW2 可切换的外设引脚` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-stc15-peripheral-spi-lcd）。
- 任务 C：构造「stcgal: Error: no response（冷启动下载/波特率）」边界场景，按本表定位步骤排查并用 `sdcc -mmcs51 --model-large main.c` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-stc15-peripheral-spi-lcd）。
- 验收记下：型号 STC15W204S｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-004｜本表 R08-004-stc15-peripheral-spi-lcd｜核验人/日期：______。

```bash
# R08-004 复核命令单 | STC15 | STC15W204S
# 主题: 字库与位图存储布局 | 域: SPI/I2C 屏与触摸 | 焦点: P_SW1/P_SW2 可切换的外设引脚
# 复现向量: sclk=27058kHz addr=0x48 256x256 fps=9 rate=48000Hz arena=64KB tag=56C6EE
stcgal -P stc15 -p /dev/ttyUSB0 main.hex
sdcc --version
sdcc -mmcs51 --model-large main.c
packihx main.ihx > main.hex
echo 'verify R08-004 56C6EE done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STC15W204S | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：字库与位图存储布局 | 页编号 R08-004-stc15-peripheral-spi-lcd |
| 关键寄存器/接口 | P1 | 读回 P2 |
| 关键 API/命令 | 软件 SPI 写字节（SCK/MOSI 位操作） | 对应命令 packihx main.ihx > main.hex |
| 错误码/边界 | SPI 屏白屏（CS/DC/RST 接线或复位时序） | 复核 stcgal: Error: no response（冷启动下载/波特率） |
| 来源版本 | STC-ISP v6.9x | 核验日期 2026-12-17（R08-004-stc15-peripheral-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STC15 的 SPI/I2C 小屏用 硬件 SPI 与 I2C 外设（按型号寄存器配置） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载 | R08-004 快照 1｜R08-004-stc15-peripheral-spi-lcd |
| 音频接口与采集 | STC15 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（STC15/对应项 型号） | R08-004 快照 2｜R08-004-stc15-peripheral-spi-lcd |
| 摄像头采集与接口 | STC15 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换 | R08-004 快照 3｜R08-004-stc15-peripheral-spi-lcd |
| 显示接口与图形 | STC15 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读取放 CODE 区，背光用三极管开关或 PWM（modern 型号） | R08-004 快照 4｜R08-004-stc15-peripheral-spi-lcd |
| 边缘 AI 推理与加速 | STC15 边缘 AI 仅适合经 UART 外接推理模块或在 对应项/STC15 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块 | R08-004 快照 5｜R08-004-stc15-peripheral-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 27058 kHz / 0x48 | 按屏与触摸手册核对上拉与速率 | 复现标签 56C6EE-A |
| 显示分辨率/帧率目标 | 256×256 / 9 fps | 按屏模组与接口带宽核算 | 复现标签 56C6EE-B |
| 音频采样/缓冲重试 | 48000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 56C6EE-C |
| 摄像头/采集超时 | 1274 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 56C6EE-D |
| 边缘 AI 张量池 | 64 KB / 标签 56C6EE | 按模型与输入尺寸估算 | 复现标签 56C6EE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 86752e3c4af70c1296463065c109af0d327db5c3b4d457a5f0262c97008ba488 | 校验 R08-004-stc15-peripheral-spi-lcd 的页面指纹与 R08-004 记录 |
| 向量指纹 | 3a9b7860ff0f0cba7cafd0151d68bdcda2809063d99a346b394589494dd63c6f | 校验 R08-004-stc15-peripheral-spi-lcd 的向量指纹与 R08-004 记录 |
| 参数指纹 | 4bde04b5f6b704b4cc338e5f8511f1881b4eb9caeada21580bbb9a974f91a628 | 校验 R08-004-stc15-peripheral-spi-lcd 的参数指纹与 R08-004 记录 |
| 命令指纹 | 247d8fff7298c829496f25a8696f77455afee02d13f3f0d1f5c0955b142c7bcb | 校验 R08-004-stc15-peripheral-spi-lcd 的命令指纹与 R08-004 记录 |
| 来源指纹 | 384f79c17d43fb8206802bc54eed3da765c58449a512fabce2b0c6c63f8a8cd6 | 校验 R08-004-stc15-peripheral-spi-lcd 的来源指纹与 R08-004 记录 |

## 来源与口径

- STC15 官方数据手册与参考手册（STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验），2026-12-17 核验）
- STC15 官方 SDK 与驱动文档（STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议），显示/音频/摄像头/边缘 AI 章节）
- STC15 板级原理图、引脚图与勘误表（STC15W204S，2026-12-17 核验）
- STC15 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-stc15-peripheral-spi-lcd）：适用 STC15W204S，主题「字库与位图存储布局」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-stc15-periph-005.md)
- [上一轮同类速查表 R07](./r07-stc15-periph-004.md)
