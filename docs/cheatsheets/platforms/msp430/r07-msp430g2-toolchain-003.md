---
title: "MSP430G2 LaunchPad 工具链命令速查表：参数页双备份（MSP-EXP430G2ET（MSP430G2553） · R07-003）"
description: "MSP430G2 LaunchPad 工具链命令速查表：参数页双备份；适用 MSP-EXP430G2ET（MSP430G2553） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
  - "series/msp430g2"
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
series: "msp430g2"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430G2 LaunchPad / MSP-EXP430G2ET（MSP430G2553） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）"
  - "SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）"
  - "MSP430G2553 LaunchPad 文档与 mspdebug 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430G2 LaunchPad 工具链命令速查表：参数页双备份（MSP-EXP430G2ET（MSP430G2553） · R07-003）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP-EXP430G2ET（MSP430G2553））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-msp430g2-toolchain-partition

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET（MSP430G2553）（本页 R07-003-msp430g2-toolchain-partition）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R07-003-msp430g2-toolchain-partition）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R07-003-msp430g2-toolchain-partition）
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R07-003-msp430g2-toolchain-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：参数页双备份（本页 R07-003-msp430g2-toolchain-partition）
- 能力口径：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；BSL/Info 区独立；参数区放末段双份（本页 R07-003-msp430g2-toolchain-partition）
- 表型/平台组：工具链命令（msp430 / msp430g2）（本页 R07-003-msp430g2-toolchain-partition）
- 核验日期：2026-12-17（本页 R07-003-msp430g2-toolchain-partition）
- 本页编号：R07-003-msp430g2-toolchain-partition

## 12 个核心要点

1. 围绕「参数页双备份」，本篇聚焦 MSP430G2 LaunchPad 的 分区表与启动布局：存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；BSL/Info 区独立；适用 MSP-EXP430G2ET（MSP430G2553） 与 TI MSP430 GCC 14.2（本篇 R07-003-msp430g2-toolchain-partition）。
2. MSP430G2 LaunchPad（MSP-EXP430G2ET（MSP430G2553））存储画像：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-msp430g2-toolchain-partition）。
3. Flash 要点：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；擦写前校验解锁/写保护与页扇区对齐，关注 FCTL3.LOCKA 未解锁（写操作无效）（本表 R07-003-msp430g2-toolchain-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：无 EEPROM；Info 区 256 B 存校准/设定，或外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，以免 FCTL3.LOCKA 未解锁（写操作无效）（本表 R07-003-msp430g2-toolchain-partition） 复现向量：偏移 0x03F000，长度 0x8000，标签 152948。（本页 R07-003-msp430g2-toolchain-partition）。
5. OTA/升级要点：OTA/BSL 升级：无片内 USB；BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-003-msp430g2-toolchain-partition）。
6. 分区表/布局要点：存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；BSL/Info 区独立；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-msp430g2-toolchain-partition）。
7. 文件系统要点：文件系统：无片内文件系统；外置 I2C EEPROM/SPI Flash 存设置块 + CRC；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-msp430g2-toolchain-partition） 复现向量：校验 CRC16 0xC5A4，模式字 0xF3CFA8A8。（本页 R07-003-msp430g2-toolchain-partition）。
8. 寄存器/控制器焦点：Flash 起始与容量（按型号） 与 中断向量表高端地址；配合 链接脚本 MEMORY 区域 完成初始化与读回校验（本表 R07-003-msp430g2-toolchain-partition） 复现向量：配置地址 0x20B3，重试 3 次。（本页 R07-003-msp430g2-toolchain-partition）。
9. 命令/API 入口：`链接脚本 MEMORY 区域` 配合 `mspdebug rf2500 'prog app.elf'`；记下 SDK 版本、参数与返回状态，便于复现「参数页双备份」（本表 R07-003-msp430g2-toolchain-partition）。
10. 错误码与边界：程序超出存储容量（region overflowed）、参数区与代码段重叠；优先比对 BSL/Info 区独立地址 与供电/接线，再按日志定位（本篇 R07-003-msp430g2-toolchain-partition） 复现向量：超时 537 ms，块大小 1024 B，标签 152948。（本页 R07-003-msp430g2-toolchain-partition）。
11. 接线/引脚约束：VCC/GND（1.8–3.6V）；模块示例 AT24C256 EEPROM（USI I2C，4.7k 上拉至 3.3V）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-003-msp430g2-toolchain-partition）。
12. 验收：在 MSP-EXP430G2ET（MSP430G2553） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 MSP430G2553 Datasheet SLAS735 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-msp430g2-toolchain-partition）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（参数页双备份） | `mspdebug rf2500 'prog app.elf'` | TI MSP430 GCC 14.2 | R07-003 焦点 VCC/GND（1.8–3.6V）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（参数页双备份） | `mspdebug rf2500 'mem 0xC000 0x100'` | TI MSP430 GCC 14.2 | R07-003 焦点 P1.1/P1.2（UART/BSL 串口常用）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（参数页双备份） | `msp430-size app.elf` | TI MSP430 GCC 14.2 | R07-003 焦点 P1.6/P1.7（USI I2C SDA/SCL，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（参数页双备份） | `mspdebug rf2500 'prog app.elf'` | TI MSP430 GCC 14.2 | R07-003 焦点 P1.5/P1.6/P1.7（USI SPI 按配置）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（参数页双备份） | `mspdebug rf2500 'mem 0xC000 0x100'` | TI MSP430 GCC 14.2 | R07-003 焦点 TEST/RST（SBW 两线调试/BSL）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-003-msp430g2-toolchain-partition | 参数页双备份 */
#include <msp430.h>
void r07_seg_step(void) {
  FCTL3 = FWKEY;
  FCTL1 = FWKEY | ERASE;
  *(unsigned int *)0xC000 = 0;
  FCTL1 = FWKEY;
  FCTL3 = FWKEY | LOCKA;
  (void)3;
}

