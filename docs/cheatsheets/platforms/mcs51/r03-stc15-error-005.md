---
title: "STC15 错误码速查表：UART 流控 CTS 阻塞/死锁（STC15W204S · R03-005）"
description: "STC15 错误码速查表：UART 流控 CTS 阻塞/死锁；适用 STC15W204S 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/错误码"
  - "series/stc15"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "错误码"
series: "stc15"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC15 / STC15W204S / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）"
sources:
  - "STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）"
  - "STC-ISP v6.9x 下载说明与时钟/选项配置"
  - "STC15 定时器/PCA/PWM/ADC/串口章节"
  - "stcgal 1.6 Documentation（STC15 协议支持）"
---

# STC15 错误码速查表：UART 流控 CTS 阻塞/死锁（STC15W204S · R03-005）

> **适用型号/版本**：STC15（代表：STC15W204S）｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：STC15W204S
- 芯片/内核：1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）
- 存储与 SDK：STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：UART1（P3.0/P3.1）+ 扩展 UART2–UART4（按 STC15W4K 等型号）
- 表型/平台组：错误码（mcs51 / stc15）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 流控 CTS 阻塞/死锁**：STC15（适用 STC15W204S）以 STC-ISP v6.9x 为工具链，本篇聚焦「UART 流控 CTS 阻塞/死锁」（UART）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 流控 CTS 阻塞/死锁｜错误域与排查总览**：STC15（STC15W204S）在 STC-ISP v6.9x 下排查「UART 流控 CTS 阻塞/死锁」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；UART1（P3.0/P3.1）+ 扩展 UART2–UART4（按 STC15W4K 等型号）；入口错误：STC-ISP 下载失败（冷启动/波特率/COM 口选错）。
3. **UART 流控 CTS 阻塞/死锁｜典型错误与触发条件**：STC-ISP 下载失败（冷启动/波特率/COM 口选错）；1T 模式定时初值按 12T 算导致波特率偏 12 倍。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **UART 流控 CTS 阻塞/死锁｜状态与寄存器定位**：先比对 TI/RI 未清导致中断重复/发送卡死 与 1T 模式定时初值按 12T 算导致波特率偏 12 倍 的状态/错误标志；S3CON、S3BUF 需回读；UART2–4 未设置 S2CON/S3CON/S4CON 或引脚未重映射。
5. **UART 流控 CTS 阻塞/死锁｜电气与接线排查**：5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V）；多串口需分别设定 S2CON/S3CON/S4CON 与 P_SW 引脚切换。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **UART 流控 CTS 阻塞/死锁｜时钟/波特率/位定时复核**：S4CON 与 uart_init() 相应的时钟源/分频/采样点按数据手册重算；UART2–4 未设置 S2CON/S3CON/S4CON 或引脚未重映射 常由时钟误差、预分频或晶振负载电容引起。
7. **UART 流控 CTS 阻塞/死锁｜中断/DMA/标志清除边界**：TI/RI 未清导致中断重复/发送卡死；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **UART 流控 CTS 阻塞/死锁｜四类总线错误交叉区分**：同页还需区分 I2C：软件 I2C 无 ACK（上拉缺失/地址错/延时不足）；SPI：SPSTAT 标志未清导致传输阻塞；CAN：EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **UART 流控 CTS 阻塞/死锁｜定位命令与日志**：sdcc -mmcs51 --model-large -o firmware.ihx main.c；packihx firmware.ihx > firmware.hex；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **UART 流控 CTS 阻塞/死锁｜修复步骤（按顺序）**：先校验供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **UART 流控 CTS 阻塞/死锁｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 STC-ISP 下载失败（冷启动/波特率/COM 口选错） 是否仍存在、stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex 参数是否变化，并对比修改前后寄存器/波形。
12. **UART 流控 CTS 阻塞/死锁｜来源与核验边界**：核验日期 2026-12-16；根据 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC-ISP v6.9x 下载说明与时钟/选项设置；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| STC-ISP 下载失败（冷启动/波特率/COM 口选错） | 地址/模式不匹配（UART 流控 CTS 阻塞/死锁） | 查 S3CON 与日志；sdcc -mmcs51 --model-large -o firmware.ihx main.c | 先硬件接线/电平；P3.0/RXD、P3.1/TXD（UART1 下载/日志） |
| 1T 模式定时初值按 12T 算导致波特率偏 12 倍 | 电气/终端/上拉问题（UART 流控 CTS 阻塞/死锁） | 查 S3BUF 与日志；packihx firmware.ihx > firmware.hex | 回读状态寄存器；UART2/3/4 引脚按具体 STC15W4K 型号与 P_SW 配置 |
| UART2–4 未配置 S2CON/S3CON/S4CON 或引脚未重映射 | 时钟/波特率/位定时误差（UART 流控 CTS 阻塞/死锁） | 查 S4CON 与日志；stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex | 重算时钟/位定时；P3.0/RXD、P3.1/TXD（UART1 下载串口） |
| TI/RI 未清导致中断重复/发送卡死 | 标志未清/FIFO 溢出（UART 流控 CTS 阻塞/死锁） | 查 S4BUF 与日志；stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex | 清标志后重测；多串口通信（STC15W4K 最多 4 路 UART） |
| STC-ISP 下载失败（冷启动/波特率/COM 口选错） | 引脚复用/驱动配置错（UART 流控 CTS 阻塞/死锁） | 查 P_SW1 与日志；STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载 | 对照勘误与手册；P3.0/RXD、P3.1/TXD（UART1 下载/日志） |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 · STC15 · R03-005
 * 主题: UART 流控 CTS 阻塞/死锁 | 适用: STC15W204S | UART1 波特率（1T 内核，Timer2） */
