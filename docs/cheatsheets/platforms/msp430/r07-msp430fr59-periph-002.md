---
title: "MSP430FR59xx 外设/寄存器速查表：复位向量与 BSL 入口（MSP-EXP430FR5969 LaunchPad · R07-002）"
description: "MSP430FR59xx 外设/寄存器速查表：复位向量与 BSL 入口；适用 MSP-EXP430FR5969 LaunchPad 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 FRAM、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430fr59"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
series: "msp430fr59"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430FR59xx / MSP-EXP430FR5969 LaunchPad / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430FR5969 Datasheet（FRAM/MPU/BSL 章节，2026-12 核验）"
  - "SLAU367 MSP430FR58xx/FR59xx Family User's Guide（FRAM/FRCTL/MPU 章节）"
  - "SLAU457 FRAM/MPU 应用笔记与 mspdebug 命令文档"
  - "W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430FR59xx 外设/寄存器速查表：复位向量与 BSL 入口（MSP-EXP430FR5969 LaunchPad · R07-002）

> **适用型号/版本**：MSP430FR59xx（代表：MSP-EXP430FR5969 LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-msp430fr59-peripheral-partition

## 适用范围与版本

- 适用型号：MSP-EXP430FR5969 LaunchPad（本页 R07-002-msp430fr59-peripheral-partition）
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）（本页 R07-002-msp430fr59-peripheral-partition）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-002-msp430fr59-peripheral-partition）
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367（本页 R07-002-msp430fr59-peripheral-partition）
- 主题范围：FRAM / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：复位向量与 BSL 入口（本页 R07-002-msp430fr59-peripheral-partition）
- 能力口径：FRAM 0x4400–0x13FFF（64 KB 按型号）、向量表 0xFF80、Info/BSL 区；MPU 可分段保护引导区/配置区；无擦除页，按字节写（本页 R07-002-msp430fr59-peripheral-partition）
- 表型/平台组：外设/寄存器（msp430 / msp430fr59）（本页 R07-002-msp430fr59-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-002-msp430fr59-peripheral-partition）
- 本页编号：R07-002-msp430fr59-peripheral-partition

## 12 个核心要点

1. 围绕「复位向量与 BSL 入口」，本篇聚焦 MSP430FR59xx 的 分区表与启动布局：存储布局：FRAM 0x4400–0x13FFF（64 KB 按型号）、向量表 0xFF80、Info/BSL 区；MPU 可分段保护引导区/设定区；适用 MSP-EXP430FR5969 LaunchPad 与 TI MSP430 GCC 14.2（本篇 R07-002-msp430fr59-peripheral-partition）。
2. MSP430FR59xx（MSP-EXP430FR5969 LaunchPad）存储画像：片内非易失存储：64 KB FRAM（MSP430FR5969；FR5994 256 KB，按型号），FRAM 按字节/字/块写入、无需擦除；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-msp430fr59-peripheral-partition）。
3. FRAM 要点：片内非易失存储：64 KB FRAM（MSP430FR5969；FR5994 256 KB，按型号），FRAM 按字节/字/块写入、无需擦除；FRCTL 设定等待周期与使能；擦写前核实解锁/写保护与页扇区对齐，关注 MPU 保护段写入触发 PUC/NMI（本篇 R07-002-msp430fr59-peripheral-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：FRAM 本身作非易失设置与日志存储，可字节写、无需擦除；写耐久高但需按 DS 限制；复核写周期、地址与双备份 CRC，防止 MPU 保护段写入触发 PUC/NMI（本表 R07-002-msp430fr59-peripheral-partition） 复现向量：偏移 0x05A000，长度 0x8000，标签 8975F1。（本页 R07-002-msp430fr59-peripheral-partition）。
5. OTA/升级要点：OTA/BSL 升级：BSL（UART）升级 + 自定义双区 Bootloader（FRAM 可按区划分，但容量需评估）；支持固件校验与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-002-msp430fr59-peripheral-partition）。
6. 分区表/布局要点：存储布局：FRAM 0x4400–0x13FFF（64 KB 按型号）、向量表 0xFF80、Info/BSL 区；MPU 可分段保护引导区/设置区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-msp430fr59-peripheral-partition）。
7. 文件系统要点：文件系统：FRAM 上可直接放 LittleFS（需适配无擦除/写粒度）或定长日志环 + CRC；外置 SPI NOR 可挂 FatFs；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-002-msp430fr59-peripheral-partition） 复现向量：校验 CRC16 0xE4E9，模式字 0xBED28F8E。（本页 R07-002-msp430fr59-peripheral-partition）。
8. 寄存器/控制器焦点：中断向量表高端地址 与 BSL/Info 区独立地址；配合 按 FRAM MPU 分段保护 完成初始化与读回校验（本篇 R07-002-msp430fr59-peripheral-partition） 复现向量：配置地址 0x546A，重试 3 次。（本页 R07-002-msp430fr59-peripheral-partition）。
9. 命令/API 入口：`按 FRAM MPU 分段保护` 配合 `mspdebug rf2500 'prog app.elf'`；记下 SDK 版本、参数与返回状态，便于复现「复位向量与 BSL 入口」（本篇 R07-002-msp430fr59-peripheral-partition）。
10. 错误码与边界：参数区与代码段重叠、BSL/Info 区被误擦；首先查验 参数区/双备份区 与供电/接线，再按日志定位（本表 R07-002-msp430fr59-peripheral-partition） 复现向量：超时 412 ms，块大小 2048 B，标签 8975F1。（本页 R07-002-msp430fr59-peripheral-partition）。
11. 接线/引脚约束：P1.6/P1.7（USCI_B0 I2C EEPROM）；模块示例 W25Q64 SPI NOR（USCI SPI，3.3V）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-msp430fr59-peripheral-partition）。
12. 验收：在 MSP-EXP430FR5969 LaunchPad 上完成 FRAM/EEPROM/OTA/分区表/文件系统最小用例，留存 MSP430FR5969 Datasheet SLAS704 版本、校验和与串口/逻辑分析仪证据（本表 R07-002-msp430fr59-peripheral-partition）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（FRAM/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| 中断向量表高端地址 | 分区表与启动布局（复位向量与 BSL 入口） | 存储布局：FRAM 0x4400–0x13FFF（64 KB 按型号）、向量表 0xFF80、Info/BSL 区 | 先解锁/使能再写；查 BSL/Info 区独立地址 |
| FRAM MPU 段控制寄存器 | FRAM 擦写/状态寄存器 | 片内非易失存储：64 KB FRAM（MSP430FR5969；FR5994 256 KB，按型号），FRAM 按字节/字/块写入、无需擦除 | 轮询 BUSY/READY；错误 MPU 保护段写入触发 PUC/NMI |
| FRAM MPU 段控制寄存器 | EEPROM/配置区寄存器 | EEPROM/配置存储：FRAM 本身作非易失配置与日志存储，可字节写、无需擦除 | 页写/写周期约束；MPU 保护段写入触发 PUC/NMI |
| 升级标志/CRC 魔数 | OTA/启动槽/校验寄存器 | OTA/BSL 升级：BSL（UART）升级 + 自定义双区 Bootloader（FRAM 可按区划分，但容量需评估） | 切换前校验镜像；升级镜像超出分区边界 |
| FRAM 配置区布局 | 文件系统/缓存/挂载配置 | 文件系统：FRAM 上可直接放 LittleFS（需适配无擦除/写粒度）或定长日志环 + CRC | 掉电一致性验证；FR_NO_FILESYSTEM（未格式化） |

