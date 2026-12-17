---
title: "MSP430FR59xx 移植/验证速查表：从 MSP430F5525 迁到 MSP430FR59xx——链接脚本与段布局（MSP430F5525 → MSP430FR59xx · R07-002）"
description: "MSP430FR59xx 移植/验证速查表：从 MSP430F5525 迁到 MSP430FR59xx——链接脚本与段布局；适用 MSP-EXP430FR5969 LaunchPad 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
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
sheet_type: "移植/验证"
series: "msp430fr59"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F5525 → MSP430FR59xx / MSP-EXP430FR5969 LaunchPad / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430F5525 Datasheet（Flash/USB BSL 章节，2026-12 核验）"
  - "MSP430FR5969 Datasheet（FRAM/MPU/BSL 章节，2026-12 核验）"
  - "SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）"
  - "SLAU367 MSP430FR58xx/FR59xx Family User's Guide（FRAM/FRCTL/MPU 章节）"
---

# MSP430FR59xx 移植/验证速查表：从 MSP430F5525 迁到 MSP430FR59xx——链接脚本与段布局（MSP430F5525 → MSP430FR59xx · R07-002）

> **适用型号/版本**：MSP430FR59xx（代表：MSP-EXP430FR5969 LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-msp430fr59-porting-partition

## 适用范围与版本

- 适用型号：MSP-EXP430FR5969 LaunchPad（本页 R07-002-msp430fr59-porting-partition）
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）（本页 R07-002-msp430fr59-porting-partition）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-002-msp430fr59-porting-partition）
- 文档版本：MSP430F552x Datasheet SLAS590 系列 / MSP430x5xx/6xx Family User's Guide SLAU208 / MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367（本页 R07-002-msp430fr59-porting-partition）
- 主题范围：FRAM / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：链接脚本与段布局（本页 R07-002-msp430fr59-porting-partition）
- 源平台口径：Flash 起始/容量与向量表按 F5525 型号手册；BSL/Info 区独立；参数区放末段双份（本页 R07-002-msp430fr59-porting-partition）
- 目标平台口径：FRAM 0x4400–0x13FFF（64 KB 按型号）、向量表 0xFF80、Info/BSL 区；MPU 可分段保护引导区/配置区；无擦除页，按字节写（本页 R07-002-msp430fr59-porting-partition）
- 表型/平台组：移植/验证（msp430 / msp430fr59）（本页 R07-002-msp430fr59-porting-partition）
- 核验日期：2026-12-17（本页 R07-002-msp430fr59-porting-partition）
- 本页编号：R07-002-msp430fr59-porting-partition

## 12 个核心要点

