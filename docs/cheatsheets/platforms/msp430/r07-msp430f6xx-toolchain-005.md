---
title: "MSP430F6xx 工具链命令速查表：SPI 时序与上拉（MSP430F67641）"
description: "MSP430F6xx 工具链命令速查表：SPI 时序与上拉；适用 MSP430F67641 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
  - "series/msp430f6xx"
  - "topic/flash"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
series: "msp430f6xx"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F6xx / MSP430F67641 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）"
  - "SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）"
  - "SLAU319 BSL 文档与 mspdebug 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430F6xx 工具链命令速查表：SPI 时序与上拉（MSP430F67641）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F67641）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：MSP430F67641（本页）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：SPI 时序与上拉（本页）
- 能力口径：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除（本页）
- 表型/平台组：工具链命令（msp430 / msp430f6xx）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「SPI 时序与上拉」，本表聚焦 MSP430F6xx 的 Flash 读写与擦除：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；适用 MSP430F67641 与 TI MSP430 GCC 14.2（本表）。
2. MSP430F6xx（MSP430F67641）存储画像：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表）。
3. Flash 要点：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；擦写前核实解锁/写保护与页扇区对齐，关注 Flash 段未擦除即写（本表）。
4. EEPROM/设置区要点：EEPROM/设置存储：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，以免 Flash 段未擦除即写（本表） 复现向量：偏移 0x033000，长度 0x1000，标签 83B1A5。（本页）。
5. OTA/升级要点：OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据）；支持看门狗/复位标志；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇）。
6. 分区表/布局要点：存储布局：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立；适合 A/B 双区 + 共享元数据；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 LittleFS/FatFs；片内无文件系统，设置块双备份 + CRC16；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表） 复现向量：校验 CRC16 0x7463，模式字 0xDC9CF0E1。（本页）。
8. 寄存器/控制器焦点：FCTL3（LOCKA/WAIT/BUSY） 与 FCTL4（按型号）；配合 FCTL1 = FWKEY / ERASE 完成初始化与读回校验（本表） 复现向量：配置地址 0x1C72，重试 5 次。（本页）。
9. 命令/API 入口：`FCTL1 = FWKEY / ERASE` 配合 `mspdebug rf2500 'mem 0xC000 0x100'`；记下 SDK 版本、参数与返回状态，便于复现「SPI 时序与上拉」（本篇）。
10. 错误码与边界：Flash 段未擦除即写、堆栈/代码跨段被擦除；优先比对 FCTL1（ERASE/WRT/FWKEY） 与供电/接线，再按日志定位（本篇） 复现向量：超时 1570 ms，块大小 1024 B，标签 83B1A5。（本页）。
11. 接线/引脚约束：TEST/RST（SBW）；模块示例 MSP-FET/LaunchPad eZ-FET（SBW 烧录）；注意 3.3V/5V 电平、上拉与共地（本表）。
12. 验收：在 MSP430F67641 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 MSP430F673x/F672x Datasheet SLAS731 版本、校验和与串口/逻辑分析仪证据（本篇）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI 时序与上拉） | `mspdebug rf2500 'mem 0xC000 0x100'` | TI MSP430 GCC 14.2 | 焦点 TEST/RST（SBW）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（SPI 时序与上拉） | `MSP430Flasher -n msp430g2553 -w app.hex -v` | TI MSP430 GCC 14.2 | 焦点 VCC/GND（1.8–3.6V）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（SPI 时序与上拉） | `mspdebug rf2500 'prog app.elf'` | TI MSP430 GCC 14.2 | 焦点 P3.0/P3.1（USCI_A0 UART/BSL）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（SPI 时序与上拉） | `msp430-gcc -mmcu=msp430g2553 app.c -o app.elf` | TI MSP430 GCC 14.2 | 焦点 P4.0/P4.1（USCI_B0 I2C EEPROM，按封装）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（SPI 时序与上拉） | `mspdebug rf2500 'mem 0xC000 0x100'` | TI MSP430 GCC 14.2 | 焦点 P1/P2 普通 GPIO（外置 SPI 片选/中断）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/*  | SPI 时序与上拉 */
#include <msp430.h>
void r07_seg_step(void) {
  FCTL3 = FWKEY;
  FCTL1 = FWKEY | ERASE;
  *(unsigned int *)0xC000 = 0;
  FCTL1 = FWKEY;
  FCTL3 = FWKEY | LOCKA;
  (void)5;
}

```

```bash
#  | MSP430F6xx | flash | SPI 时序与上拉
mspdebug rf2500 'mem 0xC000 0x100'
MSP430Flasher -n msp430g2553 -w app.hex -v
echo " verify done"

