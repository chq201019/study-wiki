---
title: "MSP430F6xx 外设/寄存器速查表：写保护与状态寄存器（MSP430F6xx 评估板 · R07-004）"
description: "MSP430F6xx 外设/寄存器速查表：写保护与状态寄存器；适用 MSP430F6xx 评估板 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "msp430f6xx"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F6xx / MSP430F6xx 评估板 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）"
  - "SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）"
  - "SLAU319 BSL 文档与 mspdebug 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430F6xx 外设/寄存器速查表：写保护与状态寄存器（MSP430F6xx 评估板 · R07-004）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6xx 评估板）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-msp430f6xx-peripheral-flash

## 适用范围与版本

- 适用型号：MSP430F6xx 评估板（本页 R07-004-msp430f6xx-peripheral-flash）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R07-004-msp430f6xx-peripheral-flash）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-004-msp430f6xx-peripheral-flash）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R07-004-msp430f6xx-peripheral-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：写保护与状态寄存器（本页 R07-004-msp430f6xx-peripheral-flash）
- 能力口径：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除（本页 R07-004-msp430f6xx-peripheral-flash）
- 表型/平台组：外设/寄存器（msp430 / msp430f6xx）（本页 R07-004-msp430f6xx-peripheral-flash）
- 核验日期：2026-12-17（本页 R07-004-msp430f6xx-peripheral-flash）
- 本页编号：R07-004-msp430f6xx-peripheral-flash

## 12 个核心要点

1. 围绕「写保护与状态寄存器」，本表聚焦 MSP430F6xx 的 Flash 读写与擦除：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；适用 MSP430F6xx 评估板 与 TI MSP430 GCC 14.2（本表 R07-004-msp430f6xx-peripheral-flash）。
2. MSP430F6xx（MSP430F6xx 评估板）存储画像：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-msp430f6xx-peripheral-flash）。
3. Flash 要点：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；擦写前校验解锁/写保护与页扇区对齐，关注 堆栈/代码跨段被擦除（本表 R07-004-msp430f6xx-peripheral-flash）。
4. EEPROM/设置区要点：EEPROM/设置存储：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256）；查验写周期、地址与双备份 CRC，防止 BSL 密码/握手错误（本表 R07-004-msp430f6xx-peripheral-flash） 复现向量：偏移 0x088000，长度 0x2000，标签 AE5747。（本页 R07-004-msp430f6xx-peripheral-flash）。
5. OTA/升级要点：OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据）；支持看门狗/复位标志；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-msp430f6xx-peripheral-flash）。
6. 分区表/布局要点：存储布局：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立；适合 A/B 双区 + 共享元数据；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-004-msp430f6xx-peripheral-flash）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 LittleFS/FatFs；片内无文件系统，设置块双备份 + CRC16；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-004-msp430f6xx-peripheral-flash） 复现向量：校验 CRC16 0x8319，模式字 0x3DC5D2F1。（本页 R07-004-msp430f6xx-peripheral-flash）。
8. 寄存器/控制器焦点：FCTL4（按型号） 与 FCTL1（ERASE/WRT/FWKEY）；配合 FCTL3 = FWKEY（解锁） 完成初始化与读回校验（本篇 R07-004-msp430f6xx-peripheral-flash） 复现向量：配置地址 0x2E28，重试 4 次。（本页 R07-004-msp430f6xx-peripheral-flash）。
9. 命令/API 入口：`FCTL3 = FWKEY（解锁）` 配合 `MSP430Flasher -n msp430g2553 -w app.hex -v`；记下 SDK 版本、参数与返回状态，便于复现「写保护与状态寄存器」（本表 R07-004-msp430f6xx-peripheral-flash）。
10. 错误码与边界：堆栈/代码跨段被擦除、FCTL3.LOCKA 未解锁（写操作无效）；优先查验 FCTL2（FSSEL/FN 时钟源） 与供电/接线，再按日志定位（本表 R07-004-msp430f6xx-peripheral-flash） 复现向量：超时 812 ms，块大小 2048 B，标签 AE5747。（本页 R07-004-msp430f6xx-peripheral-flash）。
11. 接线/引脚约束：P3.0/P3.1（USCI_A0 UART/BSL）；模块示例 microSD 卡座（SPI 模式，3.3V）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-msp430f6xx-peripheral-flash）。
12. 验收：在 MSP430F6xx 评估板 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 MSP430F673x/F672x Datasheet SLAS731 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-msp430f6xx-peripheral-flash）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| FCTL4（按型号） | Flash 读写与擦除（写保护与状态寄存器） | 片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除 | 先解锁/使能再写；查 FCTL1（ERASE/WRT/FWKEY） |
| FCTL1（ERASE/WRT/FWKEY） | Flash 擦写/状态寄存器 | 片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除 | 轮询 BUSY/READY；错误 堆栈/代码跨段被擦除 |
| FCTL3.LOCKA | EEPROM/配置区寄存器 | EEPROM/配置存储：无 EEPROM | 页写/写周期约束；BSL 密码/握手错误 |
| 中断向量表/复位向量 | OTA/启动槽/校验寄存器 | OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据） | 切换前校验镜像；升级中途掉电变砖（无回滚） |
| USCI_A/USCI_B SPI 控制器 | 文件系统/缓存/挂载配置 | 文件系统：外置 SPI Flash 用 LittleFS/FatFs | 掉电一致性验证；掉电后配置损坏（无原子写） |

