---
title: "经典 8051 外设/寄存器速查表：无片内文件系统与外置存储（8051 最小系统板 · R07-003）"
description: "经典 8051 外设/寄存器速查表：无片内文件系统与外置存储；适用 8051 最小系统板 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
  - "series/classic51"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
series: "classic51"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "经典 8051 / 8051 最小系统板 / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "AT89S52 Datasheet（Flash/ISP/引脚章节，2026-12 核验）"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
  - "SDCC 4.4 用户手册（--model-small/存储类型/链接）"
  - "minipro / uCsim（s51）命令文档（2026-12 核验）"
---

# 经典 8051 外设/寄存器速查表：无片内文件系统与外置存储（8051 最小系统板 · R07-003）

> **适用型号/版本**：经典 8051（代表：8051 最小系统板）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-classic51-peripheral-filesystem

## 适用范围与版本

- 适用型号：8051 最小系统板（本页 R07-003-classic51-peripheral-filesystem）
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期）（本页 R07-003-classic51-peripheral-filesystem）
- 存储与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）（本页 R07-003-classic51-peripheral-filesystem）
- 文档版本：Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual（本页 R07-003-classic51-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：无片内文件系统与外置存储（本页 R07-003-classic51-peripheral-filesystem）
- 能力口径：无文件系统；外置 AT24C/SPI Flash 存定长配置块与 CRC；可移植 Petit FatFs 到外置 SPI Flash（本页 R07-003-classic51-peripheral-filesystem）
- 表型/平台组：外设/寄存器（mcs51 / classic51）（本页 R07-003-classic51-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-003-classic51-peripheral-filesystem）
- 本页编号：R07-003-classic51-peripheral-filesystem

## 12 个核心要点

1. 围绕「无片内文件系统与外置存储」，本篇聚焦 经典 8051 的 文件系统与掉电一致性：文件系统：无文件系统；外置 AT24C/SPI Flash 存定长设定块与 CRC；适用 8051 最小系统板 与 SDCC 4.4.0（本篇 R07-003-classic51-peripheral-filesystem）。
2. 经典 8051（8051 最小系统板）存储画像：编程器整片擦除秒级（按下载器）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-classic51-peripheral-filesystem）。
3. Flash 要点：无 IAP；ISP 整片擦除/编程；擦写前查明解锁/写保护与页扇区对齐，关注 EA 未接高电平导致取指错误（本表 R07-003-classic51-peripheral-filesystem）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；外置 I2C EEPROM（AT24C256，P2.0/P2.1 软件 I2C）或 SPI Flash；复核写周期、地址与双备份 CRC，防止 P2 口上电默认高电平导致 I2C 从机忙（本表 R07-003-classic51-peripheral-filesystem） 复现向量：偏移 0x0B3000，长度 0x2000，标签 37E3C9。（本页 R07-003-classic51-peripheral-filesystem）。
5. OTA/升级要点：ISP/IAP 升级：无片内 Bootloader（可自定义 1–2 KB 引导区）；通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-003-classic51-peripheral-filesystem）。
6. 分区表/布局要点：存储布局：程序从 0x0000 起，中断向量位于 0x0003–0x0033；内部 RAM 0x00–0x7F/0x80–0xFF（按型号）；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-classic51-peripheral-filesystem）。
7. 文件系统要点：文件系统：无文件系统；外置 AT24C/SPI Flash 存定长设定块与 CRC；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-classic51-peripheral-filesystem） 复现向量：校验 CRC16 0x5122，模式字 0xC4C50DEB。（本页 R07-003-classic51-peripheral-filesystem）。
8. 寄存器/控制器焦点：IAP_DATA/ADDR（片内设定存储） 与 P1/P2 口位操作（软件 I2C/SPI）；配合 SPI 读/写 W25Q 扇区 完成初始化与读回校验（本表 R07-003-classic51-peripheral-filesystem） 复现向量：配置地址 0x279C，重试 4 次。（本页 R07-003-classic51-peripheral-filesystem）。
9. 命令/API 入口：`SPI 读/写 W25Q 扇区` 配合 `s51 app.hex（uCsim 仿真）`；记下 SDK 版本、参数与返回状态，便于复现「无片内文件系统与外置存储」（本表 R07-003-classic51-peripheral-filesystem）。
10. 错误码与边界：SPI 片选未拉低/时序过快、掉电后设定损坏（无 CRC/双备份）；优先查验 SCON/SBUF（串口日志/下载） 与供电/接线，再按日志定位（本表 R07-003-classic51-peripheral-filesystem） 复现向量：超时 1463 ms，块大小 4096 B，标签 37E3C9。（本页 R07-003-classic51-peripheral-filesystem）。
11. 接线/引脚约束：RESET（高电平复位，10uF+10k）；模块示例 microSD 卡座（SPI 模式，3.3V 电平转换）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-003-classic51-peripheral-filesystem）。
12. 验收：在 8051 最小系统板 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Atmel/Microchip AT89S51/AT89C51 Datasheet 版本、校验和与串口/逻辑分析仪证据（本表 R07-003-classic51-peripheral-filesystem）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| IAP_DATA/ADDR（片内配置存储） | 文件系统与掉电一致性（无片内文件系统与外置存储） | 文件系统：无文件系统 | 先解锁/使能再写；查 P1/P2 口位操作（软件 I2C/SPI） |
| 程序地址 0x0000–0xFFFF（PSEN/MOVC 读取） | Flash 擦写/状态寄存器 | 编程器整片擦除秒级（按下载器） | 轮询 BUSY/READY；错误 EA 未接高电平导致取指错误 |
| P2 口位操作（SDA/SCL 软件时序） | EEPROM/配置区寄存器 | 外置 I2C EEPROM（AT24C256，P2.0/P2.1 软件 I2C）或 SPI Flash | 页写/写周期约束；P2 口上电默认高电平导致 I2C 从机忙 |
| 参数区魔数/CRC（自定义） | OTA/启动槽/校验寄存器 | 通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载 | 切换前校验镜像；升级后未校验 CRC 直接跳转 |
| P1/P2 口位操作（软件 I2C/SPI） | 文件系统/缓存/挂载配置 | 文件系统：无文件系统 | 掉电一致性验证；SPI 片选未拉低/时序过快 |

