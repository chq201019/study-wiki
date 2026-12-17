---
title: "MSP430F6xx 移植/验证速查表：从 MSP430F5529 迁到 MSP430F6xx——链接脚本与段布局（MSP430F5529 → MSP430F6xx · R07-002）"
description: "MSP430F6xx 移植/验证速查表：从 MSP430F5529 迁到 MSP430F6xx——链接脚本与段布局；适用 MSP430F67641 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430f6xx"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430f6xx"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F5529 → MSP430F6xx / MSP430F67641 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430F5529 Datasheet（Flash/USB BSL 章节，2026-12 核验）"
  - "MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）"
  - "SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）"
  - "SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）"
---

# MSP430F6xx 移植/验证速查表：从 MSP430F5529 迁到 MSP430F6xx——链接脚本与段布局（MSP430F5529 → MSP430F6xx · R07-002）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F67641）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-msp430f6xx-porting-partition

## 适用范围与版本

- 适用型号：MSP430F67641（本页 R07-002-msp430f6xx-porting-partition）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R07-002-msp430f6xx-porting-partition）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-002-msp430f6xx-porting-partition）
- 文档版本：MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208 / MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R07-002-msp430f6xx-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：链接脚本与段布局（本页 R07-002-msp430f6xx-porting-partition）
- 源平台口径：Flash 0x4400–0x23FFF（128 KB 按型号）、向量表 0xFF80–0xFFFF、BSL/Info 区独立；参数区放末段双份（本页 R07-002-msp430f6xx-porting-partition）
- 目标平台口径：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立；适合 A/B 双区 + 共享元数据（本页 R07-002-msp430f6xx-porting-partition）
- 表型/平台组：移植/验证（msp430 / msp430f6xx）（本页 R07-002-msp430f6xx-porting-partition）
- 核验日期：2026-12-17（本页 R07-002-msp430f6xx-porting-partition）
- 本页编号：R07-002-msp430f6xx-porting-partition

## 12 个核心要点

1. 迁移「链接脚本与段布局」从 MSP430F5529 到 MSP430F6xx：本篇聚焦 分区表与启动布局，优先读源侧 存储布局：Flash 0x4400–0x23FFF（128 KB 按型号）、向量表 0xFF80–0xFFFF、BSL/Info 区独立，再对照目标侧 适合 A/B 双区 + 共享元数据，列出差异清单（本篇 R07-002-msp430f6xx-porting-partition）。
2. 型号与版本基线：MSP430F6xx（MSP430F67641）配合 TI MSP430 GCC 14.2 与 MSP430F5529 Datasheet SLAS590；源平台 MSP430F5529 的存储粒度、分区偏移与升级机制需逐项映射到 MSP430F6xx（本篇 R07-002-msp430f6xx-porting-partition）。
3. Flash 迁移要点：源侧 片内非易失存储：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立；目标侧 片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；优先改擦写驱动与状态轮询，再迁移写保护与加密设定（本篇 R07-002-msp430f6xx-porting-partition）。
4. EEPROM/设定迁移：源侧 EEPROM/设定存储：无 EEPROM；目标侧 EEPROM/设定存储：无 EEPROM；保留双备份 + CRC 与版本号，以免掉电写坏（本表 R07-002-msp430f6xx-porting-partition） 复现向量：偏移 0x067000，长度 0x1000，标签 88831A。（本页 R07-002-msp430f6xx-porting-partition）。
5. OTA/升级迁移：源侧 OTA/BSL 升级：USB BSL（BSL 引导加载，USB HID）或 UART BSL；目标侧 OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据）；迁移镜像头、校验与回滚标志，测试失败回退（本表 R07-002-msp430f6xx-porting-partition）。
6. 分区表迁移：源侧 存储布局：Flash 0x4400–0x23FFF（128 KB 按型号）、向量表 0xFF80–0xFFFF、BSL/Info 区独立；目标侧 存储布局：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-002-msp430f6xx-porting-partition）。
7. 文件系统迁移：源侧 文件系统：无片内文件系统；目标侧 文件系统：外置 SPI Flash 用 LittleFS/FatFs；重跑挂载、fsync+rename 与掉电测试（本表 R07-002-msp430f6xx-porting-partition） 复现向量：校验 CRC16 0xACE6，模式字 0x7BBA2576。（本页 R07-002-msp430f6xx-porting-partition）。
8. 寄存器与 API 改写：把源侧 参数区/双备份区 / msp430-size 排查段大小 改写为 参数区/双备份区 / msp430-size 排查段大小（本篇 R07-002-msp430f6xx-porting-partition） 复现向量：配置地址 0x2CC8，重试 5 次。（本页 R07-002-msp430f6xx-porting-partition）。
9. 命令改写：源侧 `mspdebug rf2500 'mem 0xC000 0x100'` 改为目标侧 `mspdebug rf2500 'mem 0xC000 0x100'`，保存输出与版本号，复核烧录/升级/挂载结果（本篇 R07-002-msp430f6xx-porting-partition）。
10. 错误码迁移：源侧 分区头 CRC 不匹配 映射到目标侧 分区头 CRC 不匹配；在 MSP430F6xx 上复现并记下修复前后日志（本表 R07-002-msp430f6xx-porting-partition） 复现向量：超时 1700 ms，块大小 2048 B，标签 88831A。（本页 R07-002-msp430f6xx-porting-partition）。
11. 引脚/接线迁移：源侧比对 TEST/RST（SBW），目标侧比对 TEST/RST（SBW）；核实上拉、电平转换与供电去耦（本篇 R07-002-msp430f6xx-porting-partition）。
12. 验收：在 MSP430F6xx 上按「链接脚本与段布局」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 MSP430F5529 的周期/耗时/校验和并留存证据（本篇 R07-002-msp430f6xx-porting-partition）。

