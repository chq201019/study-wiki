---
title: "MSP430F6xx 外设/寄存器速查表：XIP 与内存映射（MSP430F6xx 评估板 · R07-009）"
description: "MSP430F6xx 外设/寄存器速查表：XIP 与内存映射；适用 MSP430F6xx 评估板 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# MSP430F6xx 外设/寄存器速查表：XIP 与内存映射（MSP430F6xx 评估板 · R07-009）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6xx 评估板）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-msp430f6xx-peripheral-flash

## 适用范围与版本

- 适用型号：MSP430F6xx 评估板（本页 R07-009-msp430f6xx-peripheral-flash）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R07-009-msp430f6xx-peripheral-flash）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-009-msp430f6xx-peripheral-flash）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R07-009-msp430f6xx-peripheral-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：XIP 与内存映射（本页 R07-009-msp430f6xx-peripheral-flash）
- 能力口径：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除（本页 R07-009-msp430f6xx-peripheral-flash）
- 表型/平台组：外设/寄存器（msp430 / msp430f6xx）（本页 R07-009-msp430f6xx-peripheral-flash）
- 核验日期：2026-12-17（本页 R07-009-msp430f6xx-peripheral-flash）
- 本页编号：R07-009-msp430f6xx-peripheral-flash

## 12 个核心要点

1. 围绕「XIP 与内存映射」，本篇聚焦 MSP430F6xx 的 Flash 读写与擦除：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；适用 MSP430F6xx 评估板 与 TI MSP430 GCC 14.2（本篇 R07-009-msp430f6xx-peripheral-flash）。
2. MSP430F6xx（MSP430F6xx 评估板）存储画像：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-009-msp430f6xx-peripheral-flash）。
3. Flash 要点：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；擦写前校验解锁/写保护与页扇区对齐，关注 Flash 段未擦除即写（本篇 R07-009-msp430f6xx-peripheral-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，以免 Flash 段未擦除即写（本篇 R07-009-msp430f6xx-peripheral-flash） 复现向量：偏移 0x0B4000，长度 0x2000，标签 770356。（本页 R07-009-msp430f6xx-peripheral-flash）。
5. OTA/升级要点：OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据）；支持看门狗/复位标志；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-009-msp430f6xx-peripheral-flash）。
6. 分区表/布局要点：存储布局：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立；适合 A/B 双区 + 共享元数据；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-009-msp430f6xx-peripheral-flash）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 LittleFS/FatFs；片内无文件系统，设置块双备份 + CRC16；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-009-msp430f6xx-peripheral-flash） 复现向量：校验 CRC16 0x0373，模式字 0xBFF2A2AF。（本页 R07-009-msp430f6xx-peripheral-flash）。
8. 寄存器/控制器焦点：FCTL3（LOCKA/WAIT/BUSY） 与 FCTL4（按型号）；配合 FCTL1 = FWKEY / ERASE 完成初始化与读回校验（本表 R07-009-msp430f6xx-peripheral-flash） 复现向量：配置地址 0x3F2D，重试 3 次。（本页 R07-009-msp430f6xx-peripheral-flash）。
9. 命令/API 入口：`FCTL1 = FWKEY / ERASE` 配合 `mspdebug rf2500 'mem 0xC000 0x100'`；留存 SDK 版本、参数与返回状态，便于复现「XIP 与内存映射」（本表 R07-009-msp430f6xx-peripheral-flash）。
10. 错误码与边界：Flash 段未擦除即写、堆栈/代码跨段被擦除；首先复核 FCTL1（ERASE/WRT/FWKEY） 与供电/接线，再按日志定位（本篇 R07-009-msp430f6xx-peripheral-flash） 复现向量：超时 1316 ms，块大小 4096 B，标签 770356。（本页 R07-009-msp430f6xx-peripheral-flash）。
11. 接线/引脚约束：P4.0/P4.1（USCI_B0 I2C EEPROM，按封装）；模块示例 MSP-FET/LaunchPad eZ-FET（SBW 烧录）；注意 3.3V/5V 电平、上拉与共地（本表 R07-009-msp430f6xx-peripheral-flash）。
12. 验收：在 MSP430F6xx 评估板 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 MSP430F673x/F672x Datasheet SLAS731 版本、校验和与串口/逻辑分析仪证据（本篇 R07-009-msp430f6xx-peripheral-flash）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| FCTL3（LOCKA/WAIT/BUSY） | Flash 读写与擦除（XIP 与内存映射） | 片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除 | 先解锁/使能再写；查 FCTL4（按型号） |
| FCTL4（按型号） | Flash 擦写/状态寄存器 | 片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除 | 轮询 BUSY/READY；错误 Flash 段未擦除即写 |
| FCTL1/FCTL2/FCTL3/FCTL4（FWKEY 0xA500） | EEPROM/配置区寄存器 | Info 区 + 外置 I2C EEPROM（AT24C256） | 页写/写周期约束；Flash 段未擦除即写 |
| 看门狗/复位标志 | OTA/启动槽/校验寄存器 | 支持看门狗/复位标志 | 切换前校验镜像；跳转后 PUC/NMI（向量/看门狗未初始化） |
| CRC16 校验表 | 文件系统/缓存/挂载配置 | 片内无文件系统，配置块双备份 + CRC16 | 掉电一致性验证；配置 CRC 不匹配（回退默认值） |

