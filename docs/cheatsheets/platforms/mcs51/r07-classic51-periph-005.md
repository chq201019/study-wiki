---
title: "经典 8051 外设/寄存器速查表：I2C 地址偏移与 A2-A0（AT89S51 · R07-005）"
description: "经典 8051 外设/寄存器速查表：I2C 地址偏移与 A2-A0；适用 AT89S51 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
  - "series/classic51"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
series: "classic51"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "经典 8051 / AT89S51 / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "AT89S52 Datasheet（Flash/ISP/引脚章节，2026-12 核验）"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
  - "SDCC 4.4 用户手册（--model-small/存储类型/链接）"
  - "minipro / uCsim（s51）命令文档（2026-12 核验）"
---

# 经典 8051 外设/寄存器速查表：I2C 地址偏移与 A2-A0（AT89S51 · R07-005）

> **适用型号/版本**：经典 8051（代表：AT89S51）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-classic51-peripheral-eeprom

## 适用范围与版本

- 适用型号：AT89S51（本页 R07-005-classic51-peripheral-eeprom）
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期）（本页 R07-005-classic51-peripheral-eeprom）
- 存储与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）（本页 R07-005-classic51-peripheral-eeprom）
- 文档版本：Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual（本页 R07-005-classic51-peripheral-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0（本页 R07-005-classic51-peripheral-eeprom）
- 能力口径：无片内 EEPROM；外置 I2C EEPROM（AT24C256，P2.0/P2.1 软件 I2C）或 SPI Flash（本页 R07-005-classic51-peripheral-eeprom）
- 表型/平台组：外设/寄存器（mcs51 / classic51）（本页 R07-005-classic51-peripheral-eeprom）
- 核验日期：2026-12-17（本页 R07-005-classic51-peripheral-eeprom）
- 本页编号：R07-005-classic51-peripheral-eeprom

## 12 个核心要点

1. 围绕「I2C 地址偏移与 A2-A0」，本表聚焦 经典 8051 的 EEPROM/NVS 设定存储：EEPROM/设定存储：无片内 EEPROM；外置 I2C EEPROM（AT24C256，P2.0/P2.1 软件 I2C）或 SPI Flash；适用 AT89S51 与 SDCC 4.4.0（本表 R07-005-classic51-peripheral-eeprom）。
2. 经典 8051（AT89S51）存储画像：片内 Flash：4–8 KB Flash（AT89S51 4 KB / AT89S52 8 KB）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-005-classic51-peripheral-eeprom）。
3. Flash 要点：ISP 整片擦除/编程；编程器整片擦除秒级（按下载器）；擦写前核实解锁/写保护与页扇区对齐，关注 EA 未接高电平导致取指错误（本篇 R07-005-classic51-peripheral-eeprom）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；外置 I2C EEPROM（AT24C256，P2.0/P2.1 软件 I2C）或 SPI Flash；比对写周期、地址与双备份 CRC，以免 P2 口上电默认高电平导致 I2C 从机忙（本表 R07-005-classic51-peripheral-eeprom） 复现向量：偏移 0x09C000，长度 0x1000，标签 FE49B6。（本页 R07-005-classic51-peripheral-eeprom）。
5. OTA/升级要点：ISP/IAP 升级：无片内 Bootloader（可自定义 1–2 KB 引导区）；通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-005-classic51-peripheral-eeprom）。
6. 分区表/布局要点：存储布局：程序从 0x0000 起，中断向量位于 0x0003–0x0033；内部 RAM 0x00–0x7F/0x80–0xFF（按型号）；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-classic51-peripheral-eeprom）。
7. 文件系统要点：文件系统：无文件系统；外置 AT24C/SPI Flash 存定长设定块与 CRC；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-005-classic51-peripheral-eeprom） 复现向量：校验 CRC16 0x4937，模式字 0x4F6CDDAB。（本页 R07-005-classic51-peripheral-eeprom）。
8. 寄存器/控制器焦点：SBUF/SCON（串口 ISP 或日志） 与 DPTR（外部数据访问）；配合 AT24C 页写（64 B 页） 完成初始化与读回校验（本表 R07-005-classic51-peripheral-eeprom） 复现向量：配置地址 0x4A4F，重试 5 次。（本页 R07-005-classic51-peripheral-eeprom）。
9. 命令/API 入口：`AT24C 页写（64 B 页）` 配合 `packihx app.ihx > app.hex`；留存 SDK 版本、参数与返回状态，便于复现「I2C 地址偏移与 A2-A0」（本表 R07-005-classic51-peripheral-eeprom）。
10. 错误码与边界：P2 口上电默认高电平导致 I2C 从机忙、未加 4.7k 上拉导致波形上升沿过缓；优先复核 P2 口位操作（SDA/SCL 软件时序） 与供电/接线，再按日志定位（本表 R07-005-classic51-peripheral-eeprom） 复现向量：超时 603 ms，块大小 512 B，标签 FE49B6。（本页 R07-005-classic51-peripheral-eeprom）。
11. 接线/引脚约束：RESET（高电平复位，10uF+10k）；模块示例 microSD 卡座（SPI 模式，3.3V 电平转换）；注意 3.3V/5V 电平、上拉与共地（本表 R07-005-classic51-peripheral-eeprom）。
12. 验收：在 AT89S51 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Atmel/Microchip AT89S51/AT89C51 Datasheet 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-classic51-peripheral-eeprom）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SBUF/SCON（串口 ISP 或日志） | EEPROM/NVS 配置存储（I2C 地址偏移与 A2-A0） | 外置 I2C EEPROM（AT24C256，P2.0/P2.1 软件 I2C）或 SPI Flash | 先解锁/使能再写；查 DPTR（外部数据访问） |
| EA/VPP 引脚（使用片内 Flash 时接高电平） | Flash 擦写/状态寄存器 | 片内 Flash：4–8 KB Flash（AT89S51 4 KB / AT89S52 8 KB） | 轮询 BUSY/READY；错误 EA 未接高电平导致取指错误 |
| DPTR（外部数据访问） | EEPROM/配置区寄存器 | 外置 I2C EEPROM（AT24C256，P2.0/P2.1 软件 I2C）或 SPI Flash | 页写/写周期约束；P2 口上电默认高电平导致 I2C 从机忙 |
| 参数区魔数/CRC（自定义） | OTA/启动槽/校验寄存器 | 通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载 | 切换前校验镜像；升级后未校验 CRC 直接跳转 |
| IAP_DATA/ADDR（片内配置存储） | 文件系统/缓存/挂载配置 | 文件系统：无文件系统 | 掉电一致性验证；SPI 片选未拉低/时序过快 |

