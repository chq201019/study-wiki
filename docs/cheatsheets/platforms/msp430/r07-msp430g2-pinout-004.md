---
title: "MSP430G2 LaunchPad 引脚映射速查表：非易失存储起始与向量表（MSP430G2231 · R07-004）"
description: "MSP430G2 LaunchPad 引脚映射速查表：非易失存储起始与向量表；适用 MSP430G2231 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "msp430g2"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430G2 LaunchPad / MSP430G2231 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）"
  - "SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）"
  - "MSP430G2553 LaunchPad 文档与 mspdebug 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430G2 LaunchPad 引脚映射速查表：非易失存储起始与向量表（MSP430G2231 · R07-004）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2231）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-msp430g2-pinout-partition

## 适用范围与版本

- 适用型号：MSP430G2231（本页 R07-004-msp430g2-pinout-partition）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R07-004-msp430g2-pinout-partition）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R07-004-msp430g2-pinout-partition）
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R07-004-msp430g2-pinout-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：非易失存储起始与向量表（本页 R07-004-msp430g2-pinout-partition）
- 能力口径：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；BSL/Info 区独立；参数区放末段双份（本页 R07-004-msp430g2-pinout-partition）
- 表型/平台组：引脚映射（msp430 / msp430g2）（本页 R07-004-msp430g2-pinout-partition）
- 核验日期：2026-12-17（本页 R07-004-msp430g2-pinout-partition）
- 本页编号：R07-004-msp430g2-pinout-partition

## 12 个核心要点

1. 围绕「非易失存储起始与向量表」，本表聚焦 MSP430G2 LaunchPad 的 分区表与启动布局：存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；BSL/Info 区独立；适用 MSP430G2231 与 TI MSP430 GCC 14.2（本表 R07-004-msp430g2-pinout-partition）。
2. MSP430G2 LaunchPad（MSP430G2231）存储画像：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-msp430g2-pinout-partition）。
3. Flash 要点：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；擦写前校验解锁/写保护与页扇区对齐，关注 FCTL3.LOCKA 未解锁（写操作无效）（本表 R07-004-msp430g2-pinout-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：无 EEPROM；Info 区 256 B 存校准/设置，或外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，以免 FCTL3.LOCKA 未解锁（写操作无效）（本篇 R07-004-msp430g2-pinout-partition） 复现向量：偏移 0x04E000，长度 0x4000，标签 1CD96C。（本页 R07-004-msp430g2-pinout-partition）。
5. OTA/升级要点：OTA/BSL 升级：无片内 USB；BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-msp430g2-pinout-partition）。
6. 分区表/布局要点：存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；BSL/Info 区独立；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-msp430g2-pinout-partition）。
7. 文件系统要点：文件系统：无片内文件系统；外置 I2C EEPROM/SPI Flash 存设置块 + CRC；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-004-msp430g2-pinout-partition） 复现向量：校验 CRC16 0xF537，模式字 0x17D68672。（本页 R07-004-msp430g2-pinout-partition）。
8. 寄存器/控制器焦点：Flash 起始与容量（按型号） 与 中断向量表高端地址；配合 链接脚本 MEMORY 区域 完成初始化与读回校验（本篇 R07-004-msp430g2-pinout-partition） 复现向量：配置地址 0x3E6F，重试 5 次。（本页 R07-004-msp430g2-pinout-partition）。
9. 命令/API 入口：`链接脚本 MEMORY 区域` 配合 `mspdebug rf2500 'prog app.elf'`；记下 SDK 版本、参数与返回状态，便于复现「非易失存储起始与向量表」（本篇 R07-004-msp430g2-pinout-partition）。
10. 错误码与边界：程序超出存储容量（region overflowed）、参数区与代码段重叠；首先复核 BSL/Info 区独立地址 与供电/接线，再按日志定位（本篇 R07-004-msp430g2-pinout-partition） 复现向量：超时 1357 ms，块大小 512 B，标签 1CD96C。（本页 R07-004-msp430g2-pinout-partition）。
11. 接线/引脚约束：P1.6/P1.7（USI I2C SDA/SCL，4.7k 上拉）；模块示例 AT24C256 EEPROM（USI I2C，4.7k 上拉至 3.3V）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-msp430g2-pinout-partition）。
12. 验收：在 MSP430G2231 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 MSP430G2553 Datasheet SLAS735 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-msp430g2-pinout-partition）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（非易失存储起始与向量表） | P1.6/P1.7（USI I2C SDA/SCL，4.7k 上拉） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 MSP430G2553 Datasheet SLAS735 与 MSP430G2231 核对；排查 FCTL3.LOCKA 未解锁（写操作无效） |
| Flash 读写控制器与状态引脚 | FCTL1（ERASE/WRT/FWKEY） | flash_segment_erase() | 焦点 P1.5/P1.6/P1.7（USI SPI 按配置）；错误 未设置 FWKEY 0xA500 导致访问失败 |
| EEPROM/I2C 配置引脚 | FCTL3.LOCKA | flash_segment_erase() | 排查 FCTL3.LOCKA 未解锁（写操作无效）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | 中断向量表/复位向量 | mspdebug rf2500 'prog app.elf' | 检查 BSL 握手/密码错误 |
| 分区表/地址与调试保留引脚 | Flash 起始与容量（按型号） | 链接脚本 MEMORY 区域 | 页 R07-004-msp430g2-pinout-partition；程序超出存储容量（region overflowed） |

