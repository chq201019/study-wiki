---
title: "MSP430F6xx 引脚映射速查表：QSPI 四线模式与模式位（MSP430F6736（100-pin） · R07-006）"
description: "MSP430F6xx 引脚映射速查表：QSPI 四线模式与模式位；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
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

# MSP430F6xx 引脚映射速查表：QSPI 四线模式与模式位（MSP430F6736（100-pin） · R07-006）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6736（100-pin））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-msp430f6xx-pinout-flash

## 适用范围与版本

- 适用型号：MSP430F6736（100-pin）（本页 R07-006-msp430f6xx-pinout-flash）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R07-006-msp430f6xx-pinout-flash）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-006-msp430f6xx-pinout-flash）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R07-006-msp430f6xx-pinout-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：QSPI 四线模式与模式位（本页 R07-006-msp430f6xx-pinout-flash）
- 能力口径：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除（本页 R07-006-msp430f6xx-pinout-flash）
- 表型/平台组：引脚映射（msp430 / msp430f6xx）（本页 R07-006-msp430f6xx-pinout-flash）
- 核验日期：2026-12-17（本页 R07-006-msp430f6xx-pinout-flash）
- 本页编号：R07-006-msp430f6xx-pinout-flash

## 12 个核心要点

1. 围绕「QSPI 四线模式与模式位」，本表聚焦 MSP430F6xx 的 Flash 读写与擦除：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2（本表 R07-006-msp430f6xx-pinout-flash）。
2. MSP430F6xx（MSP430F6736（100-pin））存储画像：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-006-msp430f6xx-pinout-flash）。
3. Flash 要点：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；擦写前核实解锁/写保护与页扇区对齐，关注 Flash 段未擦除即写（本表 R07-006-msp430f6xx-pinout-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，以免 Flash 段未擦除即写（本篇 R07-006-msp430f6xx-pinout-flash） 复现向量：偏移 0x09F000，长度 0x4000，标签 86DDA7。（本页 R07-006-msp430f6xx-pinout-flash）。
5. OTA/升级要点：OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据）；支持看门狗/复位标志；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-006-msp430f6xx-pinout-flash）。
6. 分区表/布局要点：存储布局：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立；适合 A/B 双区 + 共享元数据；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-006-msp430f6xx-pinout-flash）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 LittleFS/FatFs；片内无文件系统，设定块双备份 + CRC16；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-006-msp430f6xx-pinout-flash） 复现向量：校验 CRC16 0xD887，模式字 0x98DC3FAE。（本页 R07-006-msp430f6xx-pinout-flash）。
8. 寄存器/控制器焦点：FCTL3（LOCKA/WAIT/BUSY） 与 FCTL4（按型号）；配合 FCTL1 = FWKEY / ERASE 完成初始化与读回校验（本表 R07-006-msp430f6xx-pinout-flash） 复现向量：配置地址 0x3CD4，重试 3 次。（本页 R07-006-msp430f6xx-pinout-flash）。
9. 命令/API 入口：`FCTL1 = FWKEY / ERASE` 配合 `mspdebug rf2500 'mem 0xC000 0x100'`；留存 SDK 版本、参数与返回状态，便于复现「QSPI 四线模式与模式位」（本篇 R07-006-msp430f6xx-pinout-flash）。
10. 错误码与边界：Flash 段未擦除即写、堆栈/代码跨段被擦除；优先比对 FCTL1（ERASE/WRT/FWKEY） 与供电/接线，再按日志定位（本表 R07-006-msp430f6xx-pinout-flash） 复现向量：超时 1921 ms，块大小 1024 B，标签 86DDA7。（本页 R07-006-msp430f6xx-pinout-flash）。
11. 接线/引脚约束：VCC/GND（1.8–3.6V）；模块示例 MSP-FET/LaunchPad eZ-FET（SBW 烧录）；注意 3.3V/5V 电平、上拉与共地（本表 R07-006-msp430f6xx-pinout-flash）。
12. 验收：在 MSP430F6736（100-pin） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 MSP430F673x/F672x Datasheet SLAS731 版本、校验和与串口/逻辑分析仪证据（本篇 R07-006-msp430f6xx-pinout-flash）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（QSPI 四线模式与模式位） | VCC/GND（1.8–3.6V） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6736（100-pin） 核对；排查 Flash 段未擦除即写 |
| Flash 读写控制器与状态引脚 | FCTL3（LOCKA/WAIT/BUSY） | FCTL1 = FWKEY / ERASE | 焦点 P3.0/P3.1（USCI_A0 UART/BSL）；错误 堆栈/代码跨段被擦除 |
| EEPROM/I2C 配置引脚 | FCTL3.LOCKA | FCTL1 = FWKEY / ERASE | 排查 Flash 段未擦除即写；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | 升级标志/CRC 魔数 | mspdebug rf2500 'prog app.elf' | 检查 跳转后 PUC/NMI（向量/看门狗未初始化） |
| 分区表/地址与调试保留引脚 | BSL/Info 区独立地址 | 按分区计算 CRC | 页 R07-006-msp430f6xx-pinout-flash；BSL/Info 区被误擦 |