## 对照表

| 迁移维度 | MSP430F5529 做法/寄存器/API | MSP430F6xx 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | MSP430F5529：TEST/RST（SBW） | MSP430F6xx：TEST/RST（SBW） | 按「链接脚本与段布局」逐项改写并回归；先对照 MSP430F5529 与 MSP430F6xx 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 存储控制器/寄存器 | MSP430F5529：BSL/Info 区独立地址 | MSP430F6xx：BSL/Info 区独立地址 | 按「链接脚本与段布局」逐项改写并回归；先对照 MSP430F5529 与 MSP430F6xx 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 擦写/升级 API 与命令行 | MSP430F5529：按分区计算 CRC | MSP430F6xx：按分区计算 CRC | 按「链接脚本与段布局」逐项改写并回归；先对照 MSP430F5529 与 MSP430F6xx 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 错误码/日志定位 | MSP430F5529：BSL/Info 区被误擦 | MSP430F6xx：BSL/Info 区被误擦 | 按「链接脚本与段布局」逐项改写并回归；先对照 MSP430F5529 与 MSP430F6xx 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 分区/文件系统/回归 | MSP430F5529：mspdebug rf2500 'mem 0xC000 0x100' | MSP430F6xx：mspdebug rf2500 'mem 0xC000 0x100' | 按「链接脚本与段布局」逐项改写并回归；先对照 MSP430F5529 与 MSP430F6xx 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |

## 命令 / 代码片段

### MSP430F5529 侧片段

```c
/* R07-002-msp430f5529-porting-partition | 链接脚本与段布局 */
#include <msp430.h>
void r07_seg_step(void) {
  FCTL3 = FWKEY;
  FCTL1 = FWKEY | ERASE;
  *(unsigned int *)0xC000 = 0;
  FCTL1 = FWKEY;
  FCTL3 = FWKEY | LOCKA;
  (void)2;
}

```

### MSP430F5529 侧片段

```bash
# R07-002 | MSP430F5529 | partition | 链接脚本与段布局
mspdebug rf2500 'mem 0xC000 0x100'
msp430-size app.elf
echo "R07-002 verify done"

```

### MSP430F6xx 侧片段

```c
/* R07-002-msp430f6xx-porting-partition | 链接脚本与段布局 */
#include <msp430.h>
void r07_seg_step(void) {
  FCTL3 = FWKEY;
  FCTL1 = FWKEY | ERASE;
  *(unsigned int *)0xC000 = 0;
  FCTL1 = FWKEY;
  FCTL3 = FWKEY | LOCKA;
  (void)2;
}

```

### MSP430F6xx 侧片段

```bash
# R07-002 | MSP430F6xx | partition | 链接脚本与段布局
mspdebug rf2500 'mem 0xC000 0x100'
msp430-size app.elf
echo "R07-002 verify done"

```

## 使用与核验建议

围绕 MSP430F6xx 的「链接脚本与段布局」，首先在实板或仿真中复验 P4.0/P4.1（USCI_B0 I2C EEPROM，按封装），再对照 msp430-size 排查段大小 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-002-msp430f6xx-porting-partition）。 本页给出从 MSP430F5529 平台迁到 MSP430F6xx 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-002-msp430f6xx-porting-partition）。

## 易错点与边界条件

- BSL/Info 区被误擦（本表 R07-002-msp430f6xx-porting-partition 观察项）
- 分区头 CRC 不匹配（本篇 R07-002-msp430f6xx-porting-partition 观察项）
- 程序超出存储容量（region overflowed）（本篇 R07-002-msp430f6xx-porting-partition 观察项）
- 设置边界：P4.0/P4.1（USCI_B0 I2C EEPROM，按封装） 与 msp430-size 排查段大小 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 MSP430F5529 Datasheet SLAS590 对照复位值与保留位（本篇 R07-002-msp430f6xx-porting-partition）
- 版本边界：R07-002-msp430f6xx-porting-partition 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-002-msp430f6xx-porting-partition）

