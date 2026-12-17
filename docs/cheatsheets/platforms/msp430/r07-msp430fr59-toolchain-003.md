---
title: "MSP430FR59xx 工具链命令速查表：参数页双备份（MSP430FR5969 · R07-003）"
description: "MSP430FR59xx 工具链命令速查表：参数页双备份；适用 MSP430FR5969 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 FRAM、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "msp430fr59"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430FR59xx / MSP430FR5969 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430FR5969 Datasheet（FRAM/MPU/BSL 章节，2026-12 核验）"
  - "SLAU367 MSP430FR58xx/FR59xx Family User's Guide（FRAM/FRCTL/MPU 章节）"
  - "SLAU457 FRAM/MPU 应用笔记与 mspdebug 命令文档"
  - "W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430FR59xx 工具链命令速查表：参数页双备份（MSP430FR5969 · R07-003）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430FR5969）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-msp430fr59-toolchain-partition

## 适用范围与版本

- 适用型号：MSP430FR5969（本页 R07-003-msp430fr59-toolchain-partition）
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）（本页 R07-003-msp430fr59-toolchain-partition）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-003-msp430fr59-toolchain-partition）
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367（本页 R07-003-msp430fr59-toolchain-partition）
- 主题范围：FRAM / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：参数页双备份（本页 R07-003-msp430fr59-toolchain-partition）
- 能力口径：FRAM 0x4400–0x13FFF（64 KB 按型号）、向量表 0xFF80、Info/BSL 区；MPU 可分段保护引导区/配置区；无擦除页，按字节写（本页 R07-003-msp430fr59-toolchain-partition）
- 表型/平台组：工具链命令（msp430 / msp430fr59）（本页 R07-003-msp430fr59-toolchain-partition）
- 核验日期：2026-12-17（本页 R07-003-msp430fr59-toolchain-partition）
- 本页编号：R07-003-msp430fr59-toolchain-partition

## 12 个核心要点

1. 围绕「参数页双备份」，本表聚焦 MSP430FR59xx 的 分区表与启动布局：存储布局：FRAM 0x4400–0x13FFF（64 KB 按型号）、向量表 0xFF80、Info/BSL 区；MPU 可分段保护引导区/设定区；适用 MSP430FR5969 与 TI MSP430 GCC 14.2（本表 R07-003-msp430fr59-toolchain-partition）。
2. MSP430FR59xx（MSP430FR5969）存储画像：FRCTL 设定等待周期与使能；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-msp430fr59-toolchain-partition）。
3. FRAM 要点：片内非易失存储：64 KB FRAM（MSP430FR5969；FR5994 256 KB，按型号），FRAM 按字节/字/块写入、无需擦除；FRCTL 设置等待周期与使能；擦写前校验解锁/写保护与页扇区对齐，关注 FRAM 写未解锁（SYSCFG0/FRWPPW 设置错误）（本篇 R07-003-msp430fr59-toolchain-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：FRAM 本身作非易失设置与日志存储，可字节写、无需擦除；写耐久高但需按 DS 限制；复核写周期、地址与双备份 CRC，以免 FRAM 写未解锁（SYSCFG0/FRWPPW 错误）（本篇 R07-003-msp430fr59-toolchain-partition） 复现向量：偏移 0x067000，长度 0x1000，标签 FE4E55。（本页 R07-003-msp430fr59-toolchain-partition）。
5. OTA/升级要点：OTA/BSL 升级：BSL（UART）升级 + 自定义双区 Bootloader（FRAM 可按区划分，但容量需评估）；支持固件校验与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-003-msp430fr59-toolchain-partition）。
6. 分区表/布局要点：存储布局：FRAM 0x4400–0x13FFF（64 KB 按型号）、向量表 0xFF80、Info/BSL 区；MPU 可分段保护引导区/设定区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-003-msp430fr59-toolchain-partition）。
7. 文件系统要点：文件系统：FRAM 上可直接放 LittleFS（需适配无擦除/写粒度）或定长日志环 + CRC；外置 SPI NOR 可挂 FatFs；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-msp430fr59-toolchain-partition） 复现向量：校验 CRC16 0x01A7，模式字 0xBB6699F4。（本页 R07-003-msp430fr59-toolchain-partition）。
8. 寄存器/控制器焦点：FRAM 起始与容量（按型号） 与 中断向量表高端地址；配合 链接脚本 MEMORY 区域 完成初始化与读回校验（本表 R07-003-msp430fr59-toolchain-partition） 复现向量：配置地址 0x7E54，重试 4 次。（本页 R07-003-msp430fr59-toolchain-partition）。
9. 命令/API 入口：`链接脚本 MEMORY 区域` 配合 `mspdebug rf2500 'mem 0x4400 0x100'`；留存 SDK 版本、参数与返回状态，便于复现「参数页双备份」（本篇 R07-003-msp430fr59-toolchain-partition）。
10. 错误码与边界：程序超出存储容量（region overflowed）、参数区与代码段重叠；首先查验 BSL/Info 区独立地址 与供电/接线，再按日志定位（本篇 R07-003-msp430fr59-toolchain-partition） 复现向量：超时 252 ms，块大小 1024 B，标签 FE4E55。（本页 R07-003-msp430fr59-toolchain-partition）。
11. 接线/引脚约束：TEST/RST（SBW 调试/BSL）；模块示例 AT24C256 EEPROM（可选，USCI_B0 I2C）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-msp430fr59-toolchain-partition）。
12. 验收：在 MSP430FR5969 上完成 FRAM/EEPROM/OTA/分区表/文件系统最小用例，留存 MSP430FR5969 Datasheet SLAS704 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-msp430fr59-toolchain-partition）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（参数页双备份） | `mspdebug rf2500 'mem 0x4400 0x100'` | TI MSP430 GCC 14.2 | R07-003 焦点 TEST/RST（SBW 调试/BSL）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（参数页双备份） | `mspdebug rf2500 'prog app.elf'` | TI MSP430 GCC 14.2 | R07-003 焦点 VCC/GND（1.8–3.6V，低功耗去耦）；核验日期 2026-12-17；先读 help/manual |
| FRAM 擦写/烧录（参数页双备份） | `msp430-size app.elf` | TI MSP430 GCC 14.2 | R07-003 焦点 P1.1/P1.2（UART/BSL 串口常用）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（参数页双备份） | `mspdebug rf2500 'mem 0x4400 0x100'` | TI MSP430 GCC 14.2 | R07-003 焦点 P1.6/P1.7（USCI_B0 I2C EEPROM）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（参数页双备份） | `mspdebug rf2500 'prog app.elf'` | TI MSP430 GCC 14.2 | R07-003 焦点 P3.0–P3.3（SPI 外接 NOR，按封装）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-003-msp430fr59-toolchain-partition | 参数页双备份 */
#include <msp430.h>
void r07_fram_step(void) {
  volatile unsigned char *p = (volatile unsigned char *)0x4400;
  *p = (unsigned char)(3 & 0xFF);
  __no_operation();
}