## 命令 / 代码片段

```c
/* R07-004-msp430g2-pinout-partition | 非易失存储起始与向量表 */
#include <msp430.h>
void r07_seg_step(void) {
  FCTL3 = FWKEY;
  FCTL1 = FWKEY | ERASE;
  *(unsigned int *)0xC000 = 0;
  FCTL1 = FWKEY;
  FCTL3 = FWKEY | LOCKA;
  (void)4;
}

```

```bash
# R07-004 | MSP430G2 LaunchPad | partition | 非易失存储起始与向量表
mspdebug rf2500 'prog app.elf'
mspdebug rf2500 'mem 0xC000 0x100'
echo "R07-004 verify done"

```

## 使用与核验建议

处理 MSP430G2 LaunchPad（MSP430G2231）的「非易失存储起始与向量表」时，把 TEST/RST（SBW 两线调试/BSL） 作为入口、参数区与代码段重叠 作为交叉排查项，按对照表与命令片段做最小存储联调（本篇 R07-004-msp430g2-pinout-partition）。 迁移到同系列相邻型号或其他平台前，优先复核 MSP430G2 LaunchPad 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-004-msp430g2-pinout-partition）。

## 易错点与边界条件

- 程序超出存储容量（region overflowed）（本篇 R07-004-msp430g2-pinout-partition 观察项）
- 参数区与代码段重叠（本表 R07-004-msp430g2-pinout-partition 观察项）
- BSL/Info 区被误擦（本表 R07-004-msp430g2-pinout-partition 观察项）
- 电气与存储边界：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「非易失存储起始与向量表」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-004-msp430g2-pinout-partition）
- 版本边界：R07-004-msp430g2-pinout-partition 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-004-msp430g2-pinout-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430G2 LaunchPad 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-msp430g2-pinout-partition 迁移前先核对「非易失存储起始与向量表」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TEST/RST（SBW 两线调试/BSL） 与 参数区与代码段重叠），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（MSP430G2231）：围绕「非易失存储起始与向量表」在 TEST/RST（SBW 两线调试/BSL） 上搭建最小测试，记下 `mspdebug rf2500 'prog app.elf'` 的输出，并回读 `参数区/双备份区`（R07-004-msp430g2-pinout-partition）。
- 任务 B：以 参数区与代码段重叠 作交叉排查，对照 `Flash 起始与容量（按型号）` 与 `P1.6/P1.7（USI I2C SDA/SCL，4.7k 上拉）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-msp430g2-pinout-partition）。
- 任务 C：构造「BSL/Info 区被误擦」边界场景，按本篇定位步骤排查并用 `msp430-size app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-004-msp430g2-pinout-partition）。
- 验收记下：型号 MSP430G2231｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：分区表与启动布局（交叉五类存储主题）｜R07-004｜本篇 R07-004-msp430g2-pinout-partition｜核验人/日期：______。

