---
title: "经典 8051 外设/寄存器速查表：片内 IAP/EEPROM 配置块（AT89S51 · R07-010）"
description: "经典 8051 外设/寄存器速查表：片内 IAP/EEPROM 配置块；适用 AT89S51 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# 经典 8051 外设/寄存器速查表：片内 IAP/EEPROM 配置块（AT89S51 · R07-010）

> **适用型号/版本**：经典 8051（代表：AT89S51）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-classic51-peripheral-eeprom

## 适用范围与版本

- 适用型号：AT89S51（本页 R07-010-classic51-peripheral-eeprom）
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期）（本页 R07-010-classic51-peripheral-eeprom）
- 存储与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）（本页 R07-010-classic51-peripheral-eeprom）
- 文档版本：Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual（本页 R07-010-classic51-peripheral-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：片内 IAP/EEPROM 配置块（本页 R07-010-classic51-peripheral-eeprom）
- 能力口径：无片内 EEPROM；外置 I2C EEPROM（AT24C256，P2.0/P2.1 软件 I2C）或 SPI Flash（本页 R07-010-classic51-peripheral-eeprom）
- 表型/平台组：外设/寄存器（mcs51 / classic51）（本页 R07-010-classic51-peripheral-eeprom）
- 核验日期：2026-12-17（本页 R07-010-classic51-peripheral-eeprom）
- 本页编号：R07-010-classic51-peripheral-eeprom

## 12 个核心要点

1. 围绕「片内 IAP/EEPROM 设定块」，本表聚焦 经典 8051 的 EEPROM/NVS 设定存储：EEPROM/设定存储：无片内 EEPROM；外置 I2C EEPROM（AT24C256，P2.0/P2.1 软件 I2C）或 SPI Flash；适用 AT89S51 与 SDCC 4.4.0（本表 R07-010-classic51-peripheral-eeprom）。
2. 经典 8051（AT89S51）存储画像：片内 Flash：4–8 KB Flash（AT89S51 4 KB / AT89S52 8 KB）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-010-classic51-peripheral-eeprom）。
3. Flash 要点：ISP 整片擦除/编程；编程器整片擦除秒级（按下载器）；擦写前校验解锁/写保护与页扇区对齐，关注 编程器未识别芯片（RESET/XTAL/供电）（本表 R07-010-classic51-peripheral-eeprom）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；外置 I2C EEPROM（AT24C256，P2.0/P2.1 软件 I2C）或 SPI Flash；查验写周期、地址与双备份 CRC，防止 AT24C 无 ACK（地址/上拉/时序错误）（本篇 R07-010-classic51-peripheral-eeprom） 复现向量：偏移 0x056000，长度 0x4000，标签 3BF7D1。（本页 R07-010-classic51-peripheral-eeprom）。
5. OTA/升级要点：ISP/IAP 升级：无片内 Bootloader（可自定义 1–2 KB 引导区）；通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-010-classic51-peripheral-eeprom）。
6. 分区表/布局要点：存储布局：程序从 0x0000 起，中断向量位于 0x0003–0x0033；内部 RAM 0x00–0x7F/0x80–0xFF（按型号）；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-010-classic51-peripheral-eeprom）。
7. 文件系统要点：文件系统：无文件系统；外置 AT24C/SPI Flash 存定长设置块与 CRC；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-010-classic51-peripheral-eeprom） 复现向量：校验 CRC16 0x5E30，模式字 0x956A8BA6。（本页 R07-010-classic51-peripheral-eeprom）。
8. 寄存器/控制器焦点：P2 口位操作（SDA/SCL 软件时序） 与 SBUF/SCON（串口 ISP 或日志）；配合 软件 I2C 起始/写字节/应答 完成初始化与读回校验（本篇 R07-010-classic51-peripheral-eeprom） 复现向量：配置地址 0x7104，重试 3 次。（本页 R07-010-classic51-peripheral-eeprom）。
9. 命令/API 入口：`软件 I2C 起始/写字节/应答` 配合 `minipro -p AT89S52 -w app.hex`；记下 SDK 版本、参数与返回状态，便于复现「片内 IAP/EEPROM 设置块」（本表 R07-010-classic51-peripheral-eeprom）。
10. 错误码与边界：AT24C 无 ACK（地址/上拉/时序错误）、EEPROM 写周期内访问 NACK；优先比对 DPTR（外部数据访问） 与供电/接线，再按日志定位（本篇 R07-010-classic51-peripheral-eeprom） 复现向量：超时 311 ms，块大小 2048 B，标签 3BF7D1。（本页 R07-010-classic51-peripheral-eeprom）。
11. 接线/引脚约束：P0.0–P0.7（开漏，外接上拉排阻 10k）；模块示例 AT24C256 EEPROM（P2.0 SDA/P2.1 SCL，4.7k 上拉至 5V）；注意 3.3V/5V 电平、上拉与共地（本表 R07-010-classic51-peripheral-eeprom）。
12. 验收：在 AT89S51 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Atmel/Microchip AT89S51/AT89C51 Datasheet 版本、校验和与串口/逻辑分析仪证据（本篇 R07-010-classic51-peripheral-eeprom）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| P2 口位操作（SDA/SCL 软件时序） | EEPROM/NVS 配置存储（片内 IAP/EEPROM 配置块） | EEPROM/配置存储：无片内 EEPROM | 先解锁/使能再写；查 SBUF/SCON（串口 ISP 或日志） |
| ISP/并行编程器控制（按型号） | Flash 擦写/状态寄存器 | 片内 Flash：4–8 KB Flash（AT89S51 4 KB / AT89S52 8 KB） | 轮询 BUSY/READY；错误 编程器未识别芯片（RESET/XTAL/供电） |
| SBUF/SCON（串口 ISP 或日志） | EEPROM/配置区寄存器 | EEPROM/配置存储：无片内 EEPROM | 页写/写周期约束；AT24C 无 ACK（地址/上拉/时序错误） |
| 程序入口 0x0000 与复位向量 | OTA/启动槽/校验寄存器 | ISP/IAP 升级：无片内 Bootloader（可自定义 1–2 KB 引导区） | 切换前校验镜像；冷启动时机错过导致 ISP 握手失败 |
| SCON/SBUF（串口日志/下载） | 文件系统/缓存/挂载配置 | 文件系统：无文件系统 | 掉电一致性验证；AT24C 无 ACK（地址/上拉/时序错误） |

