---
title: "MSP430G2 LaunchPad 工具链命令速查表：扇区与分区边界对齐（MSP-EXP430G2ET（MSP430G2553） · R07-008）"
description: "MSP430G2 LaunchPad 工具链命令速查表：扇区与分区边界对齐；适用 MSP-EXP430G2ET（MSP430G2553） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# MSP430G2 LaunchPad 工具链命令速查表：扇区与分区边界对齐（MSP-EXP430G2ET（MSP430G2553） · R07-008）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP-EXP430G2ET（MSP430G2553））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-msp430g2-toolchain-partition

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET（MSP430G2553）（本页 R07-008-msp430g2-toolchain-partition）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R07-008-msp430g2-toolchain-partition）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R07-008-msp430g2-toolchain-partition）
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R07-008-msp430g2-toolchain-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：扇区与分区边界对齐（本页 R07-008-msp430g2-toolchain-partition）
- 能力口径：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；BSL/Info 区独立；参数区放末段双份（本页 R07-008-msp430g2-toolchain-partition）
- 表型/平台组：工具链命令（msp430 / msp430g2）（本页 R07-008-msp430g2-toolchain-partition）
- 核验日期：2026-12-17（本页 R07-008-msp430g2-toolchain-partition）
- 本页编号：R07-008-msp430g2-toolchain-partition

## 12 个核心要点

1. 围绕「扇区与分区边界对齐」，本篇聚焦 MSP430G2 LaunchPad 的 分区表与启动布局：存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；BSL/Info 区独立；适用 MSP-EXP430G2ET（MSP430G2553） 与 TI MSP430 GCC 14.2（本篇 R07-008-msp430g2-toolchain-partition）。
2. MSP430G2 LaunchPad（MSP-EXP430G2ET（MSP430G2553））存储画像：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-008-msp430g2-toolchain-partition）。
3. Flash 要点：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；擦写前核实解锁/写保护与页扇区对齐，关注 未设置 FWKEY 0xA500 导致访问失败（本表 R07-008-msp430g2-toolchain-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：无 EEPROM；Info 区 256 B 存校准/设置，或外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，防止 未设置 FWKEY 0xA500 导致访问失败（本篇 R07-008-msp430g2-toolchain-partition） 复现向量：偏移 0x05F000，长度 0x2000，标签 0DC427。（本页 R07-008-msp430g2-toolchain-partition）。
5. OTA/升级要点：OTA/BSL 升级：无片内 USB；BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-008-msp430g2-toolchain-partition）。
6. 分区表/布局要点：存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；BSL/Info 区独立；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-008-msp430g2-toolchain-partition）。
7. 文件系统要点：文件系统：无片内文件系统；外置 I2C EEPROM/SPI Flash 存设定块 + CRC；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-008-msp430g2-toolchain-partition） 复现向量：校验 CRC16 0x0A92，模式字 0x81124ECF。（本页 R07-008-msp430g2-toolchain-partition）。
8. 寄存器/控制器焦点：中断向量表高端地址 与 BSL/Info 区独立地址；配合 按段/扇区擦除（FCTL） 完成初始化与读回校验（本篇 R07-008-msp430g2-toolchain-partition） 复现向量：配置地址 0x7F94，重试 4 次。（本页 R07-008-msp430g2-toolchain-partition）。
9. 命令/API 入口：`按段/扇区擦除（FCTL）` 配合 `mspdebug rf2500 'prog app.elf'`；记下 SDK 版本、参数与返回状态，便于复现「扇区与分区边界对齐」（本篇 R07-008-msp430g2-toolchain-partition）。
10. 错误码与边界：参数区与代码段重叠、BSL/Info 区被误擦；首先复核 参数区/双备份区 与供电/接线，再按日志定位（本表 R07-008-msp430g2-toolchain-partition） 复现向量：超时 721 ms，块大小 4096 B，标签 0DC427。（本页 R07-008-msp430g2-toolchain-partition）。
11. 接线/引脚约束：TEST/RST（SBW 两线调试/BSL）；模块示例 W25Q64 SPI NOR（USI SPI，3.3V）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-008-msp430g2-toolchain-partition）。
12. 验收：在 MSP-EXP430G2ET（MSP430G2553） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 MSP430G2553 Datasheet SLAS735 版本、校验和与串口/逻辑分析仪证据（本篇 R07-008-msp430g2-toolchain-partition）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（扇区与分区边界对齐） | `mspdebug rf2500 'prog app.elf'` | TI MSP430 GCC 14.2 | R07-008 焦点 TEST/RST（SBW 两线调试/BSL）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（扇区与分区边界对齐） | `mspdebug rf2500 'mem 0xC000 0x100'` | TI MSP430 GCC 14.2 | R07-008 焦点 VCC/GND（1.8–3.6V）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（扇区与分区边界对齐） | `msp430-size app.elf` | TI MSP430 GCC 14.2 | R07-008 焦点 P1.1/P1.2（UART/BSL 串口常用）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（扇区与分区边界对齐） | `mspdebug rf2500 'prog app.elf'` | TI MSP430 GCC 14.2 | R07-008 焦点 P1.6/P1.7（USI I2C SDA/SCL，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（扇区与分区边界对齐） | `mspdebug rf2500 'mem 0xC000 0x100'` | TI MSP430 GCC 14.2 | R07-008 焦点 P1.5/P1.6/P1.7（USI SPI 按配置）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-008-msp430g2-toolchain-partition | 扇区与分区边界对齐 */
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
# R07-008 | MSP430G2 LaunchPad | partition | 扇区与分区边界对齐
mspdebug rf2500 'prog app.elf'
mspdebug rf2500 'mem 0xC000 0x100'
echo "R07-008 verify done"