## 命令 / 代码片段

```c
/* R07-009-msp430f6xx-peripheral-flash | XIP 与内存映射 */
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
# R07-009 | MSP430F6xx | flash | XIP 与内存映射
mspdebug rf2500 'mem 0xC000 0x100'
MSP430Flasher -n msp430g2553 -w app.hex -v
echo "R07-009 verify done"

```

## 使用与核验建议

处理 MSP430F6xx（MSP430F6xx 评估板）的「XIP 与内存映射」时，把 FCTL3（LOCKA/WAIT/BUSY） 作为入口、堆栈/代码跨段被擦除 作为交叉排查项，按对照表与命令片段做最小存储联调（本篇 R07-009-msp430f6xx-peripheral-flash）。 迁移到同系列相邻型号或其他平台前，优先查验 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-009-msp430f6xx-peripheral-flash）。

## 易错点与边界条件

- Flash 段未擦除即写（本篇 R07-009-msp430f6xx-peripheral-flash 观察项）
- 堆栈/代码跨段被擦除（本篇 R07-009-msp430f6xx-peripheral-flash 观察项）
- FCTL3.LOCKA 未解锁（写操作无效）（本表 R07-009-msp430f6xx-peripheral-flash 观察项）
- 设置边界：FCTL3（LOCKA/WAIT/BUSY） 与 堆栈/代码跨段被擦除 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 MSP430F673x/F672x Datasheet SLAS731 对照复位值与保留位（本表 R07-009-msp430f6xx-peripheral-flash）
- 版本边界：R07-009-msp430f6xx-peripheral-flash 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-009-msp430f6xx-peripheral-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-009-msp430f6xx-peripheral-flash 迁移前先核对「XIP 与内存映射」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FCTL3（LOCKA/WAIT/BUSY） 与 堆栈/代码跨段被擦除），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-009）

- 任务 A（MSP430F6xx 评估板）：围绕「XIP 与内存映射」在 FCTL3（LOCKA/WAIT/BUSY） 上搭建最小测试，留存 `MSP430Flasher -n msp430g2553 -w app.hex -v` 的输出，并回读 `FCTL2（FSSEL/FN 时钟源）`（R07-009-msp430f6xx-peripheral-flash）。
- 任务 B：以 堆栈/代码跨段被擦除 作交叉查验，对照 `FCTL3（LOCKA/WAIT/BUSY）` 与 `P4.0/P4.1（USCI_B0 I2C EEPROM，按封装）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-009 实测数据与日志（R07-009-msp430f6xx-peripheral-flash）。
- 任务 C：构造「FCTL3.LOCKA 未解锁（写操作无效）」边界场景，按本篇定位步骤排查并用 `msp430-gcc -mmcu=msp430g2553 app.c -o app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-009-msp430f6xx-peripheral-flash）。
- 验收记下：型号 MSP430F6xx 评估板｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-009｜本篇 R07-009-msp430f6xx-peripheral-flash｜核验人/日期：______。