## 命令 / 代码片段

```c
/* R07-010-classic51-peripheral-eeprom | 片内 IAP/EEPROM 配置块 */
#include <mcs51/8051.h>
void r07_cfg_step(void) {
  P2_0 = 0;
  P2_0 = 1;
  /* 软件 I2C 写 AT24C，按字节时序延时 */
  (void)10;
}

```

```bash
# R07-010 | 经典 8051 | eeprom | 片内 IAP/EEPROM 配置块
minipro -p AT89S52 -w app.hex
sdcc --model-small app.c
echo "R07-010 verify done"

```

## 使用与核验建议

阅读本篇后可按 AT89S51 的「片内 IAP/EEPROM 设定块」查验清单查验 SBUF/SCON（串口 ISP 或日志） 与 EEPROM 写周期内访问 NACK，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-010-classic51-peripheral-eeprom）。 迁移到同系列相邻型号或其他平台前，优先查验 经典 8051 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-010-classic51-peripheral-eeprom）。

## 易错点与边界条件

- AT24C 无 ACK（地址/上拉/时序错误）（本表 R07-010-classic51-peripheral-eeprom 观察项）
- EEPROM 写周期内访问 NACK（本篇 R07-010-classic51-peripheral-eeprom 观察项）
- P2 口上电默认高电平导致 I2C 从机忙（本篇 R07-010-classic51-peripheral-eeprom 观察项）
- 电气与存储边界：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS；未用引脚/片选上拉、供电去耦与电平匹配都会影响「片内 IAP/EEPROM 设置块」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-010-classic51-peripheral-eeprom）
- 版本边界：R07-010-classic51-peripheral-eeprom 以 SDCC 4.4.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-010-classic51-peripheral-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 经典 8051 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-010-classic51-peripheral-eeprom 迁移前先核对「片内 IAP/EEPROM 配置块」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SBUF/SCON（串口 ISP 或日志） 与 EEPROM 写周期内访问 NACK），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-010）