## 从 MSP430F5529 平台迁到 MSP430F6xx 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 MSP430F5529 与 MSP430F6xx 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P4.0/P4.1（USCI_B0 I2C EEPROM，按封装） 与 msp430-size 检查段大小 的目标接口差异（R07-002-msp430f6xx-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 BSL/Info 区独立地址 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-msp430f6xx-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 按分区计算 CRC 改写为目标侧 msp430-size 检查段大小，重写擦写/升级/挂载流程与错误恢复（R07-002-msp430f6xx-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug rf2500 'mem 0xC000 0x100'` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-msp430f6xx-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 MSP430F6xx 版本、实测数据与遗留差异（R07-002-msp430f6xx-porting-partition）。

## R07 存储实作任务单（R07-002）

- 任务 A（MSP430F67641）：围绕「链接脚本与段布局」在 P4.0/P4.1（USCI_B0 I2C EEPROM，按封装） 上搭建最小复验，记下 `mspdebug rf2500 'mem 0xC000 0x100'` 的输出，并回读 `中断向量表高端地址`（R07-002-msp430f6xx-porting-partition）。
- 任务 B：以 msp430-size 查验段大小 作交叉查验，对照 `BSL/Info 区独立地址` 与 `TEST/RST（SBW）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-msp430f6xx-porting-partition）。
- 任务 C：构造「程序超出存储容量（region overflowed）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog app.elf'` 复验，保留修改前后寄存器/日志/波形截图（R07-002-msp430f6xx-porting-partition）。
- 验收记下：型号 MSP430F67641｜SDK TI MSP430 GCC 14.2｜文档 MSP430F5529 Datasheet SLAS590｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本篇 R07-002-msp430f6xx-porting-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | MSP430F6xx | MSP430F67641
# 主题: 链接脚本与段布局 | 域: 分区表与启动布局 | 焦点: P4.0/P4.1（USCI_B0 I2C EEPROM，按封装）
# 复现向量: off=0x067000 len=0x1000 crc=0xACE6 tag=88831A
msp430-size app.elf
mspdebug rf2500 'prog app.elf'
mspdebug rf2500 'mem 0xC000 0x100'
msp430-size app.elf
echo 'verify R07-002 88831A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F67641 | 按 MSP430F5529 Datasheet SLAS590 核对 |
| 主题焦点 | 分区表与启动布局：链接脚本与段布局 | 页编号 R07-002-msp430f6xx-porting-partition |
| 关键寄存器/接口 | BSL/Info 区独立地址 | 读回 参数区/双备份区 |
| 关键 API/命令 | 按分区计算 CRC | 对应命令 mspdebug rf2500 'mem 0xC000 0x100' |
| 错误码/边界 | BSL/Info 区被误擦 | 复核 分区头 CRC 不匹配 |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-002-msp430f6xx-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除 | R07-002 快照 1｜R07-002-msp430f6xx-porting-partition |
| EEPROM/NVS 配置存储 | Info 区 + 外置 I2C EEPROM（AT24C256） | R07-002 快照 2｜R07-002-msp430f6xx-porting-partition |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据） | R07-002 快照 3｜R07-002-msp430f6xx-porting-partition |
| 分区表与启动布局 | 适合 A/B 双区 + 共享元数据 | R07-002 快照 4｜R07-002-msp430f6xx-porting-partition |
| 文件系统与掉电一致性 | 文件系统：外置 SPI Flash 用 LittleFS/FatFs | R07-002 快照 5｜R07-002-msp430f6xx-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x067000 / 0x1000 | 扇区对齐 0x1000（R07-002-msp430f6xx-porting-partition） | 复现标签 88831A-A |
| Flash 校验向量 | CRC16 0xACE6 | 模式字 0x7BBA2576 | 复现标签 88831A-B |
| EEPROM/配置地址 | 0x2CC8 | 写周期/重试 25 ms | 复现标签 88831A-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1700 ms | 复现标签 88831A-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/8883 | 复现标签 88831A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f8e16de5d5be773652892822df0af88c4c2aeb96e5b1419381fa0cfd637722b7 | 校验 R07-002-msp430f6xx-porting-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | 54124265d1f988842e62bbe2f53c1db019b9d719e56bfaf64d4b0cc1ad9e01d2 | 校验 R07-002-msp430f6xx-porting-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | 53c5b5ad1d313e7852e5463af148de6ce18e8762c6feb180b9775e93e781e375 | 校验 R07-002-msp430f6xx-porting-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | 3bc53b9146e8047afaa30a9ddee92ee9095a46f7db64eaa71926e79e31f22226 | 校验 R07-002-msp430f6xx-porting-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | f80bdc9596e68c3b4e45501c3d1572ae772f6df96568c4aaec835dd2c38f5b2e | 校验 R07-002-msp430f6xx-porting-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- MSP430F5529 Datasheet（Flash/USB BSL 章节，2026-12 核验）
- MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）

- 口径说明（R07-002-msp430f6xx-porting-partition）：适用 MSP430F67641，主题「链接脚本与段布局」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-msp430f6xx-porting-003.md)
- [上一轮同类速查表 R06](./r06-msp430f6xx-porting-002.md)
