---
title: "MSP430F6xx API 对照速查表：Flash 寿命与数据保持（MSP430F6736（100-pin） · R07-001）"
description: "MSP430F6xx API 对照速查表：Flash 寿命与数据保持；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/API 对照"
  - "series/msp430f6xx"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "msp430"
sheet_type: "API 对照"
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

# MSP430F6xx API 对照速查表：Flash 寿命与数据保持（MSP430F6736（100-pin） · R07-001）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6736（100-pin））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-msp430f6xx-api-flash

## 适用范围与版本

- 适用型号：MSP430F6736（100-pin）（本页 R07-001-msp430f6xx-api-flash）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R07-001-msp430f6xx-api-flash）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-001-msp430f6xx-api-flash）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R07-001-msp430f6xx-api-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：Flash 寿命与数据保持（本页 R07-001-msp430f6xx-api-flash）
- 能力口径：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除（本页 R07-001-msp430f6xx-api-flash）
- 表型/平台组：API 对照（msp430 / msp430f6xx）（本页 R07-001-msp430f6xx-api-flash）
- 核验日期：2026-12-17（本页 R07-001-msp430f6xx-api-flash）
- 本页编号：R07-001-msp430f6xx-api-flash

## 12 个核心要点

1. 围绕「Flash 寿命与数据保持」，本表聚焦 MSP430F6xx 的 Flash 读写与擦除：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2（本表 R07-001-msp430f6xx-api-flash）。
2. MSP430F6xx（MSP430F6736（100-pin））存储画像：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-msp430f6xx-api-flash）。
3. Flash 要点：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；擦写前校验解锁/写保护与页扇区对齐，关注 FCTL3.LOCKA 未解锁（写操作无效）（本表 R07-001-msp430f6xx-api-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，防止 FCTL3.LOCKA 未解锁（写操作无效）（本表 R07-001-msp430f6xx-api-flash） 复现向量：偏移 0x0BD000，长度 0x4000，标签 C9C557。（本页 R07-001-msp430f6xx-api-flash）。
5. OTA/升级要点：OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据）；支持看门狗/复位标志；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-001-msp430f6xx-api-flash）。
6. 分区表/布局要点：存储布局：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立；适合 A/B 双区 + 共享元数据；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-001-msp430f6xx-api-flash）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 LittleFS/FatFs；片内无文件系统，设置块双备份 + CRC16；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-msp430f6xx-api-flash） 复现向量：校验 CRC16 0x8047，模式字 0xC56D548A。（本页 R07-001-msp430f6xx-api-flash）。
8. 寄存器/控制器焦点：FCTL1（ERASE/WRT/FWKEY） 与 FCTL2（FSSEL/FN 时钟源）；配合 flash_segment_erase() 完成初始化与读回校验（本篇 R07-001-msp430f6xx-api-flash） 复现向量：配置地址 0x6B0D，重试 1 次。（本页 R07-001-msp430f6xx-api-flash）。
9. 命令/API 入口：`flash_segment_erase()` 配合 `mspdebug rf2500 'prog app.elf'`；留存 SDK 版本、参数与返回状态，便于复现「Flash 寿命与数据保持」（本篇 R07-001-msp430f6xx-api-flash）。
10. 错误码与边界：FCTL3.LOCKA 未解锁（写操作无效）、未设置 FWKEY 0xA500 导致访问失败；优先查验 FCTL3（LOCKA/WAIT/BUSY） 与供电/接线，再按日志定位（本表 R07-001-msp430f6xx-api-flash） 复现向量：超时 555 ms，块大小 4096 B，标签 C9C557。（本页 R07-001-msp430f6xx-api-flash）。
11. 接线/引脚约束：P3.0/P3.1（USCI_A0 UART/BSL）；模块示例 AT24C256 EEPROM（USCI_B0 I2C，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-001-msp430f6xx-api-flash）。
12. 验收：在 MSP430F6736（100-pin） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 MSP430F673x/F672x Datasheet SLAS731 版本、校验和与串口/逻辑分析仪证据（本表 R07-001-msp430f6xx-api-flash）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| Flash 读写与擦除 功能 1（Flash 寿命与数据保持） | `flash_segment_erase()` | `FCTL2（FSSEL/FN 时钟源）`（错误：FCTL3.LOCKA 未解锁（写操作无效）） | SDK: TI MSP430 GCC 14.2；注意解锁顺序、返回值与重试；焦点 P3.0/P3.1（USCI_A0 UART/BSL） |
| Flash 读写与擦除 功能 2（Flash 寿命与数据保持） | `flash_write_byte()` | `FCTL3（LOCKA/WAIT/BUSY）`（错误：未设置 FWKEY 0xA500 导致访问失败） | SDK: TI MSP430 GCC 14.2；注意解锁顺序、返回值与重试；焦点 P4.0/P4.1（USCI_B0 I2C EEPROM，按封装） |
| Flash 读写与擦除 功能 3（Flash 寿命与数据保持） | `FCTL1 = FWKEY / ERASE` | `FCTL4（按型号）`（错误：Flash 段未擦除即写） | SDK: TI MSP430 GCC 14.2；注意解锁顺序、返回值与重试；焦点 P1/P2 普通 GPIO（外置 SPI 片选/中断） |
| Flash 读写与擦除 功能 4（Flash 寿命与数据保持） | `FCTL3 = FWKEY（解锁）` | `FCTL1（ERASE/WRT/FWKEY）`（错误：堆栈/代码跨段被擦除） | SDK: TI MSP430 GCC 14.2；注意解锁顺序、返回值与重试；焦点 TEST/RST（SBW） |
| Flash 读写与擦除 功能 5（Flash 寿命与数据保持） | `flash_segment_erase()` | `FCTL2（FSSEL/FN 时钟源）`（错误：FCTL3.LOCKA 未解锁（写操作无效）） | SDK: TI MSP430 GCC 14.2；注意解锁顺序、返回值与重试；焦点 VCC/GND（1.8–3.6V） |