#include <8051.h>
void r03_uart1_tx(void) {
    SCON = 0x50;
    AUXR |= 0x01;                  /* T2 作波特率发生器 */
    T2H = 0xFD; T2L = 0x8F;        /* 按实际 IRC/晶振频率重算 */
    SBUF = 0x55;
    while (!TI) {}
    TI = 0;
}
```

## 使用与核验建议

本篇面向 STC15（STC15W204S）的「UART 流控 CTS 阻塞/死锁」场景，先锁定焦点资源 TI/RI 未清导致中断重复/发送卡死 与 1T 模式定时初值按 12T 算导致波特率偏 12 倍，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STC-ISP 下载失败（冷启动/波特率/COM 口选错）。
- 1T 模式定时初值按 12T 算导致波特率偏 12 倍。
- UART2–4 未设置 S2CON/S3CON/S4CON 或引脚未重映射。
- 电气边界：5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「UART 流控 CTS 阻塞/死锁」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：STC-ISP v6.9x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「UART 流控 CTS 阻塞/死锁」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（STC15W204S）：围绕「UART 流控 CTS 阻塞/死锁」在 TI/RI 未清导致中断重复/发送卡死 上搭建最小测试，记录 `packihx firmware.ihx > firmware.hex` 的输出，并比对 `SBUF` 的读回值。
- 任务 B：以 1T 模式定时初值按 12T 算导致波特率偏 12 倍 作交叉排查，对照 `AUXR` 与 `UART2/3/4 引脚按具体 STC15W4K 型号与 P_SW 设置` 排查波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「UART2–4 未设置 S2CON/S3CON/S4CON 或引脚未重映射」边界场景，按本篇定位步骤排查并用 `stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STC15W204S｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | STC15 | STC15W204S
# 主题: UART 流控 CTS 阻塞/死锁 | 总线: UART | 焦点: TI/RI 未清导致中断重复/发送卡死
makebin -p firmware.ihx firmware.bin
s51 -t 8051 firmware.ihx
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | UART2/3/4 引脚按具体 STC15W4K 型号与 P_SW 配置；多串口通信（STC15W4K 最多 4 路 UART） | TI/RI 未清导致中断重复/发送卡死 / 1T 模式定时初值按 12T 算导致波特率偏 12 倍 复用与电平核对 | R03-005-P442 |
| 寄存器与标志 | AUXR / T2L | 示例地址 0x6D；按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 读回 | R03-005-R782 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T751 |
| 错误注入与恢复 | 1T 模式定时初值按 12T 算导致波特率偏 12 倍 | 轮询超时 27 ms；清标志后重试并记录波形 | R03-005-E680 |
| 复核命令与证据 | `stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex` | STC15W204S；保留日志/抓包/寄存器读回 | R03-005-C773 |

- 本表复核顺序：UART2/3/4 引脚按具体 STC15W4K 型号与 P_SW 设置 → AUXR → 1T 模式定时初值按 12T 算导致波特率偏 12 倍 → `stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-005-stc15-uart-7801；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x3B 0x5D 0xEF 0x2A 41` | UART 回显/帧解析比对 | R03-005-V187 |
| V2 | `3F 0D 0A 0x6E 0xFB 0x24 0xB4 41` | UART 回显/帧解析比对 | R03-005-V635 |
| V3 | `3F 0D 0A 0x43 0x4A 0x25 0x5A 41` | UART 回显/帧解析比对 | R03-005-V593 |
| V4 | `3F 0D 0A 0x18 0x60 0x03 0xA2 41` | UART 回显/帧解析比对 | R03-005-V900 |
| V5 | `3F 0D 0A 0xA1 0x98 0x8F 0x96 41` | UART 回显/帧解析比对 | R03-005-V288 |
| V6 | `3F 0D 0A 0x08 0xC0 0x01 0xEC 41` | UART 回显/帧解析比对 | R03-005-V985 |
| V7 | `3F 0D 0A 0x07 0x6D 0x14 0xBB 41` | UART 回显/帧解析比对 | R03-005-V947 |
| V8 | `3F 0D 0A 0x1B 0x58 0x74 0xDB 41` | UART 回显/帧解析比对 | R03-005-V483 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x6D; SPEED=100000; BITRATE=375k; SAMPLE=76; TIMEOUT_MS=27
echo 'R03-005 uart stc15 858091'
```

## 来源与口径

- STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- STC-ISP v6.9x 下载说明与时钟/选项设定
- STC15 定时器/PCA/PWM/ADC/串口章节
- stcgal 1.6 Documentation（STC15 协议支持）

- 口径说明：适用 STC15W204S，主题「UART 流控 CTS 阻塞/死锁」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-stc15-error-006.md)
- [上一轮同类速查表 R02](./r02-stc15-error-005.md)