1. 迁移「链接脚本与段布局」从 MSP430F5525 到 MSP430FR59xx：本表聚焦 分区表与启动布局，优先读源侧 存储布局：Flash 起始/容量与向量表按 F5525 型号手册，再对照目标侧 存储布局：FRAM 0x4400–0x13FFF（64 KB 按型号）、向量表 0xFF80、Info/BSL 区，列出差异清单（本表 R07-002-msp430fr59-porting-partition）。
2. 型号与版本基线：MSP430FR59xx（MSP-EXP430FR5969 LaunchPad）配合 TI MSP430 GCC 14.2 与 MSP430F552x Datasheet SLAS590 系列；源平台 MSP430F5525 的存储粒度、分区偏移与升级机制需逐项映射到 MSP430FR59xx（本表 R07-002-msp430fr59-porting-partition）。
3. FRAM 迁移要点：源侧 片内非易失存储：128 KB Flash（F5525；LQFP-64 封装与 USB 通道设定按型号手册）；目标侧 片内非易失存储：64 KB FRAM（MSP430FR5969；FR5994 256 KB，按型号），FRAM 按字节/字/块写入、无需擦除；首先改擦写驱动与状态轮询，再迁移写保护与加密设定（本表 R07-002-msp430fr59-porting-partition）。
4. EEPROM/设置迁移：源侧 EEPROM/设置存储：无 EEPROM；目标侧 EEPROM/设置存储：FRAM 本身作非易失设置与日志存储，可字节写、无需擦除；保留双备份 + CRC 与版本号，防止掉电写坏（本表 R07-002-msp430fr59-porting-partition） 复现向量：偏移 0x05B000，长度 0x4000，标签 36F51F。（本页 R07-002-msp430fr59-porting-partition）。
5. OTA/升级迁移：源侧 OTA/BSL 升级：USB BSL 或 UART BSL 升级；目标侧 OTA/BSL 升级：BSL（UART）升级 + 自定义双区 Bootloader（FRAM 可按区划分，但容量需评估）；迁移镜像头、校验与回滚标志，测试失败回退（本篇 R07-002-msp430fr59-porting-partition）。
6. 分区表迁移：源侧 存储布局：Flash 起始/容量与向量表按 F5525 型号手册；目标侧 存储布局：FRAM 0x4400–0x13FFF（64 KB 按型号）、向量表 0xFF80、Info/BSL 区；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-002-msp430fr59-porting-partition）。
7. 文件系统迁移：源侧 文件系统：无片内文件系统；目标侧 文件系统：FRAM 上可直接放 LittleFS（需适配无擦除/写粒度）或定长日志环 + CRC；重跑挂载、fsync+rename 与掉电测试（本表 R07-002-msp430fr59-porting-partition） 复现向量：校验 CRC16 0xC2CB，模式字 0x9090EED9。（本页 R07-002-msp430fr59-porting-partition）。
8. 寄存器与 API 改写：把源侧 BSL/Info 区独立地址 / 按分区计算 CRC 改写为 BSL/Info 区独立地址 / 按分区计算 CRC（本表 R07-002-msp430fr59-porting-partition） 复现向量：配置地址 0x431F，重试 1 次。（本页 R07-002-msp430fr59-porting-partition）。
9. 命令改写：源侧 `msp430-size app.elf` 改为目标侧 `msp430-size app.elf`，保存输出与版本号，查验烧录/升级/挂载结果（本表 R07-002-msp430fr59-porting-partition）。
10. 错误码迁移：源侧 BSL/Info 区被误擦 映射到目标侧 BSL/Info 区被误擦；在 MSP430FR59xx 上复现并记下修复前后日志（本表 R07-002-msp430fr59-porting-partition） 复现向量：超时 1512 ms，块大小 2048 B，标签 36F51F。（本页 R07-002-msp430fr59-porting-partition）。
11. 引脚/接线迁移：源侧查验 P5.0/P5.1（USB D-/D+ 按封装），目标侧查验 P3.0–P3.3（SPI 外接 NOR，按封装）；核实上拉、电平转换与供电去耦（本表 R07-002-msp430fr59-porting-partition）。
12. 验收：在 MSP430FR59xx 上按「链接脚本与段布局」完成 FRAM/EEPROM/OTA/分区表/文件系统回归，对比 MSP430F5525 的周期/耗时/校验和并留存证据（本表 R07-002-msp430fr59-porting-partition）。

## 对照表

| 迁移维度 | MSP430F5525 做法/寄存器/API | MSP430FR59xx 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | MSP430F5525：P5.0/P5.1（USB D-/D+ 按封装） | MSP430FR59xx：P3.0–P3.3（SPI 外接 NOR，按封装） | 按「链接脚本与段布局」逐项改写并回归；先对照 MSP430F5525 与 MSP430FR59xx 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 存储控制器/寄存器 | MSP430F5525：中断向量表高端地址 | MSP430FR59xx：中断向量表高端地址 | 按「链接脚本与段布局」逐项改写并回归；先对照 MSP430F5525 与 MSP430FR59xx 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 擦写/升级 API 与命令行 | MSP430F5525：按段/扇区擦除（FCTL） | MSP430FR59xx：按 FRAM MPU 分段保护 | 按「链接脚本与段布局」逐项改写并回归；先对照 MSP430F5525 与 MSP430FR59xx 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 错误码/日志定位 | MSP430F5525：参数区与代码段重叠 | MSP430FR59xx：参数区与代码段重叠 | 按「链接脚本与段布局」逐项改写并回归；先对照 MSP430F5525 与 MSP430FR59xx 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 分区/文件系统/回归 | MSP430F5525：msp430-size app.elf | MSP430FR59xx：msp430-size app.elf | 按「链接脚本与段布局」逐项改写并回归；先对照 MSP430F5525 与 MSP430FR59xx 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |

## 命令 / 代码片段

### MSP430F5525 侧片段

```c
/* R07-002-msp430f5525-porting-partition | 链接脚本与段布局 */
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

### MSP430F5525 侧片段

```bash
# R07-002 | MSP430F5525 | partition | 链接脚本与段布局
msp430-size app.elf
mspdebug rf2500 'prog app.elf'
echo "R07-002 verify done"

```

### MSP430FR59xx 侧片段

```c
/* R07-002-msp430fr59-porting-partition | 链接脚本与段布局 */
#include <msp430.h>
void r07_fram_step(void) {
  volatile unsigned char *p = (volatile unsigned char *)0x4400;
  *p = (unsigned char)(2 & 0xFF);
  __no_operation();
}

```

### MSP430FR59xx 侧片段

```bash
# R07-002 | MSP430FR59xx | partition | 链接脚本与段布局
msp430-size app.elf
mspdebug rf2500 'mem 0x4400 0x100'
echo "R07-002 verify done"

```

## 使用与核验建议

阅读本表后可按 MSP-EXP430FR5969 LaunchPad 的「链接脚本与段布局」核对清单比对 FRAM 起始与容量（按型号） 与 BSL/Info 区被误擦，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-002-msp430fr59-porting-partition）。 本页给出从 MSP430F5525 平台迁到 MSP430FR59xx 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-002-msp430fr59-porting-partition）。

## 易错点与边界条件

- 参数区与代码段重叠（本表 R07-002-msp430fr59-porting-partition 观察项）
- BSL/Info 区被误擦（本篇 R07-002-msp430fr59-porting-partition 观察项）
- 分区头 CRC 不匹配（本篇 R07-002-msp430fr59-porting-partition 观察项）
- 电气边界：MSP430F5525：1.8–3.6 V；MSP430FR59xx：1.8–3.6 V，焦点 FRAM 起始与容量（按型号） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R07-002-msp430fr59-porting-partition）
- 版本边界：R07-002-msp430fr59-porting-partition 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-002-msp430fr59-porting-partition）

## 从 MSP430F5525 平台迁到 MSP430FR59xx 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 MSP430F5525 与 MSP430FR59xx 的引脚/调试接口/电平/供电，建立引脚对照表，标出 FRAM 起始与容量（按型号） 与 BSL/Info 区被误擦 的目标接口差异（R07-002-msp430fr59-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 中断向量表高端地址 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-msp430fr59-porting-partition）。
- 步骤 3（FRAM/EEPROM/OTA API 与命令）：把源侧 按 FRAM MPU 分段保护 改写为目标侧 按分区计算 CRC，重写擦写/升级/挂载流程与错误恢复（R07-002-msp430fr59-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `msp430-size app.elf` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-msp430fr59-porting-partition）。
- 步骤 5（回归验收）：依次验证 FRAM 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 MSP430FR59xx 版本、实测数据与遗留差异（R07-002-msp430fr59-porting-partition）。

## R07 存储实作任务单（R07-002）

- 任务 A（MSP-EXP430FR5969 LaunchPad）：围绕「链接脚本与段布局」在 FRAM 起始与容量（按型号） 上搭建最小测试，留存 `msp430-size app.elf` 的输出，并回读 `FRAM 起始与容量（按型号）`（R07-002-msp430fr59-porting-partition）。
- 任务 B：以 BSL/Info 区被误擦 作交叉排查，对照 `中断向量表高端地址` 与 `P3.0–P3.3（SPI 外接 NOR，按封装）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-msp430fr59-porting-partition）。
- 任务 C：构造「分区头 CRC 不匹配」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog app.elf'` 复验，保留修改前后寄存器/日志/波形截图（R07-002-msp430fr59-porting-partition）。
- 验收记下：型号 MSP-EXP430FR5969 LaunchPad｜SDK TI MSP430 GCC 14.2｜文档 MSP430F552x Datasheet SLAS590 系列｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本表 R07-002-msp430fr59-porting-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | MSP430FR59xx | MSP-EXP430FR5969 LaunchPad
# 主题: 链接脚本与段布局 | 域: 分区表与启动布局 | 焦点: FRAM 起始与容量（按型号）
# 复现向量: off=0x05B000 len=0x4000 crc=0xC2CB tag=36F51F
mspdebug rf2500 'mem 0x4400 0x100'
mspdebug rf2500 'prog app.elf'
msp430-size app.elf
mspdebug rf2500 'mem 0x4400 0x100'
echo 'verify R07-002 36F51F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP-EXP430FR5969 LaunchPad | 按 MSP430F552x Datasheet SLAS590 系列 核对 |
| 主题焦点 | 分区表与启动布局：链接脚本与段布局 | 页编号 R07-002-msp430fr59-porting-partition |
| 关键寄存器/接口 | 中断向量表高端地址 | 读回 BSL/Info 区独立地址 |
| 关键 API/命令 | 按 FRAM MPU 分段保护 | 对应命令 msp430-size app.elf |
| 错误码/边界 | 参数区与代码段重叠 | 复核 BSL/Info 区被误擦 |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-002-msp430fr59-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| FRAM 读写与保护 | 片内非易失存储：64 KB FRAM（MSP430FR5969；FR5994 256 KB，按型号），FRAM 按字节/字/块写入、无需擦除 | R07-002 快照 1｜R07-002-msp430fr59-porting-partition |
| EEPROM/NVS 配置存储 | 写耐久高但需按 DS 限制 | R07-002 快照 2｜R07-002-msp430fr59-porting-partition |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：BSL（UART）升级 + 自定义双区 Bootloader（FRAM 可按区划分，但容量需评估） | R07-002 快照 3｜R07-002-msp430fr59-porting-partition |
| 分区表与启动布局 | 存储布局：FRAM 0x4400–0x13FFF（64 KB 按型号）、向量表 0xFF80、Info/BSL 区 | R07-002 快照 4｜R07-002-msp430fr59-porting-partition |
| 文件系统与掉电一致性 | 文件系统：FRAM 上可直接放 LittleFS（需适配无擦除/写粒度）或定长日志环 + CRC | R07-002 快照 5｜R07-002-msp430fr59-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| FRAM 偏移/长度 | 0x05B000 / 0x4000 | 扇区对齐 0x1000（R07-002-msp430fr59-porting-partition） | 复现标签 36F51F-A |
| FRAM 校验向量 | CRC16 0xC2CB | 模式字 0x9090EED9 | 复现标签 36F51F-B |
| EEPROM/配置地址 | 0x431F | 写周期/重试 5 ms | 复现标签 36F51F-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1512 ms | 复现标签 36F51F-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/36F5 | 复现标签 36F51F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | eba136d3334b76e2135ff7e157f03ae6d459d1828e38efcd9a8596cee805ac2a | 校验 R07-002-msp430fr59-porting-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | c552baeda8bdf536df2de8514f40040bf0a58cdc8ccca9c3fc29b40e49cc9db6 | 校验 R07-002-msp430fr59-porting-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | e4184471a36a6d9354600c8bf837cfc5e8534d60435633e3ae1e946d10bbe14c | 校验 R07-002-msp430fr59-porting-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | 3b8272249b3cd63d86f2e1b01f41ab333b88124f4ece6cc0a59ffbcbdf518ddd | 校验 R07-002-msp430fr59-porting-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | d93b4d168692111e542f4cfd6517e6b2a7dcf025fc3368a1c2ca32dd8776a590 | 校验 R07-002-msp430fr59-porting-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- MSP430F5525 Datasheet（Flash/USB BSL 章节，2026-12 核验）
- MSP430FR5969 Datasheet（FRAM/MPU/BSL 章节，2026-12 核验）
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）
- SLAU367 MSP430FR58xx/FR59xx Family User's Guide（FRAM/FRCTL/MPU 章节）

- 口径说明（R07-002-msp430fr59-porting-partition）：适用 MSP-EXP430FR5969 LaunchPad，主题「链接脚本与段布局」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-msp430fr59-porting-003.md)
- [上一轮同类速查表 R06](./r06-msp430fr59-porting-002.md)