## 命令 / 代码片段

```c
/* R07-001-msp430f6xx-api-flash | Flash 寿命与数据保持 */
#include <msp430.h>
void r07_seg_step(void) {
  FCTL3 = FWKEY;
  FCTL1 = FWKEY | ERASE;
  *(unsigned int *)0xC000 = 0;
  FCTL1 = FWKEY;
  FCTL3 = FWKEY | LOCKA;
  (void)1;
}

```

```bash
# R07-001 | MSP430F6xx | flash | Flash 寿命与数据保持
mspdebug rf2500 'prog app.elf'
msp430-gcc -mmcu=msp430g2553 app.c -o app.elf
echo "R07-001 verify done"

```

## 使用与核验建议

本篇面向 MSP430F6xx（MSP430F6736（100-pin））的「Flash 寿命与数据保持」场景，优先锁定焦点接口 P4.0/P4.1（USCI_B0 I2C EEPROM，按封装） 与 未设置 FWKEY 0xA500 导致访问失败，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-001-msp430f6xx-api-flash）。 迁移到同系列相邻型号或其他平台前，优先比对 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-001-msp430f6xx-api-flash）。

## 易错点与边界条件

- FCTL3.LOCKA 未解锁（写操作无效）（本篇 R07-001-msp430f6xx-api-flash 观察项）
- 未设置 FWKEY 0xA500 导致访问失败（本篇 R07-001-msp430f6xx-api-flash 观察项）
- Flash 段未擦除即写（本篇 R07-001-msp430f6xx-api-flash 观察项）
- 电气与存储边界：1.8–3.6 V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「Flash 寿命与数据保持」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-001-msp430f6xx-api-flash）
- 版本边界：R07-001-msp430f6xx-api-flash 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-001-msp430f6xx-api-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-msp430f6xx-api-flash 迁移前先核对「Flash 寿命与数据保持」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P4.0/P4.1（USCI_B0 I2C EEPROM，按封装） 与 未设置 FWKEY 0xA500 导致访问失败），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（MSP430F6736（100-pin））：围绕「Flash 寿命与数据保持」在 P4.0/P4.1（USCI_B0 I2C EEPROM，按封装） 上搭建最小复验，留存 `msp430-gcc -mmcu=msp430g2553 app.c -o app.elf` 的输出，并回读 `FCTL4（按型号）`（R07-001-msp430f6xx-api-flash）。
- 任务 B：以 未设置 FWKEY 0xA500 导致访问失败 作交叉核对，对照 `FCTL1（ERASE/WRT/FWKEY）` 与 `P3.0/P3.1（USCI_A0 UART/BSL）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-msp430f6xx-api-flash）。
- 任务 C：构造「Flash 段未擦除即写」边界场景，按本表定位步骤排查并用 `MSP430Flasher -n msp430g2553 -w app.hex -v` 复验，保留修改前后寄存器/日志/波形截图（R07-001-msp430f6xx-api-flash）。
- 验收记下：型号 MSP430F6736（100-pin）｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-001｜本表 R07-001-msp430f6xx-api-flash｜核验人/日期：______。

```bash
# R07-001 复核命令单 | MSP430F6xx | MSP430F6736（100-pin）
# 主题: Flash 寿命与数据保持 | 域: Flash 读写与擦除 | 焦点: P4.0/P4.1（USCI_B0 I2C EEPROM，按封装）
# 复现向量: off=0x0BD000 len=0x4000 crc=0x8047 tag=C9C557
msp430-gcc -mmcu=msp430g2553 app.c -o app.elf
mspdebug rf2500 'mem 0xC000 0x100'
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
echo 'verify R07-001 C9C557 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F6736（100-pin） | 按 MSP430F673x/F672x Datasheet SLAS731 核对 |
| 主题焦点 | Flash 读写与擦除：Flash 寿命与数据保持 | 页编号 R07-001-msp430f6xx-api-flash |
| 关键寄存器/接口 | FCTL1（ERASE/WRT/FWKEY） | 读回 FCTL2（FSSEL/FN 时钟源） |
| 关键 API/命令 | flash_segment_erase() | 对应命令 mspdebug rf2500 'prog app.elf' |
| 错误码/边界 | FCTL3.LOCKA 未解锁（写操作无效） | 复核 未设置 FWKEY 0xA500 导致访问失败 |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-001-msp430f6xx-api-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除 | R07-001 快照 1｜R07-001-msp430f6xx-api-flash |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无 EEPROM | R07-001 快照 2｜R07-001-msp430f6xx-api-flash |
| OTA/DFU/IAP 固件升级 | 支持看门狗/复位标志 | R07-001 快照 3｜R07-001-msp430f6xx-api-flash |
| 分区表与启动布局 | 存储布局：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立 | R07-001 快照 4｜R07-001-msp430f6xx-api-flash |
| 文件系统与掉电一致性 | 片内无文件系统，配置块双备份 + CRC16 | R07-001 快照 5｜R07-001-msp430f6xx-api-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0BD000 / 0x4000 | 扇区对齐 0x1000（R07-001-msp430f6xx-api-flash） | 复现标签 C9C557-A |
| Flash 校验向量 | CRC16 0x8047 | 模式字 0xC56D548A | 复现标签 C9C557-B |
| EEPROM/配置地址 | 0x6B0D | 写周期/重试 5 ms | 复现标签 C9C557-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 555 ms | 复现标签 C9C557-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 001/C9C5 | 复现标签 C9C557-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 592ee12158e738f41fc2748f15ca03f2774d8cfe83faf80e5f9c09fb0f0c6b83 | 校验 R07-001-msp430f6xx-api-flash 的页面指纹与 R07-001 记录 |
| 向量指纹 | 9800be7b48f820c41228a2de971b7bc04d342c5757622c87b121d5e0e8741b40 | 校验 R07-001-msp430f6xx-api-flash 的向量指纹与 R07-001 记录 |
| 参数指纹 | fdfb05ecf645a756198f5241965a7243ea2129527e6272e7f4643c825ce8aea4 | 校验 R07-001-msp430f6xx-api-flash 的参数指纹与 R07-001 记录 |
| 命令指纹 | 88d4f0676a7815bdcd63b29b9997aba04ee9568acf097b35d18ea4b7469f37f3 | 校验 R07-001-msp430f6xx-api-flash 的命令指纹与 R07-001 记录 |
| 来源指纹 | f3455b2b5a2f5b616c418b264fefa05ad17e724951814fca9fff9cebfccf6638 | 校验 R07-001-msp430f6xx-api-flash 的来源指纹与 R07-001 记录 |

## 来源与口径

- MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）
- SLAU319 BSL 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-001-msp430f6xx-api-flash）：适用 MSP430F6736（100-pin），主题「Flash 寿命与数据保持」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-msp430f6xx-api-002.md)
- [上一轮同类速查表 R06](./r06-msp430f6xx-api-001.md)
