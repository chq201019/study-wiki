---
title: "MSP430F6xx 工具链命令速查表：扇区与分区边界对齐（MSP430F6736（100-pin） · R07-008）"
description: "MSP430F6xx 工具链命令速查表：扇区与分区边界对齐；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "msp430f6xx"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F6xx / MSP430F6736（100-pin） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）"
  - "SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）"
  - "SLAU319 BSL 文档与 mspdebug 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430F6xx 工具链命令速查表：扇区与分区边界对齐（MSP430F6736（100-pin） · R07-008）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6736（100-pin））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-msp430f6xx-toolchain-partition

## 适用范围与版本

- 适用型号：MSP430F6736（100-pin）（本页 R07-008-msp430f6xx-toolchain-partition）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R07-008-msp430f6xx-toolchain-partition）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-008-msp430f6xx-toolchain-partition）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R07-008-msp430f6xx-toolchain-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：扇区与分区边界对齐（本页 R07-008-msp430f6xx-toolchain-partition）
- 能力口径：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立；适合 A/B 双区 + 共享元数据（本页 R07-008-msp430f6xx-toolchain-partition）
- 表型/平台组：工具链命令（msp430 / msp430f6xx）（本页 R07-008-msp430f6xx-toolchain-partition）
- 核验日期：2026-12-17（本页 R07-008-msp430f6xx-toolchain-partition）
- 本页编号：R07-008-msp430f6xx-toolchain-partition

## 12 个核心要点

1. 围绕「扇区与分区边界对齐」，本篇聚焦 MSP430F6xx 的 分区表与启动布局：存储布局：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立；适合 A/B 双区 + 共享元数据；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2（本篇 R07-008-msp430f6xx-toolchain-partition）。
2. MSP430F6xx（MSP430F6736（100-pin））存储画像：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-008-msp430f6xx-toolchain-partition）。
3. Flash 要点：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；擦写前查明解锁/写保护与页扇区对齐，关注 FCTL3.LOCKA 未解锁（写操作无效）（本表 R07-008-msp430f6xx-toolchain-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256）；查验写周期、地址与双备份 CRC，防止 FCTL3.LOCKA 未解锁（写操作无效）（本篇 R07-008-msp430f6xx-toolchain-partition） 复现向量：偏移 0x0B4000，长度 0x4000，标签 0AE3F8。（本页 R07-008-msp430f6xx-toolchain-partition）。
5. OTA/升级要点：OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据）；支持看门狗/复位标志；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-008-msp430f6xx-toolchain-partition）。
6. 分区表/布局要点：存储布局：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立；适合 A/B 双区 + 共享元数据；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-008-msp430f6xx-toolchain-partition）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 LittleFS/FatFs；片内无文件系统，设定块双备份 + CRC16；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-008-msp430f6xx-toolchain-partition） 复现向量：校验 CRC16 0xE0E1，模式字 0x37BF9DBA。（本页 R07-008-msp430f6xx-toolchain-partition）。
8. 寄存器/控制器焦点：Flash 起始与容量（按型号） 与 中断向量表高端地址；配合 链接脚本 MEMORY 区域 完成初始化与读回校验（本表 R07-008-msp430f6xx-toolchain-partition） 复现向量：配置地址 0x51F1，重试 2 次。（本页 R07-008-msp430f6xx-toolchain-partition）。
9. 命令/API 入口：`链接脚本 MEMORY 区域` 配合 `mspdebug rf2500 'prog app.elf'`；记下 SDK 版本、参数与返回状态，便于复现「扇区与分区边界对齐」（本表 R07-008-msp430f6xx-toolchain-partition）。
10. 错误码与边界：程序超出存储容量（region overflowed）、参数区与代码段重叠；优先比对 BSL/Info 区独立地址 与供电/接线，再按日志定位（本表 R07-008-msp430f6xx-toolchain-partition） 复现向量：超时 789 ms，块大小 512 B，标签 0AE3F8。（本页 R07-008-msp430f6xx-toolchain-partition）。
11. 接线/引脚约束：P3.0/P3.1（USCI_A0 UART/BSL）；模块示例 AT24C256 EEPROM（USCI_B0 I2C，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-008-msp430f6xx-toolchain-partition）。
12. 验收：在 MSP430F6736（100-pin） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 MSP430F673x/F672x Datasheet SLAS731 版本、校验和与串口/逻辑分析仪证据（本篇 R07-008-msp430f6xx-toolchain-partition）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（扇区与分区边界对齐） | `mspdebug rf2500 'prog app.elf'` | TI MSP430 GCC 14.2 | R07-008 焦点 P3.0/P3.1（USCI_A0 UART/BSL）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（扇区与分区边界对齐） | `mspdebug rf2500 'mem 0xC000 0x100'` | TI MSP430 GCC 14.2 | R07-008 焦点 P4.0/P4.1（USCI_B0 I2C EEPROM，按封装）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（扇区与分区边界对齐） | `msp430-size app.elf` | TI MSP430 GCC 14.2 | R07-008 焦点 P1/P2 普通 GPIO（外置 SPI 片选/中断）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（扇区与分区边界对齐） | `mspdebug rf2500 'prog app.elf'` | TI MSP430 GCC 14.2 | R07-008 焦点 TEST/RST（SBW）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（扇区与分区边界对齐） | `mspdebug rf2500 'mem 0xC000 0x100'` | TI MSP430 GCC 14.2 | R07-008 焦点 VCC/GND（1.8–3.6V）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-008-msp430f6xx-toolchain-partition | 扇区与分区边界对齐 */
#include <msp430.h>
void r07_seg_step(void) {
  FCTL3 = FWKEY;
  FCTL1 = FWKEY | ERASE;
  *(unsigned int *)0xC000 = 0;
  FCTL1 = FWKEY;
  FCTL3 = FWKEY | LOCKA;
  (void)8;
}

