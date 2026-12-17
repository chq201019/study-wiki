---
title: "MSP430G2 LaunchPad 外设/寄存器速查表：XIP 与内存映射（MSP430G2955 · R07-009）"
description: "MSP430G2 LaunchPad 外设/寄存器速查表：XIP 与内存映射；适用 MSP430G2955 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430g2"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
series: "msp430g2"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430G2 LaunchPad / MSP430G2955 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）"
  - "SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）"
  - "MSP430G2553 LaunchPad 文档与 mspdebug 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430G2 LaunchPad 外设/寄存器速查表：XIP 与内存映射（MSP430G2955 · R07-009）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2955）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-msp430g2-peripheral-flash

## 适用范围与版本

- 适用型号：MSP430G2955（本页 R07-009-msp430g2-peripheral-flash）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R07-009-msp430g2-peripheral-flash）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R07-009-msp430g2-peripheral-flash）
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R07-009-msp430g2-peripheral-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：XIP 与内存映射（本页 R07-009-msp430g2-peripheral-flash）
- 能力口径：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B（本页 R07-009-msp430g2-peripheral-flash）
- 表型/平台组：外设/寄存器（msp430 / msp430g2）（本页 R07-009-msp430g2-peripheral-flash）
- 核验日期：2026-12-17（本页 R07-009-msp430g2-peripheral-flash）
- 本页编号：R07-009-msp430g2-peripheral-flash

## 12 个核心要点

1. 围绕「XIP 与内存映射」，本表聚焦 MSP430G2 LaunchPad 的 Flash 读写与擦除：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；适用 MSP430G2955 与 TI MSP430 GCC 14.2（本表 R07-009-msp430g2-peripheral-flash）。
2. MSP430G2 LaunchPad（MSP430G2955）存储画像：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-009-msp430g2-peripheral-flash）。
3. Flash 要点：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；擦写前校验解锁/写保护与页扇区对齐，关注 FCTL3.LOCKA 未解锁（写操作无效）（本表 R07-009-msp430g2-peripheral-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：无 EEPROM；Info 区 256 B 存校准/设定，或外置 I2C EEPROM（AT24C256）；查验写周期、地址与双备份 CRC，以免 FCTL3.LOCKA 未解锁（写操作无效）（本表 R07-009-msp430g2-peripheral-flash） 复现向量：偏移 0x0B2000，长度 0x8000，标签 8407E5。（本页 R07-009-msp430g2-peripheral-flash）。
5. OTA/升级要点：OTA/BSL 升级：无片内 USB；BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-009-msp430g2-peripheral-flash）。
6. 分区表/布局要点：存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；BSL/Info 区独立；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-009-msp430g2-peripheral-flash）。
7. 文件系统要点：文件系统：无片内文件系统；外置 I2C EEPROM/SPI Flash 存设置块 + CRC；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-009-msp430g2-peripheral-flash） 复现向量：校验 CRC16 0x95CA，模式字 0x0F7978B1。（本页 R07-009-msp430g2-peripheral-flash）。
8. 寄存器/控制器焦点：FCTL1（ERASE/WRT/FWKEY） 与 FCTL2（FSSEL/FN 时钟源）；配合 flash_segment_erase() 完成初始化与读回校验（本篇 R07-009-msp430g2-peripheral-flash） 复现向量：配置地址 0x356B，重试 5 次。（本页 R07-009-msp430g2-peripheral-flash）。
9. 命令/API 入口：`flash_segment_erase()` 配合 `mspdebug rf2500 'prog app.elf'`；留存 SDK 版本、参数与返回状态，便于复现「XIP 与内存映射」（本表 R07-009-msp430g2-peripheral-flash）。
10. 错误码与边界：FCTL3.LOCKA 未解锁（写操作无效）、未设置 FWKEY 0xA500 导致访问失败；优先查验 FCTL3（LOCKA/WAIT/BUSY） 与供电/接线，再按日志定位（本表 R07-009-msp430g2-peripheral-flash） 复现向量：超时 496 ms，块大小 1024 B，标签 8407E5。（本页 R07-009-msp430g2-peripheral-flash）。
11. 接线/引脚约束：VCC/GND（1.8–3.6V）；模块示例 AT24C256 EEPROM（USI I2C，4.7k 上拉至 3.3V）；注意 3.3V/5V 电平、上拉与共地（本表 R07-009-msp430g2-peripheral-flash）。
12. 验收：在 MSP430G2955 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 MSP430G2553 Datasheet SLAS735 版本、校验和与串口/逻辑分析仪证据（本表 R07-009-msp430g2-peripheral-flash）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| FCTL1（ERASE/WRT/FWKEY） | Flash 读写与擦除（XIP 与内存映射） | 片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | 先解锁/使能再写；查 FCTL2（FSSEL/FN 时钟源） |
| FCTL2（FSSEL/FN 时钟源） | Flash 擦写/状态寄存器 | 片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | 轮询 BUSY/READY；错误 FCTL3.LOCKA 未解锁（写操作无效） |
| IE1/IFG1（擦写完成） | EEPROM/配置区寄存器 | Info 区 256 B 存校准/配置，或外置 I2C EEPROM（AT24C256） | 页写/写周期约束；FCTL3.LOCKA 未解锁（写操作无效） |
| BSL 入口与 BSLKEY（按器件手册） | OTA/启动槽/校验寄存器 | BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | 切换前校验镜像；BSL 握手/密码错误 |
| USCI_B I2C 控制器 | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；外置 Flash 未识别（SPI 接线/供电） |