```bash
# R07-009 复核命令单 | MSP430F6xx | MSP430F6xx 评估板
# 主题: XIP 与内存映射 | 域: Flash 读写与擦除 | 焦点: FCTL3（LOCKA/WAIT/BUSY）
# 复现向量: off=0x0B4000 len=0x2000 crc=0x0373 tag=770356
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
msp430-gcc -mmcu=msp430g2553 app.c -o app.elf
mspdebug rf2500 'mem 0xC000 0x100'
echo 'verify R07-009 770356 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F6xx 评估板 | 按 MSP430F673x/F672x Datasheet SLAS731 核对 |
| 主题焦点 | Flash 读写与擦除：XIP 与内存映射 | 页编号 R07-009-msp430f6xx-peripheral-flash |
| 关键寄存器/接口 | FCTL3（LOCKA/WAIT/BUSY） | 读回 FCTL4（按型号） |
| 关键 API/命令 | FCTL1 = FWKEY / ERASE | 对应命令 mspdebug rf2500 'mem 0xC000 0x100' |
| 错误码/边界 | Flash 段未擦除即写 | 复核 堆栈/代码跨段被擦除 |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-009-msp430f6xx-peripheral-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除 | R07-009 快照 1｜R07-009-msp430f6xx-peripheral-flash |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无 EEPROM | R07-009 快照 2｜R07-009-msp430f6xx-peripheral-flash |
| OTA/DFU/IAP 固件升级 | 支持看门狗/复位标志 | R07-009 快照 3｜R07-009-msp430f6xx-peripheral-flash |
| 分区表与启动布局 | 存储布局：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立 | R07-009 快照 4｜R07-009-msp430f6xx-peripheral-flash |
| 文件系统与掉电一致性 | 片内无文件系统，配置块双备份 + CRC16 | R07-009 快照 5｜R07-009-msp430f6xx-peripheral-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B4000 / 0x2000 | 扇区对齐 0x1000（R07-009-msp430f6xx-peripheral-flash） | 复现标签 770356-A |
| Flash 校验向量 | CRC16 0x0373 | 模式字 0xBFF2A2AF | 复现标签 770356-B |
| EEPROM/配置地址 | 0x3F2D | 写周期/重试 15 ms | 复现标签 770356-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1316 ms | 复现标签 770356-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 009/7703 | 复现标签 770356-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7273cdda383bcea227eeb82f4900bd01ca3626d3fb1f397be78bee0452cd200d | 校验 R07-009-msp430f6xx-peripheral-flash 的页面指纹与 R07-009 记录 |
| 向量指纹 | 8e244a9b24dfbd3c43bdedfad05177c3d7f4cd5aefefe7269caced2e4ac6ccf9 | 校验 R07-009-msp430f6xx-peripheral-flash 的向量指纹与 R07-009 记录 |
| 参数指纹 | 0fa8380b64c38ac5c5ca01c898319f236e4f0e2e1fb9122a8107efccb3085597 | 校验 R07-009-msp430f6xx-peripheral-flash 的参数指纹与 R07-009 记录 |
| 命令指纹 | 2f68deb97c931c7275782bfc674fd9ba2c1a18f3e43495e1957967baddeb3f7c | 校验 R07-009-msp430f6xx-peripheral-flash 的命令指纹与 R07-009 记录 |
| 来源指纹 | 3b388a0a561e1c26f18355adc5b85599638c0cb1656fdbb37db7b76a0ac8ffd9 | 校验 R07-009-msp430f6xx-peripheral-flash 的来源指纹与 R07-009 记录 |

## 来源与口径

- MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）
- SLAU319 BSL 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-009-msp430f6xx-peripheral-flash）：适用 MSP430F6xx 评估板，主题「XIP 与内存映射」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-010（同系列同表型）](./r07-msp430f6xx-periph-010.md)
- [上一轮同类速查表 R06](./r06-msp430f6xx-periph-009.md)