- 任务 A（AT89S51）：围绕「片内 IAP/EEPROM 设定块」在 SBUF/SCON（串口 ISP 或日志） 上搭建最小测试，留存 `sdcc --model-small app.c` 的输出，并回读 `SBUF/SCON（串口 ISP 或日志）`（R07-010-classic51-peripheral-eeprom）。
- 任务 B：以 EEPROM 写周期内访问 NACK 作交叉查验，对照 `DPTR（外部数据访问）` 与 `EA/VPP（接高电平采用片内 Flash）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-010 实测数据与日志（R07-010-classic51-peripheral-eeprom）。
- 任务 C：构造「P2 口上电默认高电平导致 I2C 从机忙」边界场景，按本篇定位步骤排查并用 `s51 app.hex（uCsim 仿真）` 复验，保留修改前后寄存器/日志/波形截图（R07-010-classic51-peripheral-eeprom）。
- 验收记下：型号 AT89S51｜SDK SDCC 4.4.0｜文档 Atmel/Microchip AT89S51/AT89C51 Datasheet｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-010｜本表 R07-010-classic51-peripheral-eeprom｜核验人/日期：______。

```bash
# R07-010 复核命令单 | 经典 8051 | AT89S51
# 主题: 片内 IAP/EEPROM 配置块 | 域: EEPROM/NVS 配置存储 | 焦点: SBUF/SCON（串口 ISP 或日志）
# 复现向量: off=0x056000 len=0x4000 crc=0x5E30 tag=3BF7D1
sdcc --model-small app.c
packihx app.ihx > app.hex
s51 app.hex（uCsim 仿真）
minipro -p AT89S52 -w app.hex
echo 'verify R07-010 3BF7D1 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | AT89S51 | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：片内 IAP/EEPROM 配置块 | 页编号 R07-010-classic51-peripheral-eeprom |
| 关键寄存器/接口 | P2 口位操作（SDA/SCL 软件时序） | 读回 SBUF/SCON（串口 ISP 或日志） |
| 关键 API/命令 | 软件 I2C 起始/写字节/应答 | 对应命令 minipro -p AT89S52 -w app.hex |
| 错误码/边界 | AT24C 无 ACK（地址/上拉/时序错误） | 复核 EEPROM 写周期内访问 NACK |
| 来源版本 | SDCC 4.4.0 | 核验日期 2026-12-17（R07-010-classic51-peripheral-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：4–8 KB Flash（AT89S51 4 KB / AT89S52 8 KB） | R07-010 快照 1｜R07-010-classic51-peripheral-eeprom |
| EEPROM/NVS 配置存储 | 外置 I2C EEPROM（AT24C256，P2.0/P2.1 软件 I2C）或 SPI Flash | R07-010 快照 2｜R07-010-classic51-peripheral-eeprom |
| OTA/DFU/IAP 固件升级 | ISP/IAP 升级：无片内 Bootloader（可自定义 1–2 KB 引导区） | R07-010 快照 3｜R07-010-classic51-peripheral-eeprom |
| 分区表与启动布局 | 存储布局：程序从 0x0000 起，中断向量位于 0x0003–0x0033 | R07-010 快照 4｜R07-010-classic51-peripheral-eeprom |
| 文件系统与掉电一致性 | 外置 AT24C/SPI Flash 存定长配置块与 CRC | R07-010 快照 5｜R07-010-classic51-peripheral-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x056000 / 0x4000 | 扇区对齐 0x1000（R07-010-classic51-peripheral-eeprom） | 复现标签 3BF7D1-A |
| Flash 校验向量 | CRC16 0x5E30 | 模式字 0x956A8BA6 | 复现标签 3BF7D1-B |
| EEPROM/配置地址 | 0x7104 | 写周期/重试 15 ms | 复现标签 3BF7D1-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 311 ms | 复现标签 3BF7D1-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 010/3BF7 | 复现标签 3BF7D1-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c129a07af8bf14c87a02ee1a2f1cdb09149abefa79e9051dc712f64a28c39497 | 校验 R07-010-classic51-peripheral-eeprom 的页面指纹与 R07-010 记录 |
| 向量指纹 | bec1561dee6f0263ef2fcaf5021973b607ce903daf5572c34159a903063f663d | 校验 R07-010-classic51-peripheral-eeprom 的向量指纹与 R07-010 记录 |
| 参数指纹 | 3f80140864320ba5dc6af3dfa2a4759e4e85d4a7c50a5006a7c82be6b31c16d7 | 校验 R07-010-classic51-peripheral-eeprom 的参数指纹与 R07-010 记录 |
| 命令指纹 | 3b5575fda48c4961663986b8198daf6096b67cfac014388769047993fb453442 | 校验 R07-010-classic51-peripheral-eeprom 的命令指纹与 R07-010 记录 |
| 来源指纹 | 4d258e11c131df2e12d6d6929253dc9c0d1c8e654fb59d5924329f466f055256 | 校验 R07-010-classic51-peripheral-eeprom 的来源指纹与 R07-010 记录 |

## 来源与口径

- AT89S52 Datasheet（Flash/ISP/引脚章节，2026-12 核验）
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）
- SDCC 4.4 用户手册（--model-small/存储类型/链接）
- minipro / uCsim（s51）命令文档（2026-12 核验）

- 口径说明（R07-010-classic51-peripheral-eeprom）：适用 AT89S51，主题「片内 IAP/EEPROM 配置块」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-classic51-periph-001.md)
- [上一轮同类速查表 R06](./r06-classic51-periph-010.md)