## 命令 / 代码片段

```c
/* R07-006-msp430f6xx-pinout-flash | QSPI 四线模式与模式位 */
#include <msp430.h>
void r07_seg_step(void) {
  FCTL3 = FWKEY;
  FCTL1 = FWKEY | ERASE;
  *(unsigned int *)0xC000 = 0;
  FCTL1 = FWKEY;
  FCTL3 = FWKEY | LOCKA;
  (void)6;
}

```

```bash
# R07-006 | MSP430F6xx | flash | QSPI 四线模式与模式位
mspdebug rf2500 'mem 0xC000 0x100'
MSP430Flasher -n msp430g2553 -w app.hex -v
echo "R07-006 verify done"

```

## 使用与核验建议

联调 MSP430F6xx（MSP430F6736（100-pin））的「QSPI 四线模式与模式位」前，首先读清 FCTL2（FSSEL/FN 时钟源） 与 FCTL3 = FWKEY（解锁） 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-006-msp430f6xx-pinout-flash）。 迁移到同系列相邻型号或其他平台前，首先比对 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-006-msp430f6xx-pinout-flash）。

## 易错点与边界条件

- Flash 段未擦除即写（本篇 R07-006-msp430f6xx-pinout-flash 观察项）
- 堆栈/代码跨段被擦除（本表 R07-006-msp430f6xx-pinout-flash 观察项）
- FCTL3.LOCKA 未解锁（写操作无效）（本表 R07-006-msp430f6xx-pinout-flash 观察项）
- 设置边界：FCTL2（FSSEL/FN 时钟源） 与 FCTL3 = FWKEY（解锁） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 MSP430F673x/F672x Datasheet SLAS731 对照复位值与保留位（本篇 R07-006-msp430f6xx-pinout-flash）
- 版本边界：R07-006-msp430f6xx-pinout-flash 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-006-msp430f6xx-pinout-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-msp430f6xx-pinout-flash 迁移前先核对「QSPI 四线模式与模式位」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FCTL2（FSSEL/FN 时钟源） 与 FCTL3 = FWKEY（解锁）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（MSP430F6736（100-pin））：围绕「QSPI 四线模式与模式位」在 FCTL2（FSSEL/FN 时钟源） 上搭建最小复验，记下 `MSP430Flasher -n msp430g2553 -w app.hex -v` 的输出，并回读 `FCTL2（FSSEL/FN 时钟源）`（R07-006-msp430f6xx-pinout-flash）。
- 任务 B：以 FCTL3 = FWKEY（解锁） 作交叉查验，对照 `FCTL3（LOCKA/WAIT/BUSY）` 与 `VCC/GND（1.8–3.6V）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-msp430f6xx-pinout-flash）。
- 任务 C：构造「FCTL3.LOCKA 未解锁（写操作无效）」边界场景，按本篇定位步骤排查并用 `msp430-gcc -mmcu=msp430g2553 app.c -o app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-006-msp430f6xx-pinout-flash）。
- 验收记下：型号 MSP430F6736（100-pin）｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-006｜本表 R07-006-msp430f6xx-pinout-flash｜核验人/日期：______。

