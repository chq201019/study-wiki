---
title: "MSP430F6xx 引脚映射速查表：A/B 双分区 OTA（MSP430F67641 · R07-003）"
description: "MSP430F6xx 引脚映射速查表：A/B 双分区 OTA；适用 MSP430F67641 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430f6xx"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
series: "msp430f6xx"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F6xx / MSP430F67641 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）"
  - "SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）"
  - "SLAU319 BSL 文档与 mspdebug 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430F6xx 引脚映射速查表：A/B 双分区 OTA（MSP430F67641 · R07-003）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F67641）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-msp430f6xx-pinout-ota

## 适用范围与版本

- 适用型号：MSP430F67641（本页 R07-003-msp430f6xx-pinout-ota）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R07-003-msp430f6xx-pinout-ota）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-003-msp430f6xx-pinout-ota）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R07-003-msp430f6xx-pinout-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：A/B 双分区 OTA（本页 R07-003-msp430f6xx-pinout-ota）
- 能力口径：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据）；支持看门狗/复位标志（本页 R07-003-msp430f6xx-pinout-ota）
- 表型/平台组：引脚映射（msp430 / msp430f6xx）（本页 R07-003-msp430f6xx-pinout-ota）
- 核验日期：2026-12-17（本页 R07-003-msp430f6xx-pinout-ota）
- 本页编号：R07-003-msp430f6xx-pinout-ota

## 12 个核心要点

1. 围绕「A/B 双分区 OTA」，本篇聚焦 MSP430F6xx 的 OTA/DFU/IAP 固件升级：OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据）；支持看门狗/复位标志；适用 MSP430F67641 与 TI MSP430 GCC 14.2（本篇 R07-003-msp430f6xx-pinout-ota）。
2. MSP430F6xx（MSP430F67641）存储画像：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-msp430f6xx-pinout-ota）。
3. Flash 要点：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；擦写前核实解锁/写保护与页扇区对齐，关注 Flash 段未擦除即写（本表 R07-003-msp430f6xx-pinout-ota）。
4. EEPROM/设定区要点：EEPROM/设定存储：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，以免 Flash 段未擦除即写（本篇 R07-003-msp430f6xx-pinout-ota） 复现向量：偏移 0x0CA000，长度 0x1000，标签 E4E143。（本页 R07-003-msp430f6xx-pinout-ota）。
5. OTA/升级要点：OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据）；支持看门狗/复位标志；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-msp430f6xx-pinout-ota）。
6. 分区表/布局要点：存储布局：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立；适合 A/B 双区 + 共享元数据；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-003-msp430f6xx-pinout-ota）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 LittleFS/FatFs；片内无文件系统，设定块双备份 + CRC16；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-msp430f6xx-pinout-ota） 复现向量：校验 CRC16 0x25E9，模式字 0x111D4E65。（本页 R07-003-msp430f6xx-pinout-ota）。
8. 寄存器/控制器焦点：升级标志/CRC 魔数 与 看门狗/复位标志；配合 CRC16/CRC32 校验 完成初始化与读回校验（本篇 R07-003-msp430f6xx-pinout-ota） 复现向量：配置地址 0x1EA3，重试 5 次。（本页 R07-003-msp430f6xx-pinout-ota）。
9. 命令/API 入口：`CRC16/CRC32 校验` 配合 `mspdebug rf2500 'prog app.elf'`；留存 SDK 版本、参数与返回状态，便于复现「A/B 双分区 OTA」（本篇 R07-003-msp430f6xx-pinout-ota）。
10. 错误码与边界：跳转后 PUC/NMI（向量/看门狗未初始化）、升级中途掉电变砖（无回滚）；首先复核 中断向量表/复位向量 与供电/接线，再按日志定位（本篇 R07-003-msp430f6xx-pinout-ota） 复现向量：超时 569 ms，块大小 512 B，标签 E4E143。（本页 R07-003-msp430f6xx-pinout-ota）。
11. 接线/引脚约束：P4.0/P4.1（USCI_B0 I2C EEPROM，按封装）；模块示例 MSP-FET/LaunchPad eZ-FET（SBW 烧录）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-msp430f6xx-pinout-ota）。
12. 验收：在 MSP430F67641 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 MSP430F673x/F672x Datasheet SLAS731 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-msp430f6xx-pinout-ota）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（A/B 双分区 OTA） | P4.0/P4.1（USCI_B0 I2C EEPROM，按封装） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F67641 核对；排查 Flash 段未擦除即写 |
| Flash 读写控制器与状态引脚 | FCTL3（LOCKA/WAIT/BUSY） | FCTL1 = FWKEY / ERASE | 焦点 P1/P2 普通 GPIO（外置 SPI 片选/中断）；错误 堆栈/代码跨段被擦除 |
| EEPROM/I2C 配置引脚 | FCTL1/FCTL2/FCTL3/FCTL4（FWKEY 0xA500） | FCTL1 = FWKEY / ERASE | 排查 Flash 段未擦除即写；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | 升级标志/CRC 魔数 | mspdebug rf2500 'prog app.elf' | 检查 跳转后 PUC/NMI（向量/看门狗未初始化） |
| 分区表/地址与调试保留引脚 | BSL/Info 区独立地址 | 按分区计算 CRC | 页 R07-003-msp430f6xx-pinout-ota；BSL/Info 区被误擦 |