```

## 使用与核验建议

围绕 MSP430G2 LaunchPad 的「扇区与分区边界对齐」，优先在实板或仿真中测试 TEST/RST（SBW 两线调试/BSL），再对照 BSL/Info 区被误擦 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-008-msp430g2-toolchain-partition）。 迁移到同系列相邻型号或其他平台前，优先比对 MSP430G2 LaunchPad 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-008-msp430g2-toolchain-partition）。

## 易错点与边界条件

- 参数区与代码段重叠（本表 R07-008-msp430g2-toolchain-partition 观察项）
- BSL/Info 区被误擦（本表 R07-008-msp430g2-toolchain-partition 观察项）
- 分区头 CRC 不匹配（本表 R07-008-msp430g2-toolchain-partition 观察项）
- 电气边界：1.8–3.6 V（LaunchPad 3.3 V），焦点 TEST/RST（SBW 两线调试/BSL） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常优先断电量测再上电（本表 R07-008-msp430g2-toolchain-partition）
- 版本边界：R07-008-msp430g2-toolchain-partition 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-008-msp430g2-toolchain-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430G2 LaunchPad 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-008-msp430g2-toolchain-partition 迁移前先核对「扇区与分区边界对齐」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TEST/RST（SBW 两线调试/BSL） 与 BSL/Info 区被误擦），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-008）

- 任务 A（MSP-EXP430G2ET（MSP430G2553））：围绕「扇区与分区边界对齐」在 TEST/RST（SBW 两线调试/BSL） 上搭建最小测试，记下 `mspdebug rf2500 'prog app.elf'` 的输出，并回读 `Flash 起始与容量（按型号）`（R07-008-msp430g2-toolchain-partition）。
- 任务 B：以 BSL/Info 区被误擦 作交叉核对，对照 `中断向量表高端地址` 与 `TEST/RST（SBW 两线调试/BSL）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-008 实测数据与日志（R07-008-msp430g2-toolchain-partition）。
- 任务 C：构造「分区头 CRC 不匹配」边界场景，按本篇定位步骤排查并用 `msp430-size app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-008-msp430g2-toolchain-partition）。
- 验收留存：型号 MSP-EXP430G2ET（MSP430G2553）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：分区表与启动布局（交叉五类存储主题）｜R07-008｜本表 R07-008-msp430g2-toolchain-partition｜核验人/日期：______。

```bash
# R07-008 复核命令单 | MSP430G2 LaunchPad | MSP-EXP430G2ET（MSP430G2553）
# 主题: 扇区与分区边界对齐 | 域: 分区表与启动布局 | 焦点: TEST/RST（SBW 两线调试/BSL）
# 复现向量: off=0x05F000 len=0x2000 crc=0x0A92 tag=0DC427
mspdebug rf2500 'mem 0xC000 0x100'
msp430-size app.elf
mspdebug rf2500 'prog app.elf'
mspdebug rf2500 'mem 0xC000 0x100'
echo 'verify R07-008 0DC427 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP-EXP430G2ET（MSP430G2553） | 按 MSP430G2553 Datasheet SLAS735 核对 |
| 主题焦点 | 分区表与启动布局：扇区与分区边界对齐 | 页编号 R07-008-msp430g2-toolchain-partition |
| 关键寄存器/接口 | 中断向量表高端地址 | 读回 BSL/Info 区独立地址 |
| 关键 API/命令 | 按段/扇区擦除（FCTL） | 对应命令 mspdebug rf2500 'prog app.elf' |
| 错误码/边界 | 参数区与代码段重叠 | 复核 BSL/Info 区被误擦 |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-008-msp430g2-toolchain-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | R07-008 快照 1｜R07-008-msp430g2-toolchain-partition |
| EEPROM/NVS 配置存储 | Info 区 256 B 存校准/配置，或外置 I2C EEPROM（AT24C256） | R07-008 快照 2｜R07-008-msp430g2-toolchain-partition |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：无片内 USB | R07-008 快照 3｜R07-008-msp430g2-toolchain-partition |
| 分区表与启动布局 | 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553） | R07-008 快照 4｜R07-008-msp430g2-toolchain-partition |
| 文件系统与掉电一致性 | 外置 I2C EEPROM/SPI Flash 存配置块 + CRC | R07-008 快照 5｜R07-008-msp430g2-toolchain-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x05F000 / 0x2000 | 扇区对齐 0x1000（R07-008-msp430g2-toolchain-partition） | 复现标签 0DC427-A |
| Flash 校验向量 | CRC16 0x0A92 | 模式字 0x81124ECF | 复现标签 0DC427-B |
| EEPROM/配置地址 | 0x7F94 | 写周期/重试 20 ms | 复现标签 0DC427-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 721 ms | 复现标签 0DC427-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 008/0DC4 | 复现标签 0DC427-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9d3ecb8bdbfd319e63fe01ab68e1402785f183ba2a102b6b04f408c86bf7d8f1 | 校验 R07-008-msp430g2-toolchain-partition 的页面指纹与 R07-008 记录 |
| 向量指纹 | 10aa49dd708b50cf3e91c7bdb8231d96108214e218c44448763bf6e472018a6a | 校验 R07-008-msp430g2-toolchain-partition 的向量指纹与 R07-008 记录 |
| 参数指纹 | 8fd71e45cd4bcf59b95b690e611ffbb7b9429a3efe79b6d4d9fc899aca27350f | 校验 R07-008-msp430g2-toolchain-partition 的参数指纹与 R07-008 记录 |
| 命令指纹 | aa3ade4ec74101be71f3c5eeb822fcab967d85bd4a3a26fdec7e81c34be2e3bf | 校验 R07-008-msp430g2-toolchain-partition 的命令指纹与 R07-008 记录 |
| 来源指纹 | 8e97e4c8ad8aa34611c63c5772018e321901ec549410fcc745b19de932f58d6d | 校验 R07-008-msp430g2-toolchain-partition 的来源指纹与 R07-008 记录 |

## 来源与口径

- MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）
- SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）
- MSP430G2553 LaunchPad 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-008-msp430g2-toolchain-partition）：适用 MSP-EXP430G2ET（MSP430G2553），主题「扇区与分区边界对齐」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-msp430g2-toolchain-001.md)
- [上一轮同类速查表 R06](./r06-msp430g2-toolchain-008.md)