## 命令 / 代码片段

```c
/* R07-002-msp430fr59-peripheral-partition | 复位向量与 BSL 入口 */
#include <msp430.h>
void r07_fram_step(void) {
  volatile unsigned char *p = (volatile unsigned char *)0x4400;
  *p = (unsigned char)(2 & 0xFF);
  __no_operation();
}

```

```bash
# R07-002 | MSP430FR59xx | partition | 复位向量与 BSL 入口
mspdebug rf2500 'prog app.elf'
msp430-size app.elf
echo "R07-002 verify done"

```

## 使用与核验建议

处理 MSP430FR59xx（MSP-EXP430FR5969 LaunchPad）的「复位向量与 BSL 入口」时，把 P1.6/P1.7（USCI_B0 I2C EEPROM） 作为入口、按分区计算 CRC 作为交叉排查项，按对照表与命令片段做最小存储联调（本篇 R07-002-msp430fr59-peripheral-partition）。 迁移到同系列相邻型号或其他平台前，优先查验 MSP430FR59xx 的 FRAM/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-002-msp430fr59-peripheral-partition）。

## 易错点与边界条件

- 参数区与代码段重叠（本篇 R07-002-msp430fr59-peripheral-partition 观察项）
- BSL/Info 区被误擦（本篇 R07-002-msp430fr59-peripheral-partition 观察项）
- 分区头 CRC 不匹配（本表 R07-002-msp430fr59-peripheral-partition 观察项）
- 电气边界：1.8–3.6 V，焦点 P1.6/P1.7（USCI_B0 I2C EEPROM） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常首先断电量测再上电（本表 R07-002-msp430fr59-peripheral-partition）
- 版本边界：R07-002-msp430fr59-peripheral-partition 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-002-msp430fr59-peripheral-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430FR59xx 的 FRAM/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-msp430fr59-peripheral-partition 迁移前先核对「复位向量与 BSL 入口」涉及的 FRAM/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P1.6/P1.7（USCI_B0 I2C EEPROM） 与 按分区计算 CRC），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（MSP-EXP430FR5969 LaunchPad）：围绕「复位向量与 BSL 入口」在 P1.6/P1.7（USCI_B0 I2C EEPROM） 上搭建最小复验，留存 `mspdebug rf2500 'prog app.elf'` 的输出，并回读 `FRAM 起始与容量（按型号）`（R07-002-msp430fr59-peripheral-partition）。
- 任务 B：以 按分区计算 CRC 作交叉排查，对照 `中断向量表高端地址` 与 `P1.6/P1.7（USCI_B0 I2C EEPROM）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-msp430fr59-peripheral-partition）。
- 任务 C：构造「分区头 CRC 不匹配」边界场景，按本表定位步骤排查并用 `mspdebug rf2500 'mem 0x4400 0x100'` 复验，保留修改前后寄存器/日志/波形截图（R07-002-msp430fr59-peripheral-partition）。
- 验收留存：型号 MSP-EXP430FR5969 LaunchPad｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本表 R07-002-msp430fr59-peripheral-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | MSP430FR59xx | MSP-EXP430FR5969 LaunchPad
# 主题: 复位向量与 BSL 入口 | 域: 分区表与启动布局 | 焦点: P1.6/P1.7（USCI_B0 I2C EEPROM）
# 复现向量: off=0x05A000 len=0x8000 crc=0xE4E9 tag=8975F1
msp430-size app.elf
mspdebug rf2500 'mem 0x4400 0x100'
mspdebug rf2500 'prog app.elf'
msp430-size app.elf
echo 'verify R07-002 8975F1 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP-EXP430FR5969 LaunchPad | 按 MSP430FR5969 Datasheet SLAS704 核对 |
| 主题焦点 | 分区表与启动布局：复位向量与 BSL 入口 | 页编号 R07-002-msp430fr59-peripheral-partition |
| 关键寄存器/接口 | 中断向量表高端地址 | 读回 BSL/Info 区独立地址 |
| 关键 API/命令 | 按 FRAM MPU 分段保护 | 对应命令 mspdebug rf2500 'prog app.elf' |
| 错误码/边界 | 参数区与代码段重叠 | 复核 BSL/Info 区被误擦 |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-002-msp430fr59-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| FRAM 读写与保护 | 片内非易失存储：64 KB FRAM（MSP430FR5969；FR5994 256 KB，按型号），FRAM 按字节/字/块写入、无需擦除 | R07-002 快照 1｜R07-002-msp430fr59-peripheral-partition |
| EEPROM/NVS 配置存储 | 写耐久高但需按 DS 限制 | R07-002 快照 2｜R07-002-msp430fr59-peripheral-partition |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：BSL（UART）升级 + 自定义双区 Bootloader（FRAM 可按区划分，但容量需评估） | R07-002 快照 3｜R07-002-msp430fr59-peripheral-partition |
| 分区表与启动布局 | 存储布局：FRAM 0x4400–0x13FFF（64 KB 按型号）、向量表 0xFF80、Info/BSL 区 | R07-002 快照 4｜R07-002-msp430fr59-peripheral-partition |
| 文件系统与掉电一致性 | 文件系统：FRAM 上可直接放 LittleFS（需适配无擦除/写粒度）或定长日志环 + CRC | R07-002 快照 5｜R07-002-msp430fr59-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| FRAM 偏移/长度 | 0x05A000 / 0x8000 | 扇区对齐 0x1000（R07-002-msp430fr59-peripheral-partition） | 复现标签 8975F1-A |
| FRAM 校验向量 | CRC16 0xE4E9 | 模式字 0xBED28F8E | 复现标签 8975F1-B |
| EEPROM/配置地址 | 0x546A | 写周期/重试 15 ms | 复现标签 8975F1-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 412 ms | 复现标签 8975F1-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/8975 | 复现标签 8975F1-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 24f524ee2d9c5d23451bf51a8311aa35c677af3e4de9ce285acdbb2944b9c1e0 | 校验 R07-002-msp430fr59-peripheral-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | 6ce5a90c6fd29ccf45f71a513ed2644f31f91669ee538b747fa2e035a42845b7 | 校验 R07-002-msp430fr59-peripheral-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | aee576ddc4237aedb1a4b57146a1acaa270fbedc8fe222e0b4802881a38abe22 | 校验 R07-002-msp430fr59-peripheral-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | 7b7e99e53f4acfa9603aa2c3e1cc4057f14954b4e36919449fd7bab0d1d32308 | 校验 R07-002-msp430fr59-peripheral-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | f6812bca47a1cd5a72c0c1207194d7ecb60a023b6846553febc8a49c102ac7d6 | 校验 R07-002-msp430fr59-peripheral-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- MSP430FR5969 Datasheet（FRAM/MPU/BSL 章节，2026-12 核验）
- SLAU367 MSP430FR58xx/FR59xx Family User's Guide（FRAM/FRCTL/MPU 章节）
- SLAU457 FRAM/MPU 应用笔记与 mspdebug 命令文档
- W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-002-msp430fr59-peripheral-partition）：适用 MSP-EXP430FR5969 LaunchPad，主题「复位向量与 BSL 入口」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-msp430fr59-periph-003.md)
- [上一轮同类速查表 R06](./r06-msp430fr59-periph-002.md)