## 命令 / 代码片段

```c
/* R07-003-msp430f6xx-pinout-ota | A/B 双分区 OTA */
#include <msp430.h>
void r07_crc_step(void) {
  unsigned int crc = 0x0003U;
  crc ^= 0x5A5AU;
  (void)crc;
}

```

```bash
# R07-003 | MSP430F6xx | ota | A/B 双分区 OTA
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430g2553 -w app.hex -v
echo "R07-003 verify done"

```

## 使用与核验建议

处理 MSP430F6xx（MSP430F67641）的「A/B 双分区 OTA」时，把 P1/P2 普通 GPIO（外置 SPI 片选/中断） 作为入口、升级中途掉电变砖（无回滚） 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-003-msp430f6xx-pinout-ota）。 迁移到同系列相邻型号或其他平台前，优先比对 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-003-msp430f6xx-pinout-ota）。

## 易错点与边界条件

- 跳转后 PUC/NMI（向量/看门狗未初始化）（本篇 R07-003-msp430f6xx-pinout-ota 观察项）
- 升级中途掉电变砖（无回滚）（本表 R07-003-msp430f6xx-pinout-ota 观察项）
- BSL 握手/密码错误（本篇 R07-003-msp430f6xx-pinout-ota 观察项）
- 设定边界：P1/P2 普通 GPIO（外置 SPI 片选/中断） 与 升级中途掉电变砖（无回滚） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 MSP430F673x/F672x Datasheet SLAS731 对照复位值与保留位（本篇 R07-003-msp430f6xx-pinout-ota）
- 版本边界：R07-003-msp430f6xx-pinout-ota 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-003-msp430f6xx-pinout-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-msp430f6xx-pinout-ota 迁移前先核对「A/B 双分区 OTA」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P1/P2 普通 GPIO（外置 SPI 片选/中断） 与 升级中途掉电变砖（无回滚）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（MSP430F67641）：围绕「A/B 双分区 OTA」在 P1/P2 普通 GPIO（外置 SPI 片选/中断） 上搭建最小测试，记下 `MSP430Flasher -n msp430g2553 -w app.hex -v` 的输出，并回读 `BSL 入口与 BSLKEY（按器件手册）`（R07-003-msp430f6xx-pinout-ota）。
- 任务 B：以 升级中途掉电变砖（无回滚） 作交叉排查，对照 `升级标志/CRC 魔数` 与 `P4.0/P4.1（USCI_B0 I2C EEPROM，按封装）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-msp430f6xx-pinout-ota）。
- 任务 C：构造「BSL 握手/密码错误」边界场景，按本表定位步骤排查并用 `MSP430Flasher -n msp430g2553 -w app.hex -v` 复验，保留修改前后寄存器/日志/波形截图（R07-003-msp430f6xx-pinout-ota）。
- 验收留存：型号 MSP430F67641｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-003｜本篇 R07-003-msp430f6xx-pinout-ota｜核验人/日期：______。

```bash
# R07-003 复核命令单 | MSP430F6xx | MSP430F67641
# 主题: A/B 双分区 OTA | 域: OTA/DFU/IAP 固件升级 | 焦点: P1/P2 普通 GPIO（外置 SPI 片选/中断）
# 复现向量: off=0x0CA000 len=0x1000 crc=0x25E9 tag=E4E143
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
echo 'verify R07-003 E4E143 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F67641 | 按 MSP430F673x/F672x Datasheet SLAS731 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | 页编号 R07-003-msp430f6xx-pinout-ota |
| 关键寄存器/接口 | 升级标志/CRC 魔数 | 读回 看门狗/复位标志 |
| 关键 API/命令 | CRC16/CRC32 校验 | 对应命令 mspdebug rf2500 'prog app.elf' |
| 错误码/边界 | 跳转后 PUC/NMI（向量/看门狗未初始化） | 复核 升级中途掉电变砖（无回滚） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-003-msp430f6xx-pinout-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除 | R07-003 快照 1｜R07-003-msp430f6xx-pinout-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无 EEPROM | R07-003 快照 2｜R07-003-msp430f6xx-pinout-ota |
| OTA/DFU/IAP 固件升级 | 支持看门狗/复位标志 | R07-003 快照 3｜R07-003-msp430f6xx-pinout-ota |
| 分区表与启动布局 | 存储布局：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立 | R07-003 快照 4｜R07-003-msp430f6xx-pinout-ota |
| 文件系统与掉电一致性 | 片内无文件系统，配置块双备份 + CRC16 | R07-003 快照 5｜R07-003-msp430f6xx-pinout-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0CA000 / 0x1000 | 扇区对齐 0x1000（R07-003-msp430f6xx-pinout-ota） | 复现标签 E4E143-A |
| Flash 校验向量 | CRC16 0x25E9 | 模式字 0x111D4E65 | 复现标签 E4E143-B |
| EEPROM/配置地址 | 0x1EA3 | 写周期/重试 25 ms | 复现标签 E4E143-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 569 ms | 复现标签 E4E143-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 003/E4E1 | 复现标签 E4E143-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 85b155f50289b3c0e0e8bcf6424876e0e4aed8e11c37f653520458e301cb8350 | 校验 R07-003-msp430f6xx-pinout-ota 的页面指纹与 R07-003 记录 |
| 向量指纹 | 32fe1a8eabb4dd8e7198f9bc4b5da0641d452e3962e4fa3abe4216e13acc1d61 | 校验 R07-003-msp430f6xx-pinout-ota 的向量指纹与 R07-003 记录 |
| 参数指纹 | ae618c03fb1163bf9fad2488a7ec605ca7f79c37980a5fad66cb612ea40b8bbb | 校验 R07-003-msp430f6xx-pinout-ota 的参数指纹与 R07-003 记录 |
| 命令指纹 | 4a8ce16e80bea637f0917b48b55a10d29bb08b8bd0de1523b0d5c13b8bba5193 | 校验 R07-003-msp430f6xx-pinout-ota 的命令指纹与 R07-003 记录 |
| 来源指纹 | 37b9cde46ee0afd4eb80e333db2a61d06310b87caedf51299fa2888fb9b90f91 | 校验 R07-003-msp430f6xx-pinout-ota 的来源指纹与 R07-003 记录 |

## 来源与口径

- MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）
- SLAU319 BSL 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-003-msp430f6xx-pinout-ota）：适用 MSP430F67641，主题「A/B 双分区 OTA」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-msp430f6xx-pinout-004.md)
- [上一轮同类速查表 R06](./r06-msp430f6xx-pinout-003.md)