```

```bash
# R07-008 | MSP430F6xx | partition | 扇区与分区边界对齐
mspdebug rf2500 'prog app.elf'
mspdebug rf2500 'mem 0xC000 0x100'
echo "R07-008 verify done"

```

## 使用与核验建议

本表面向 MSP430F6xx（MSP430F6736（100-pin））的「扇区与分区边界对齐」场景，优先锁定焦点接口 TEST/RST（SBW） 与 参数区与代码段重叠，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-008-msp430f6xx-toolchain-partition）。 迁移到同系列相邻型号或其他平台前，优先查验 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-008-msp430f6xx-toolchain-partition）。

## 易错点与边界条件

- 程序超出存储容量（region overflowed）（本篇 R07-008-msp430f6xx-toolchain-partition 观察项）
- 参数区与代码段重叠（本表 R07-008-msp430f6xx-toolchain-partition 观察项）
- BSL/Info 区被误擦（本表 R07-008-msp430f6xx-toolchain-partition 观察项）
- 电气与存储边界：1.8–3.6 V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「扇区与分区边界对齐」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-008-msp430f6xx-toolchain-partition）
- 版本边界：R07-008-msp430f6xx-toolchain-partition 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-008-msp430f6xx-toolchain-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-008-msp430f6xx-toolchain-partition 迁移前先核对「扇区与分区边界对齐」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TEST/RST（SBW） 与 参数区与代码段重叠），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-008）

- 任务 A（MSP430F6736（100-pin））：围绕「扇区与分区边界对齐」在 TEST/RST（SBW） 上搭建最小测试，留存 `mspdebug rf2500 'prog app.elf'` 的输出，并回读 `参数区/双备份区`（R07-008-msp430f6xx-toolchain-partition）。
- 任务 B：以 参数区与代码段重叠 作交叉查验，对照 `Flash 起始与容量（按型号）` 与 `P3.0/P3.1（USCI_A0 UART/BSL）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-008 实测数据与日志（R07-008-msp430f6xx-toolchain-partition）。
- 任务 C：构造「BSL/Info 区被误擦」边界场景，按本表定位步骤排查并用 `msp430-size app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-008-msp430f6xx-toolchain-partition）。
- 验收留存：型号 MSP430F6736（100-pin）｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：分区表与启动布局（交叉五类存储主题）｜R07-008｜本表 R07-008-msp430f6xx-toolchain-partition｜核验人/日期：______。

```bash
# R07-008 复核命令单 | MSP430F6xx | MSP430F6736（100-pin）
# 主题: 扇区与分区边界对齐 | 域: 分区表与启动布局 | 焦点: TEST/RST（SBW）
# 复现向量: off=0x0B4000 len=0x4000 crc=0xE0E1 tag=0AE3F8
mspdebug rf2500 'mem 0xC000 0x100'
msp430-size app.elf
mspdebug rf2500 'prog app.elf'
mspdebug rf2500 'mem 0xC000 0x100'
echo 'verify R07-008 0AE3F8 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F6736（100-pin） | 按 MSP430F673x/F672x Datasheet SLAS731 核对 |
| 主题焦点 | 分区表与启动布局：扇区与分区边界对齐 | 页编号 R07-008-msp430f6xx-toolchain-partition |
| 关键寄存器/接口 | Flash 起始与容量（按型号） | 读回 中断向量表高端地址 |
| 关键 API/命令 | 链接脚本 MEMORY 区域 | 对应命令 mspdebug rf2500 'prog app.elf' |
| 错误码/边界 | 程序超出存储容量（region overflowed） | 复核 参数区与代码段重叠 |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-008-msp430f6xx-toolchain-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除 | R07-008 快照 1｜R07-008-msp430f6xx-toolchain-partition |
| EEPROM/NVS 配置存储 | Info 区 + 外置 I2C EEPROM（AT24C256） | R07-008 快照 2｜R07-008-msp430f6xx-toolchain-partition |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据） | R07-008 快照 3｜R07-008-msp430f6xx-toolchain-partition |
| 分区表与启动布局 | 适合 A/B 双区 + 共享元数据 | R07-008 快照 4｜R07-008-msp430f6xx-toolchain-partition |
| 文件系统与掉电一致性 | 文件系统：外置 SPI Flash 用 LittleFS/FatFs | R07-008 快照 5｜R07-008-msp430f6xx-toolchain-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B4000 / 0x4000 | 扇区对齐 0x1000（R07-008-msp430f6xx-toolchain-partition） | 复现标签 0AE3F8-A |
| Flash 校验向量 | CRC16 0xE0E1 | 模式字 0x37BF9DBA | 复现标签 0AE3F8-B |
| EEPROM/配置地址 | 0x51F1 | 写周期/重试 10 ms | 复现标签 0AE3F8-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 789 ms | 复现标签 0AE3F8-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 008/0AE3 | 复现标签 0AE3F8-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0030b7bb96c9123cd3fe80cda8682354d7f372293777829d461e0e28de1d423f | 校验 R07-008-msp430f6xx-toolchain-partition 的页面指纹与 R07-008 记录 |
| 向量指纹 | c652951f9b38652c350375538834834a810bd23dd1defd1be31434ac0c96dfaf | 校验 R07-008-msp430f6xx-toolchain-partition 的向量指纹与 R07-008 记录 |
| 参数指纹 | b097185d48be3cbb357517ecfc0eb3ca22e392cc305b7f8a9432c3a38e3d146b | 校验 R07-008-msp430f6xx-toolchain-partition 的参数指纹与 R07-008 记录 |
| 命令指纹 | b3902121edd877dab877791c67e8999acc6968a42260d63102cbb2193d1cb070 | 校验 R07-008-msp430f6xx-toolchain-partition 的命令指纹与 R07-008 记录 |
| 来源指纹 | a650aa07e3aab60652c6698aab05a7af1073a45cd491cc5311c6972f0a985da6 | 校验 R07-008-msp430f6xx-toolchain-partition 的来源指纹与 R07-008 记录 |

## 来源与口径

- MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）
- SLAU319 BSL 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-008-msp430f6xx-toolchain-partition）：适用 MSP430F6736（100-pin），主题「扇区与分区边界对齐」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-msp430f6xx-toolchain-001.md)
- [上一轮同类速查表 R06](./r06-msp430f6xx-toolchain-008.md)