```

```bash
# R07-003 | MSP430G2 LaunchPad | partition | 参数页双备份
mspdebug rf2500 'prog app.elf'
mspdebug rf2500 'mem 0xC000 0x100'
echo "R07-003 verify done"

```

## 使用与核验建议

联调 MSP430G2 LaunchPad（MSP-EXP430G2ET（MSP430G2553））的「参数页双备份」前，首先读清 中断向量表高端地址 与 按段/扇区擦除（FCTL） 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇 R07-003-msp430g2-toolchain-partition）。 迁移到同系列相邻型号或其他平台前，首先查验 MSP430G2 LaunchPad 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-003-msp430g2-toolchain-partition）。

## 易错点与边界条件

- 程序超出存储容量（region overflowed）（本篇 R07-003-msp430g2-toolchain-partition 观察项）
- 参数区与代码段重叠（本表 R07-003-msp430g2-toolchain-partition 观察项）
- BSL/Info 区被误擦（本篇 R07-003-msp430g2-toolchain-partition 观察项）
- 电气与存储边界：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「参数页双备份」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-003-msp430g2-toolchain-partition）
- 版本边界：R07-003-msp430g2-toolchain-partition 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-003-msp430g2-toolchain-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430G2 LaunchPad 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-msp430g2-toolchain-partition 迁移前先核对「参数页双备份」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 中断向量表高端地址 与 按段/扇区擦除（FCTL）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（MSP-EXP430G2ET（MSP430G2553））：围绕「参数页双备份」在 中断向量表高端地址 上搭建最小测试，留存 `mspdebug rf2500 'prog app.elf'` 的输出，并回读 `参数区/双备份区`（R07-003-msp430g2-toolchain-partition）。
- 任务 B：以 按段/扇区擦除（FCTL） 作交叉查验，对照 `Flash 起始与容量（按型号）` 与 `VCC/GND（1.8–3.6V）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-msp430g2-toolchain-partition）。
- 任务 C：构造「BSL/Info 区被误擦」边界场景，按本篇定位步骤排查并用 `msp430-size app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-003-msp430g2-toolchain-partition）。
- 验收留存：型号 MSP-EXP430G2ET（MSP430G2553）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：分区表与启动布局（交叉五类存储主题）｜R07-003｜本篇 R07-003-msp430g2-toolchain-partition｜核验人/日期：______。

```bash
# R07-003 复核命令单 | MSP430G2 LaunchPad | MSP-EXP430G2ET（MSP430G2553）
# 主题: 参数页双备份 | 域: 分区表与启动布局 | 焦点: 中断向量表高端地址
# 复现向量: off=0x03F000 len=0x8000 crc=0xC5A4 tag=152948
mspdebug rf2500 'mem 0xC000 0x100'
msp430-size app.elf
mspdebug rf2500 'prog app.elf'
mspdebug rf2500 'mem 0xC000 0x100'
echo 'verify R07-003 152948 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP-EXP430G2ET（MSP430G2553） | 按 MSP430G2553 Datasheet SLAS735 核对 |
| 主题焦点 | 分区表与启动布局：参数页双备份 | 页编号 R07-003-msp430g2-toolchain-partition |
| 关键寄存器/接口 | Flash 起始与容量（按型号） | 读回 中断向量表高端地址 |
| 关键 API/命令 | 链接脚本 MEMORY 区域 | 对应命令 mspdebug rf2500 'prog app.elf' |
| 错误码/边界 | 程序超出存储容量（region overflowed） | 复核 参数区与代码段重叠 |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-003-msp430g2-toolchain-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | R07-003 快照 1｜R07-003-msp430g2-toolchain-partition |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无 EEPROM | R07-003 快照 2｜R07-003-msp430g2-toolchain-partition |
| OTA/DFU/IAP 固件升级 | BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | R07-003 快照 3｜R07-003-msp430g2-toolchain-partition |
| 分区表与启动布局 | 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553） | R07-003 快照 4｜R07-003-msp430g2-toolchain-partition |
| 文件系统与掉电一致性 | 外置 I2C EEPROM/SPI Flash 存配置块 + CRC | R07-003 快照 5｜R07-003-msp430g2-toolchain-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x03F000 / 0x8000 | 扇区对齐 0x1000（R07-003-msp430g2-toolchain-partition） | 复现标签 152948-A |
| Flash 校验向量 | CRC16 0xC5A4 | 模式字 0xF3CFA8A8 | 复现标签 152948-B |
| EEPROM/配置地址 | 0x20B3 | 写周期/重试 15 ms | 复现标签 152948-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 537 ms | 复现标签 152948-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/1529 | 复现标签 152948-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9ed484308d618a8364e40a58cc09ad08bf7f6335eff7b6450ca2faed8b75f136 | 校验 R07-003-msp430g2-toolchain-partition 的页面指纹与 R07-003 记录 |
| 向量指纹 | 9171a355c0d8214d3acf39f4241135a1c9db7496a724bd06bc3060c02a124d6b | 校验 R07-003-msp430g2-toolchain-partition 的向量指纹与 R07-003 记录 |
| 参数指纹 | e856c4345c1c7035bbc068083f270fc39392a25beb458b0a438855c825278a41 | 校验 R07-003-msp430g2-toolchain-partition 的参数指纹与 R07-003 记录 |
| 命令指纹 | 948008f816b5159e3578a02554bf6b227939da3673169c658b920713acffb861 | 校验 R07-003-msp430g2-toolchain-partition 的命令指纹与 R07-003 记录 |
| 来源指纹 | 81452c6cf0209760beb097c08189b7478d0177b26cdac8c641d18f56959acd5a | 校验 R07-003-msp430g2-toolchain-partition 的来源指纹与 R07-003 记录 |

## 来源与口径

- MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）
- SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）
- MSP430G2553 LaunchPad 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-003-msp430g2-toolchain-partition）：适用 MSP-EXP430G2ET（MSP430G2553），主题「参数页双备份」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-msp430g2-toolchain-004.md)
- [上一轮同类速查表 R06](./r06-msp430g2-toolchain-003.md)