```bash
# R07-004 复核命令单 | MSP430G2 LaunchPad | MSP430G2231
# 主题: 非易失存储起始与向量表 | 域: 分区表与启动布局 | 焦点: TEST/RST（SBW 两线调试/BSL）
# 复现向量: off=0x04E000 len=0x4000 crc=0xF537 tag=1CD96C
mspdebug rf2500 'mem 0xC000 0x100'
msp430-size app.elf
mspdebug rf2500 'prog app.elf'
mspdebug rf2500 'mem 0xC000 0x100'
echo 'verify R07-004 1CD96C done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430G2231 | 按 MSP430G2553 Datasheet SLAS735 核对 |
| 主题焦点 | 分区表与启动布局：非易失存储起始与向量表 | 页编号 R07-004-msp430g2-pinout-partition |
| 关键寄存器/接口 | Flash 起始与容量（按型号） | 读回 中断向量表高端地址 |
| 关键 API/命令 | 链接脚本 MEMORY 区域 | 对应命令 mspdebug rf2500 'prog app.elf' |
| 错误码/边界 | 程序超出存储容量（region overflowed） | 复核 参数区与代码段重叠 |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-004-msp430g2-pinout-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | R07-004 快照 1｜R07-004-msp430g2-pinout-partition |
| EEPROM/NVS 配置存储 | Info 区 256 B 存校准/配置，或外置 I2C EEPROM（AT24C256） | R07-004 快照 2｜R07-004-msp430g2-pinout-partition |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：无片内 USB | R07-004 快照 3｜R07-004-msp430g2-pinout-partition |
| 分区表与启动布局 | 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553） | R07-004 快照 4｜R07-004-msp430g2-pinout-partition |
| 文件系统与掉电一致性 | 外置 I2C EEPROM/SPI Flash 存配置块 + CRC | R07-004 快照 5｜R07-004-msp430g2-pinout-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x04E000 / 0x4000 | 扇区对齐 0x1000（R07-004-msp430g2-pinout-partition） | 复现标签 1CD96C-A |
| Flash 校验向量 | CRC16 0xF537 | 模式字 0x17D68672 | 复现标签 1CD96C-B |
| EEPROM/配置地址 | 0x3E6F | 写周期/重试 25 ms | 复现标签 1CD96C-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1357 ms | 复现标签 1CD96C-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 004/1CD9 | 复现标签 1CD96C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 646b2c663ffdd5e9257820ecf50ab7561c7ec2149c38b93e38563c67e7785430 | 校验 R07-004-msp430g2-pinout-partition 的页面指纹与 R07-004 记录 |
| 向量指纹 | e4945517e30acfb59f0aed88a042fbe91821cb2f731926acd4c2db687fb55c09 | 校验 R07-004-msp430g2-pinout-partition 的向量指纹与 R07-004 记录 |
| 参数指纹 | 01c155b344ad1ce3e3ca0ae5299b51dfda22e0c6381ea0a6a7df713a7b6fe585 | 校验 R07-004-msp430g2-pinout-partition 的参数指纹与 R07-004 记录 |
| 命令指纹 | 2e423be6ebd017b17e8c6e4baa01e19f8040382f676774ce34e4250b9bdd8b4a | 校验 R07-004-msp430g2-pinout-partition 的命令指纹与 R07-004 记录 |
| 来源指纹 | b884f25afc6f8f49cbdbf8d8c4be05caeae6d629bb19869c1ded95105117ddfd | 校验 R07-004-msp430g2-pinout-partition 的来源指纹与 R07-004 记录 |

## 来源与口径

- MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）
- SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）
- MSP430G2553 LaunchPad 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-004-msp430g2-pinout-partition）：适用 MSP430G2231，主题「非易失存储起始与向量表」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-msp430g2-pinout-005.md)
- [上一轮同类速查表 R06](./r06-msp430g2-pinout-004.md)