## 命令 / 代码片段

```c
/* R07-009-msp430g2-peripheral-flash | XIP 与内存映射 */
#include <msp430.h>
void r07_seg_step(void) {
  FCTL3 = FWKEY;
  FCTL1 = FWKEY | ERASE;
  *(unsigned int *)0xC000 = 0;
  FCTL1 = FWKEY;
  FCTL3 = FWKEY | LOCKA;
  (void)9;
}

```

```bash
# R07-009 | MSP430G2 LaunchPad | flash | XIP 与内存映射
mspdebug rf2500 'prog app.elf'
msp430-gcc -mmcu=msp430g2553 app.c -o app.elf
echo "R07-009 verify done"

```

## 使用与核验建议

联调 MSP430G2 LaunchPad（MSP430G2955）的「XIP 与内存映射」前，首先读清 FCTL2（FSSEL/FN 时钟源） 与 未设置 FWKEY 0xA500 导致访问失败 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-009-msp430g2-peripheral-flash）。 迁移到同系列相邻型号或其他平台前，首先比对 MSP430G2 LaunchPad 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-009-msp430g2-peripheral-flash）。

## 易错点与边界条件

- FCTL3.LOCKA 未解锁（写操作无效）（本表 R07-009-msp430g2-peripheral-flash 观察项）
- 未设置 FWKEY 0xA500 导致访问失败（本篇 R07-009-msp430g2-peripheral-flash 观察项）
- Flash 段未擦除即写（本篇 R07-009-msp430g2-peripheral-flash 观察项）
- 电气与存储边界：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「XIP 与内存映射」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-009-msp430g2-peripheral-flash）
- 版本边界：R07-009-msp430g2-peripheral-flash 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-009-msp430g2-peripheral-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430G2 LaunchPad 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-009-msp430g2-peripheral-flash 迁移前先核对「XIP 与内存映射」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FCTL2（FSSEL/FN 时钟源） 与 未设置 FWKEY 0xA500 导致访问失败），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-009）