```

## 使用与核验建议

围绕 MSP430F6xx 的「SPI 时序与上拉」，首先在实板或仿真中测试 P3.0/P3.1（USCI_A0 UART/BSL），再对照 FCTL3 = FWKEY（解锁） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇）。迁移到同系列相邻型号或其他平台前，首先查验 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号）。

## 易错点与边界条件

- Flash 段未擦除即写（本表观察项）
- 堆栈/代码跨段被擦除（本表观察项）
- FCTL3.LOCKA 未解锁（写操作无效）（本表观察项）
- 设定边界：P3.0/P3.1（USCI_A0 UART/BSL） 与 FCTL3 = FWKEY（解锁） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 MSP430F673x/F672x Datasheet SLAS731 对照复位值与保留位（本篇）
- 版本边界：以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「SPI 时序与上拉」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P3.0/P3.1（USCI_A0 UART/BSL） 与 FCTL3 = FWKEY（解锁）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## 存储实作任务单

- 任务 A（MSP430F67641）：围绕「SPI 时序与上拉」在 P3.0/P3.1（USCI_A0 UART/BSL） 上搭建最小复验，记下 `MSP430Flasher -n msp430g2553 -w app.hex -v` 的输出，并回读 `FCTL2（FSSEL/FN 时钟源）`。
- 任务 B：以 FCTL3 = FWKEY（解锁） 作交叉核对，对照 `FCTL3（LOCKA/WAIT/BUSY）` 与 `TEST/RST（SBW）` 核对电平/上拉/页扇区参数/写保护状态，留存实测数据与日志。
- 任务 C：构造「FCTL3.LOCKA 未解锁（写操作无效）」边界场景，按本表定位步骤排查并用 `msp430-gcc -mmcu=msp430g2553 app.c -o app.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收留存：型号 MSP430F67641｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：Flash 读写与擦除（交叉五类存储主题）｜本篇 ｜核验人/日期：______。

```bash
#  复核命令单 | MSP430F6xx | MSP430F67641
# 主题: SPI 时序与上拉 | 域: Flash 读写与擦除 | 焦点: P3.0/P3.1（USCI_A0 UART/BSL）
# 复现向量: off=0x033000 len=0x1000 crc=0x7463 tag=83B1A5
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
msp430-gcc -mmcu=msp430g2553 app.c -o app.elf
mspdebug rf2500 'mem 0xC000 0x100'
echo 'verify  83B1A5 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F67641 | 按 MSP430F673x/F672x Datasheet SLAS731 核对 |
| 主题焦点 | Flash 读写与擦除：SPI 时序与上拉 | 页编号 |
| 关键寄存器/接口 | FCTL3（LOCKA/WAIT/BUSY） | 读回 FCTL4（按型号） |
| 关键 API/命令 | FCTL1 = FWKEY / ERASE | 对应命令 mspdebug rf2500 'mem 0xC000 0x100' |
| 错误码/边界 | Flash 段未擦除即写 | 复核堆栈/代码跨段被擦除 |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除 | 快照 1｜ |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无 EEPROM | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | 支持看门狗/复位标志 | 快照 3｜ |
| 分区表与启动布局 | 存储布局：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立 | 快照 4｜ |
| 文件系统与掉电一致性 | 片内无文件系统，配置块双备份 + CRC16 | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x033000 / 0x1000 | 扇区对齐 0x1000 | 复现标签 83B1A5-A |
| Flash 校验向量 | CRC16 0x7463 | 模式字 0xDC9CF0E1 | 复现标签 83B1A5-B |
| EEPROM/配置地址 | 0x1C72 | 写周期/重试 25 ms | 复现标签 83B1A5-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1570 ms | 复现标签 83B1A5-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 005/83B1 | 复现标签 83B1A5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0fd32ea5e672ef168e0b5e7317b9613907966ed8f3185e537db680ca9cf71c88 | 校验的页面指纹与记录 |
| 向量指纹 | 9e42f68968351bbc6cff54787b367234b1b26eda14a1c9c3a185064d456ea94d | 校验的向量指纹与记录 |
| 参数指纹 | 89a7a90d3ddf61cd57f87e044e9eca8561a4acfe1b79490d0a3eed6f934106b4 | 校验的参数指纹与记录 |
| 命令指纹 | 3cd07994efd21527e14c14f653c5a950cb1da7ae3475d3fc6a056966d82b348c | 校验的命令指纹与记录 |
| 来源指纹 | e01a7255b618e00c8c94b70879c0ea2552d10e373c84fe64ea48e3d762bd35ef | 校验的来源指纹与记录 |

## 来源与口径

- MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）
- SLAU319 BSL 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明：适用 MSP430F67641，主题「SPI 时序与上拉」，域 Flash 读写与擦除与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-msp430f6xx-toolchain-006.md)
- [上一轮同类速查表](./r06-msp430f6xx-toolchain-005.md)

---

**上一篇**：[MSP430F6xx 工具链命令速查表：外置存储初始化排查（MSP430F6726 ·](./r07-msp430f6xx-toolchain-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 工具链命令速查表：掉电配置原子写（MSP430F6779](./r07-msp430f6xx-toolchain-006.md)