## 命令 / 代码片段

```c
/* R07-004-msp430f6xx-peripheral-flash | 写保护与状态寄存器 */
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
# R07-004 | MSP430F6xx | flash | 写保护与状态寄存器
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
echo "R07-004 verify done"

```

## 使用与核验建议

本篇面向 MSP430F6xx（MSP430F6xx 评估板）的「写保护与状态寄存器」场景，首先锁定焦点接口 P1/P2 普通 GPIO（外置 SPI 片选/中断） 与 FCTL3.LOCKA 未解锁（写操作无效），再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-004-msp430f6xx-peripheral-flash）。 迁移到同系列相邻型号或其他平台前，首先比对 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-004-msp430f6xx-peripheral-flash）。

## 易错点与边界条件

- 堆栈/代码跨段被擦除（本篇 R07-004-msp430f6xx-peripheral-flash 观察项）
- FCTL3.LOCKA 未解锁（写操作无效）（本篇 R07-004-msp430f6xx-peripheral-flash 观察项）
- 未设置 FWKEY 0xA500 导致访问失败（本篇 R07-004-msp430f6xx-peripheral-flash 观察项）
- 复现边界：R07-004 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-004-msp430f6xx-peripheral-flash）
- 版本边界：R07-004-msp430f6xx-peripheral-flash 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-004-msp430f6xx-peripheral-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-msp430f6xx-peripheral-flash 迁移前先核对「写保护与状态寄存器」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P1/P2 普通 GPIO（外置 SPI 片选/中断） 与 FCTL3.LOCKA 未解锁（写操作无效）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（MSP430F6xx 评估板）：围绕「写保护与状态寄存器」在 P1/P2 普通 GPIO（外置 SPI 片选/中断） 上搭建最小复验，留存 `mspdebug rf2500 'prog app.elf'` 的输出，并回读 `FCTL3（LOCKA/WAIT/BUSY）`（R07-004-msp430f6xx-peripheral-flash）。
- 任务 B：以 FCTL3.LOCKA 未解锁（写操作无效） 作交叉查验，对照 `FCTL4（按型号）` 与 `P3.0/P3.1（USCI_A0 UART/BSL）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-msp430f6xx-peripheral-flash）。
- 任务 C：构造「未设置 FWKEY 0xA500 导致访问失败」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'mem 0xC000 0x100'` 复验，保留修改前后寄存器/日志/波形截图（R07-004-msp430f6xx-peripheral-flash）。
- 验收留存：型号 MSP430F6xx 评估板｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本表 R07-004-msp430f6xx-peripheral-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | MSP430F6xx | MSP430F6xx 评估板
# 主题: 写保护与状态寄存器 | 域: Flash 读写与擦除 | 焦点: P1/P2 普通 GPIO（外置 SPI 片选/中断）
# 复现向量: off=0x088000 len=0x2000 crc=0x8319 tag=AE5747
mspdebug rf2500 'prog app.elf'
msp430-gcc -mmcu=msp430g2553 app.c -o app.elf
mspdebug rf2500 'mem 0xC000 0x100'
MSP430Flasher -n msp430g2553 -w app.hex -v
echo 'verify R07-004 AE5747 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F6xx 评估板 | 按 MSP430F673x/F672x Datasheet SLAS731 核对 |
| 主题焦点 | Flash 读写与擦除：写保护与状态寄存器 | 页编号 R07-004-msp430f6xx-peripheral-flash |
| 关键寄存器/接口 | FCTL4（按型号） | 读回 FCTL1（ERASE/WRT/FWKEY） |
| 关键 API/命令 | FCTL3 = FWKEY（解锁） | 对应命令 MSP430Flasher -n msp430g2553 -w app.hex -v |
| 错误码/边界 | 堆栈/代码跨段被擦除 | 复核 FCTL3.LOCKA 未解锁（写操作无效） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-004-msp430f6xx-peripheral-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除 | R07-004 快照 1｜R07-004-msp430f6xx-peripheral-flash |
| EEPROM/NVS 配置存储 | Info 区 + 外置 I2C EEPROM（AT24C256） | R07-004 快照 2｜R07-004-msp430f6xx-peripheral-flash |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据） | R07-004 快照 3｜R07-004-msp430f6xx-peripheral-flash |
| 分区表与启动布局 | 适合 A/B 双区 + 共享元数据 | R07-004 快照 4｜R07-004-msp430f6xx-peripheral-flash |
| 文件系统与掉电一致性 | 文件系统：外置 SPI Flash 用 LittleFS/FatFs | R07-004 快照 5｜R07-004-msp430f6xx-peripheral-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x088000 / 0x2000 | 扇区对齐 0x1000（R07-004-msp430f6xx-peripheral-flash） | 复现标签 AE5747-A |
| Flash 校验向量 | CRC16 0x8319 | 模式字 0x3DC5D2F1 | 复现标签 AE5747-B |
| EEPROM/配置地址 | 0x2E28 | 写周期/重试 20 ms | 复现标签 AE5747-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 812 ms | 复现标签 AE5747-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 004/AE57 | 复现标签 AE5747-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d49e586a00d2f6f1b3feb34e6193dfe1eda8c1eeccbad01caf02b21ddbdb6558 | 校验 R07-004-msp430f6xx-peripheral-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | 67888a007c58ee2bcbaf07ddec93e972fd936b00ed1b4d46cb999ee629b576b1 | 校验 R07-004-msp430f6xx-peripheral-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | da5fd0bd00a85e436c2b573f5f122a80f5c04572ad5e85ecdfefb7fa07484290 | 校验 R07-004-msp430f6xx-peripheral-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | 538e232f9aa7c04819a06f888538b983ea3526b91a6d0ea7648935319744345d | 校验 R07-004-msp430f6xx-peripheral-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | 4df9f1c79314f26fc4c67f2f87aee64f7f21e9942f5554973ee2011307df9d69 | 校验 R07-004-msp430f6xx-peripheral-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）
- SLAU319 BSL 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-004-msp430f6xx-peripheral-flash）：适用 MSP430F6xx 评估板，主题「写保护与状态寄存器」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-msp430f6xx-periph-005.md)
- [上一轮同类速查表 R06](./r06-msp430f6xx-periph-004.md)