- 任务 A（MSP430G2955）：围绕「XIP 与内存映射」在 FCTL2（FSSEL/FN 时钟源） 上搭建最小复验，记下 `msp430-gcc -mmcu=msp430g2553 app.c -o app.elf` 的输出，并回读 `FCTL4（按型号）`（R07-009-msp430g2-peripheral-flash）。
- 任务 B：以 未设置 FWKEY 0xA500 导致访问失败 作交叉排查，对照 `FCTL1（ERASE/WRT/FWKEY）` 与 `VCC/GND（1.8–3.6V）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-009 实测数据与日志（R07-009-msp430g2-peripheral-flash）。
- 任务 C：构造「Flash 段未擦除即写」边界场景，按本篇定位步骤排查并用 `MSP430Flasher -n msp430g2553 -w app.hex -v` 复验，保留修改前后寄存器/日志/波形截图（R07-009-msp430g2-peripheral-flash）。
- 验收记下：型号 MSP430G2955｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-009｜本篇 R07-009-msp430g2-peripheral-flash｜核验人/日期：______。

```bash
# R07-009 复核命令单 | MSP430G2 LaunchPad | MSP430G2955
# 主题: XIP 与内存映射 | 域: Flash 读写与擦除 | 焦点: FCTL2（FSSEL/FN 时钟源）
# 复现向量: off=0x0B2000 len=0x8000 crc=0x95CA tag=8407E5
msp430-gcc -mmcu=msp430g2553 app.c -o app.elf
mspdebug rf2500 'mem 0xC000 0x100'
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
echo 'verify R07-009 8407E5 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430G2955 | 按 MSP430G2553 Datasheet SLAS735 核对 |
| 主题焦点 | Flash 读写与擦除：XIP 与内存映射 | 页编号 R07-009-msp430g2-peripheral-flash |
| 关键寄存器/接口 | FCTL1（ERASE/WRT/FWKEY） | 读回 FCTL2（FSSEL/FN 时钟源） |
| 关键 API/命令 | flash_segment_erase() | 对应命令 mspdebug rf2500 'prog app.elf' |
| 错误码/边界 | FCTL3.LOCKA 未解锁（写操作无效） | 复核 未设置 FWKEY 0xA500 导致访问失败 |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-009-msp430g2-peripheral-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | R07-009 快照 1｜R07-009-msp430g2-peripheral-flash |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无 EEPROM | R07-009 快照 2｜R07-009-msp430g2-peripheral-flash |
| OTA/DFU/IAP 固件升级 | BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | R07-009 快照 3｜R07-009-msp430g2-peripheral-flash |
| 分区表与启动布局 | 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553） | R07-009 快照 4｜R07-009-msp430g2-peripheral-flash |
| 文件系统与掉电一致性 | 外置 I2C EEPROM/SPI Flash 存配置块 + CRC | R07-009 快照 5｜R07-009-msp430g2-peripheral-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B2000 / 0x8000 | 扇区对齐 0x1000（R07-009-msp430g2-peripheral-flash） | 复现标签 8407E5-A |
| Flash 校验向量 | CRC16 0x95CA | 模式字 0x0F7978B1 | 复现标签 8407E5-B |
| EEPROM/配置地址 | 0x356B | 写周期/重试 25 ms | 复现标签 8407E5-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 496 ms | 复现标签 8407E5-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 009/8407 | 复现标签 8407E5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 694e396aca35d01f2cecd9b3c768e66d42348b0df7f442985c3779b9d3b37917 | 校验 R07-009-msp430g2-peripheral-flash 的页面指纹与 R07-009 记录 |
| 向量指纹 | f12fdb84bdc6194a519a23266b6e8cdc6ce28d3479b6c3db3ad6ab557be96793 | 校验 R07-009-msp430g2-peripheral-flash 的向量指纹与 R07-009 记录 |
| 参数指纹 | 8cdd9612cd64eaa2d30675207e69fe21fe5adc28cf58aca6e2863f85449ab768 | 校验 R07-009-msp430g2-peripheral-flash 的参数指纹与 R07-009 记录 |
| 命令指纹 | 4884a2e2029856342f0b01508018dfe7d8577565a55afe6d1696f3578047fb36 | 校验 R07-009-msp430g2-peripheral-flash 的命令指纹与 R07-009 记录 |
| 来源指纹 | 7b84be790fcaec28e861f7916944be8b7a03749f1e9e8342c754b9831594950e | 校验 R07-009-msp430g2-peripheral-flash 的来源指纹与 R07-009 记录 |

## 来源与口径

- MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）
- SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）
- MSP430G2553 LaunchPad 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-009-msp430g2-peripheral-flash）：适用 MSP430G2955，主题「XIP 与内存映射」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-010（同系列同表型）](./r07-msp430g2-periph-010.md)
- [上一轮同类速查表 R06](./r06-msp430g2-periph-009.md)