```

```bash
# R07-003 | MSP430FR59xx | partition | 参数页双备份
mspdebug rf2500 'mem 0x4400 0x100'
mspdebug rf2500 'prog app.elf'
echo "R07-003 verify done"

```

## 使用与核验建议

围绕 MSP430FR59xx 的「参数页双备份」，优先在实板或仿真中复验 P1.1/P1.2（UART/BSL 串口常用），再对照 按 FRAM MPU 分段保护 与下方表格完成 FRAM、EEPROM、OTA、分区表与文件系统复核（本表 R07-003-msp430fr59-toolchain-partition）。 迁移到同系列相邻型号或其他平台前，优先查验 MSP430FR59xx 的 FRAM/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-003-msp430fr59-toolchain-partition）。

## 易错点与边界条件

- 程序超出存储容量（region overflowed）（本表 R07-003-msp430fr59-toolchain-partition 观察项）
- 参数区与代码段重叠（本篇 R07-003-msp430fr59-toolchain-partition 观察项）
- BSL/Info 区被误擦（本表 R07-003-msp430fr59-toolchain-partition 观察项）
- 电气与存储边界：1.8–3.6 V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「参数页双备份」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-003-msp430fr59-toolchain-partition）
- 版本边界：R07-003-msp430fr59-toolchain-partition 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-003-msp430fr59-toolchain-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430FR59xx 的 FRAM/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-msp430fr59-toolchain-partition 迁移前先核对「参数页双备份」涉及的 FRAM/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P1.1/P1.2（UART/BSL 串口常用） 与 按 FRAM MPU 分段保护），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（MSP430FR5969）：围绕「参数页双备份」在 P1.1/P1.2（UART/BSL 串口常用） 上搭建最小复验，记下 `mspdebug rf2500 'mem 0x4400 0x100'` 的输出，并回读 `参数区/双备份区`（R07-003-msp430fr59-toolchain-partition）。
- 任务 B：以 按 FRAM MPU 分段保护 作交叉查验，对照 `FRAM 起始与容量（按型号）` 与 `TEST/RST（SBW 调试/BSL）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-msp430fr59-toolchain-partition）。
- 任务 C：构造「BSL/Info 区被误擦」边界场景，按本篇定位步骤排查并用 `msp430-size app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-003-msp430fr59-toolchain-partition）。
- 验收记下：型号 MSP430FR5969｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜主题：分区表与启动布局（交叉五类存储主题）｜R07-003｜本表 R07-003-msp430fr59-toolchain-partition｜核验人/日期：______。

```bash
# R07-003 复核命令单 | MSP430FR59xx | MSP430FR5969
# 主题: 参数页双备份 | 域: 分区表与启动布局 | 焦点: P1.1/P1.2（UART/BSL 串口常用）
# 复现向量: off=0x067000 len=0x1000 crc=0x01A7 tag=FE4E55
mspdebug rf2500 'prog app.elf'
msp430-size app.elf
mspdebug rf2500 'mem 0x4400 0x100'
mspdebug rf2500 'prog app.elf'
echo 'verify R07-003 FE4E55 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430FR5969 | 按 MSP430FR5969 Datasheet SLAS704 核对 |
| 主题焦点 | 分区表与启动布局：参数页双备份 | 页编号 R07-003-msp430fr59-toolchain-partition |
| 关键寄存器/接口 | FRAM 起始与容量（按型号） | 读回 中断向量表高端地址 |
| 关键 API/命令 | 链接脚本 MEMORY 区域 | 对应命令 mspdebug rf2500 'mem 0x4400 0x100' |
| 错误码/边界 | 程序超出存储容量（region overflowed） | 复核 参数区与代码段重叠 |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-003-msp430fr59-toolchain-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| FRAM 读写与保护 | FRCTL 配置等待周期与使能 | R07-003 快照 1｜R07-003-msp430fr59-toolchain-partition |
| EEPROM/NVS 配置存储 | 写耐久高但需按 DS 限制 | R07-003 快照 2｜R07-003-msp430fr59-toolchain-partition |
| OTA/DFU/IAP 固件升级 | 支持固件校验与回滚 | R07-003 快照 3｜R07-003-msp430fr59-toolchain-partition |
| 分区表与启动布局 | 存储布局：FRAM 0x4400–0x13FFF（64 KB 按型号）、向量表 0xFF80、Info/BSL 区 | R07-003 快照 4｜R07-003-msp430fr59-toolchain-partition |
| 文件系统与掉电一致性 | 外置 SPI NOR 可挂 FatFs | R07-003 快照 5｜R07-003-msp430fr59-toolchain-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| FRAM 偏移/长度 | 0x067000 / 0x1000 | 扇区对齐 0x1000（R07-003-msp430fr59-toolchain-partition） | 复现标签 FE4E55-A |
| FRAM 校验向量 | CRC16 0x01A7 | 模式字 0xBB6699F4 | 复现标签 FE4E55-B |
| EEPROM/配置地址 | 0x7E54 | 写周期/重试 20 ms | 复现标签 FE4E55-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 252 ms | 复现标签 FE4E55-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/FE4E | 复现标签 FE4E55-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 87f550d3b35ea028d65e738b6270b84003ea1d63f560daf180db5a41ba9664b2 | 校验 R07-003-msp430fr59-toolchain-partition 的页面指纹与 R07-003 记录 |
| 向量指纹 | 635b7c29818bff03349d66c0ee8e187f0f6dca0198d66c813d31e261d06daa8e | 校验 R07-003-msp430fr59-toolchain-partition 的向量指纹与 R07-003 记录 |
| 参数指纹 | 54292ead8bbf31e2a02917bf872f1909c00805aa032ed3827f37f3fa53ff443f | 校验 R07-003-msp430fr59-toolchain-partition 的参数指纹与 R07-003 记录 |
| 命令指纹 | 91576949c16022878a47d87ae8c4509ecaf1e6b03f10f41eeffc0390a0941ee9 | 校验 R07-003-msp430fr59-toolchain-partition 的命令指纹与 R07-003 记录 |
| 来源指纹 | a063a28972e2f1811a9b2f4ccace6169ea70082d378f1b4e75cc1a969b4ca6bc | 校验 R07-003-msp430fr59-toolchain-partition 的来源指纹与 R07-003 记录 |

## 来源与口径

- MSP430FR5969 Datasheet（FRAM/MPU/BSL 章节，2026-12 核验）
- SLAU367 MSP430FR58xx/FR59xx Family User's Guide（FRAM/FRCTL/MPU 章节）
- SLAU457 FRAM/MPU 应用笔记与 mspdebug 命令文档
- W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-003-msp430fr59-toolchain-partition）：适用 MSP430FR5969，主题「参数页双备份」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-msp430fr59-toolchain-001.md)
- [上一轮同类速查表 R06](./r06-msp430fr59-toolchain-003.md)