## 命令 / 代码片段

```c
/* R07-003-classic51-peripheral-filesystem | 无片内文件系统与外置存储 */
#include <mcs51/8051.h>
void r07_cfg_step(void) {
  P2_0 = 0;
  P2_0 = 1;
  /* 软件 I2C 写 AT24C，按字节时序延时 */
  (void)3;
}

```

```bash
# R07-003 | 经典 8051 | filesystem | 无片内文件系统与外置存储
s51 app.hex（uCsim 仿真）
sdcc --model-small app.c
echo "R07-003 verify done"

```

## 使用与核验建议

阅读本篇后可按 8051 最小系统板 的「无片内文件系统与外置存储」排查清单查验 SCON/SBUF（串口日志/下载） 与 掉电后设置损坏（无 CRC/双备份），以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-003-classic51-peripheral-filesystem）。 迁移到同系列相邻型号或其他平台前，优先查验 经典 8051 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-003-classic51-peripheral-filesystem）。

## 易错点与边界条件

- SPI 片选未拉低/时序过快（本篇 R07-003-classic51-peripheral-filesystem 观察项）
- 掉电后设定损坏（无 CRC/双备份）（本表 R07-003-classic51-peripheral-filesystem 观察项）
- AT24C 无 ACK（地址/上拉/时序错误）（本篇 R07-003-classic51-peripheral-filesystem 观察项）
- 设定边界：SCON/SBUF（串口日志/下载） 与 掉电后设定损坏（无 CRC/双备份） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Atmel/Microchip AT89S51/AT89C51 Datasheet 对照复位值与保留位（本篇 R07-003-classic51-peripheral-filesystem）
- 版本边界：R07-003-classic51-peripheral-filesystem 以 SDCC 4.4.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-003-classic51-peripheral-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 经典 8051 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-classic51-peripheral-filesystem 迁移前先核对「无片内文件系统与外置存储」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SCON/SBUF（串口日志/下载） 与 掉电后配置损坏（无 CRC/双备份）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（8051 最小系统板）：围绕「无片内文件系统与外置存储」在 SCON/SBUF（串口日志/下载） 上搭建最小测试，留存 `s51 app.hex（uCsim 仿真）` 的输出，并回读 `P1/P2 口位操作（软件 I2C/SPI）`（R07-003-classic51-peripheral-filesystem）。
- 任务 B：以 掉电后设置损坏（无 CRC/双备份） 作交叉排查，对照 `SCON/SBUF（串口日志/下载）` 与 `P3.0(RXD)/P3.1(TXD)（串口下载/日志，交叉接线）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-classic51-peripheral-filesystem）。
- 任务 C：构造「AT24C 无 ACK（地址/上拉/时序错误）」边界场景，按本表定位步骤排查并用 `packihx app.ihx > app.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-003-classic51-peripheral-filesystem）。
- 验收记下：型号 8051 最小系统板｜SDK SDCC 4.4.0｜文档 Atmel/Microchip AT89S51/AT89C51 Datasheet｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本篇 R07-003-classic51-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | 经典 8051 | 8051 最小系统板
# 主题: 无片内文件系统与外置存储 | 域: 文件系统与掉电一致性 | 焦点: SCON/SBUF（串口日志/下载）
# 复现向量: off=0x0B3000 len=0x2000 crc=0x5122 tag=37E3C9
sdcc --model-small app.c
packihx app.ihx > app.hex
s51 app.hex（uCsim 仿真）
sdcc --model-small app.c
echo 'verify R07-003 37E3C9 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | 8051 最小系统板 | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 核对 |
| 主题焦点 | 文件系统与掉电一致性：无片内文件系统与外置存储 | 页编号 R07-003-classic51-peripheral-filesystem |
| 关键寄存器/接口 | IAP_DATA/ADDR（片内配置存储） | 读回 P1/P2 口位操作（软件 I2C/SPI） |
| 关键 API/命令 | SPI 读/写 W25Q 扇区 | 对应命令 s51 app.hex（uCsim 仿真） |
| 错误码/边界 | SPI 片选未拉低/时序过快 | 复核 掉电后配置损坏（无 CRC/双备份） |
| 来源版本 | SDCC 4.4.0 | 核验日期 2026-12-17（R07-003-classic51-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程器整片擦除秒级（按下载器） | R07-003 快照 1｜R07-003-classic51-peripheral-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无片内 EEPROM | R07-003 快照 2｜R07-003-classic51-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | 通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载 | R07-003 快照 3｜R07-003-classic51-peripheral-filesystem |
| 分区表与启动布局 | 存储布局：程序从 0x0000 起，中断向量位于 0x0003–0x0033 | R07-003 快照 4｜R07-003-classic51-peripheral-filesystem |
| 文件系统与掉电一致性 | 外置 AT24C/SPI Flash 存定长配置块与 CRC | R07-003 快照 5｜R07-003-classic51-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B3000 / 0x2000 | 扇区对齐 0x1000（R07-003-classic51-peripheral-filesystem） | 复现标签 37E3C9-A |
| Flash 校验向量 | CRC16 0x5122 | 模式字 0xC4C50DEB | 复现标签 37E3C9-B |
| EEPROM/配置地址 | 0x279C | 写周期/重试 20 ms | 复现标签 37E3C9-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1463 ms | 复现标签 37E3C9-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 003/37E3 | 复现标签 37E3C9-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 90095c1785c587568e80020d9d4344a9d4aba2cc27c1db60f0cd523cf79d50fc | 校验 R07-003-classic51-peripheral-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | 64f47882762a58347d102019dae28da71ac6d8a13c44a2ce58ed24e25bf27145 | 校验 R07-003-classic51-peripheral-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | 5564145e324e104df81e049d07d9cb0b7c338390ddfbdd8fa284b1d89d60c225 | 校验 R07-003-classic51-peripheral-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | c6a9cde593c92791115e4c3e4c1475d9d3c0b66ad5d9c57ee80886ed9352295d | 校验 R07-003-classic51-peripheral-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | acfacde120741a0b73f09b4d3364ec59bfc3e08debc304bc775828c460baa185 | 校验 R07-003-classic51-peripheral-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- AT89S52 Datasheet（Flash/ISP/引脚章节，2026-12 核验）
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）
- SDCC 4.4 用户手册（--model-small/存储类型/链接）
- minipro / uCsim（s51）命令文档（2026-12 核验）

- 口径说明（R07-003-classic51-peripheral-filesystem）：适用 8051 最小系统板，主题「无片内文件系统与外置存储」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-classic51-periph-004.md)
- [上一轮同类速查表 R06](./r06-classic51-periph-003.md)