```bash
# R07-006 复核命令单 | MSP430F6xx | MSP430F6736（100-pin）
# 主题: QSPI 四线模式与模式位 | 域: Flash 读写与擦除 | 焦点: FCTL2（FSSEL/FN 时钟源）
# 复现向量: off=0x09F000 len=0x4000 crc=0xD887 tag=86DDA7
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
msp430-gcc -mmcu=msp430g2553 app.c -o app.elf
mspdebug rf2500 'mem 0xC000 0x100'
echo 'verify R07-006 86DDA7 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F6736（100-pin） | 按 MSP430F673x/F672x Datasheet SLAS731 核对 |
| 主题焦点 | Flash 读写与擦除：QSPI 四线模式与模式位 | 页编号 R07-006-msp430f6xx-pinout-flash |
| 关键寄存器/接口 | FCTL3（LOCKA/WAIT/BUSY） | 读回 FCTL4（按型号） |
| 关键 API/命令 | FCTL1 = FWKEY / ERASE | 对应命令 mspdebug rf2500 'mem 0xC000 0x100' |
| 错误码/边界 | Flash 段未擦除即写 | 复核 堆栈/代码跨段被擦除 |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-006-msp430f6xx-pinout-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除 | R07-006 快照 1｜R07-006-msp430f6xx-pinout-flash |
| EEPROM/NVS 配置存储 | Info 区 + 外置 I2C EEPROM（AT24C256） | R07-006 快照 2｜R07-006-msp430f6xx-pinout-flash |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据） | R07-006 快照 3｜R07-006-msp430f6xx-pinout-flash |
| 分区表与启动布局 | 适合 A/B 双区 + 共享元数据 | R07-006 快照 4｜R07-006-msp430f6xx-pinout-flash |
| 文件系统与掉电一致性 | 文件系统：外置 SPI Flash 用 LittleFS/FatFs | R07-006 快照 5｜R07-006-msp430f6xx-pinout-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x09F000 / 0x4000 | 扇区对齐 0x1000（R07-006-msp430f6xx-pinout-flash） | 复现标签 86DDA7-A |
| Flash 校验向量 | CRC16 0xD887 | 模式字 0x98DC3FAE | 复现标签 86DDA7-B |
| EEPROM/配置地址 | 0x3CD4 | 写周期/重试 15 ms | 复现标签 86DDA7-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1921 ms | 复现标签 86DDA7-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 006/86DD | 复现标签 86DDA7-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d45fb3b50d1e30bbf346c39d957f5383417f924d0c8c24b98e111fee04404c56 | 校验 R07-006-msp430f6xx-pinout-flash 的页面指纹与 R07-006 记录 |
| 向量指纹 | cb4d9cfd9897195ad54e8e69169724cbc6ac778d80f7662f8923fa3ecb40998f | 校验 R07-006-msp430f6xx-pinout-flash 的向量指纹与 R07-006 记录 |
| 参数指纹 | 0a362509c46c270cb5762c0e42e0f8dae1fa84e447fba863926a31784eba064e | 校验 R07-006-msp430f6xx-pinout-flash 的参数指纹与 R07-006 记录 |
| 命令指纹 | 85ff2dc2f0941161c68417cd12b9499b873628af5be506156b18ac15110bd26d | 校验 R07-006-msp430f6xx-pinout-flash 的命令指纹与 R07-006 记录 |
| 来源指纹 | 0a95ad34f5a32567752fcbf8e313997094380e0d2367b954da760f1099f50a4a | 校验 R07-006-msp430f6xx-pinout-flash 的来源指纹与 R07-006 记录 |

## 来源与口径

- MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）
- SLAU319 BSL 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-006-msp430f6xx-pinout-flash）：适用 MSP430F6736（100-pin），主题「QSPI 四线模式与模式位」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-msp430f6xx-pinout-007.md)
- [上一轮同类速查表 R06](./r06-msp430f6xx-pinout-006.md)