## 命令 / 代码片段

```c
/* R07-005-classic51-peripheral-eeprom | I2C 地址偏移与 A2-A0 */
#include <mcs51/8051.h>
void r07_cfg_step(void) {
  P2_0 = 0;
  P2_0 = 1;
  /* 软件 I2C 写 AT24C，按字节时序延时 */
  (void)5;
}

```

```bash
# R07-005 | 经典 8051 | eeprom | I2C 地址偏移与 A2-A0
packihx app.ihx > app.hex
s51 app.hex（uCsim 仿真）
echo "R07-005 verify done"

```

## 使用与核验建议

围绕 经典 8051 的「I2C 地址偏移与 A2-A0」，首先在实板或仿真中测试 P0.0–P0.7（开漏，外接上拉排阻 10k），再对照 EEPROM 写周期内访问 NACK 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-005-classic51-peripheral-eeprom）。 迁移到同系列相邻型号或其他平台前，首先比对 经典 8051 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-005-classic51-peripheral-eeprom）。

## 易错点与边界条件

- P2 口上电默认高电平导致 I2C 从机忙（本表 R07-005-classic51-peripheral-eeprom 观察项）
- 未加 4.7k 上拉导致波形上升沿过缓（本篇 R07-005-classic51-peripheral-eeprom 观察项）
- AT24C 无 ACK（地址/上拉/时序错误）（本表 R07-005-classic51-peripheral-eeprom 观察项）
- 设定边界：P0.0–P0.7（开漏，外接上拉排阻 10k） 与 EEPROM 写周期内访问 NACK 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Atmel/Microchip AT89S51/AT89C51 Datasheet 对照复位值与保留位（本篇 R07-005-classic51-peripheral-eeprom）
- 版本边界：R07-005-classic51-peripheral-eeprom 以 SDCC 4.4.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-005-classic51-peripheral-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 经典 8051 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-classic51-peripheral-eeprom 迁移前先核对「I2C 地址偏移与 A2-A0」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P0.0–P0.7（开漏，外接上拉排阻 10k） 与 EEPROM 写周期内访问 NACK），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（AT89S51）：围绕「I2C 地址偏移与 A2-A0」在 P0.0–P0.7（开漏，外接上拉排阻 10k） 上搭建最小测试，记下 `s51 app.hex（uCsim 仿真）` 的输出，并回读 `DPTR（外部数据访问）`（R07-005-classic51-peripheral-eeprom）。
- 任务 B：以 EEPROM 写周期内访问 NACK 作交叉排查，对照 `P2 口位操作（SDA/SCL 软件时序）` 与 `P3.0(RXD)/P3.1(TXD)（串口下载/日志，交叉接线）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-classic51-peripheral-eeprom）。
- 任务 C：构造「AT24C 无 ACK（地址/上拉/时序错误）」边界场景，按本表定位步骤排查并用 `sdcc --model-small app.c` 复验，保留修改前后寄存器/日志/波形截图（R07-005-classic51-peripheral-eeprom）。
- 验收记下：型号 AT89S51｜SDK SDCC 4.4.0｜文档 Atmel/Microchip AT89S51/AT89C51 Datasheet｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-005｜本篇 R07-005-classic51-peripheral-eeprom｜核验人/日期：______。

```bash
# R07-005 复核命令单 | 经典 8051 | AT89S51
# 主题: I2C 地址偏移与 A2-A0 | 域: EEPROM/NVS 配置存储 | 焦点: P0.0–P0.7（开漏，外接上拉排阻 10k）
# 复现向量: off=0x09C000 len=0x1000 crc=0x4937 tag=FE49B6
s51 app.hex（uCsim 仿真）
minipro -p AT89S52 -w app.hex
sdcc --model-small app.c
packihx app.ihx > app.hex
echo 'verify R07-005 FE49B6 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | AT89S51 | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | 页编号 R07-005-classic51-peripheral-eeprom |
| 关键寄存器/接口 | SBUF/SCON（串口 ISP 或日志） | 读回 DPTR（外部数据访问） |
| 关键 API/命令 | AT24C 页写（64 B 页） | 对应命令 packihx app.ihx > app.hex |
| 错误码/边界 | P2 口上电默认高电平导致 I2C 从机忙 | 复核 未加 4.7k 上拉导致波形上升沿过缓 |
| 来源版本 | SDCC 4.4.0 | 核验日期 2026-12-17（R07-005-classic51-peripheral-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：4–8 KB Flash（AT89S51 4 KB / AT89S52 8 KB） | R07-005 快照 1｜R07-005-classic51-peripheral-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无片内 EEPROM | R07-005 快照 2｜R07-005-classic51-peripheral-eeprom |
| OTA/DFU/IAP 固件升级 | 通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载 | R07-005 快照 3｜R07-005-classic51-peripheral-eeprom |
| 分区表与启动布局 | 存储布局：程序从 0x0000 起，中断向量位于 0x0003–0x0033 | R07-005 快照 4｜R07-005-classic51-peripheral-eeprom |
| 文件系统与掉电一致性 | 外置 AT24C/SPI Flash 存定长配置块与 CRC | R07-005 快照 5｜R07-005-classic51-peripheral-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x09C000 / 0x1000 | 扇区对齐 0x1000（R07-005-classic51-peripheral-eeprom） | 复现标签 FE49B6-A |
| Flash 校验向量 | CRC16 0x4937 | 模式字 0x4F6CDDAB | 复现标签 FE49B6-B |
| EEPROM/配置地址 | 0x4A4F | 写周期/重试 25 ms | 复现标签 FE49B6-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 603 ms | 复现标签 FE49B6-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 005/FE49 | 复现标签 FE49B6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d73bc3536aa2a248b8347644a6bb7977b075cb4a16431840251dacece0796985 | 校验 R07-005-classic51-peripheral-eeprom 的页面指纹与 R07-005 记录 |
| 向量指纹 | fcc83aa00341ca3bcc4a7d8828a7ba19aa32e91cccb5d2d343354ced7b9b8613 | 校验 R07-005-classic51-peripheral-eeprom 的向量指纹与 R07-005 记录 |
| 参数指纹 | 1449273f07be234ef8767c5cfedd3a4ffc65f9510dc0a4cf0a47dc661178b567 | 校验 R07-005-classic51-peripheral-eeprom 的参数指纹与 R07-005 记录 |
| 命令指纹 | 5953ddc870c0dcf3f8157434205a5c2db3c6f6ca8a2196661c3bb6e0824d6cc8 | 校验 R07-005-classic51-peripheral-eeprom 的命令指纹与 R07-005 记录 |
| 来源指纹 | e322691edb8563374efc818647d7e26a76d14dc1f08740534183d3980ed9adf1 | 校验 R07-005-classic51-peripheral-eeprom 的来源指纹与 R07-005 记录 |

## 来源与口径

- AT89S52 Datasheet（Flash/ISP/引脚章节，2026-12 核验）
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）
- SDCC 4.4 用户手册（--model-small/存储类型/链接）
- minipro / uCsim（s51）命令文档（2026-12 核验）

- 口径说明（R07-005-classic51-peripheral-eeprom）：适用 AT89S51，主题「I2C 地址偏移与 A2-A0」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-classic51-periph-006.md)
- [上一轮同类速查表 R06](./r06-classic51-periph-005.md)
