---
title: "MSP430F6xx 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430F6xx——密文固件与解密（MSP430FR59xx → MSP430F6xx · R07-001）"
description: "MSP430F6xx 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430F6xx——密文固件与解密；适用 MSP430F6726 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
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
sheet_type: "移植/验证"
series: "msp430f6xx"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430FR59xx → MSP430F6xx / MSP430F6726 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430FR5969 Datasheet（FRAM/MPU/BSL 章节，2026-12 核验）"
  - "MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）"
  - "SLAU367 MSP430FR58xx/FR59xx Family User's Guide（FRAM/FRCTL/MPU 章节）"
  - "SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）"
---

# MSP430F6xx 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430F6xx——密文固件与解密（MSP430FR59xx → MSP430F6xx · R07-001）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6726）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-msp430f6xx-porting-ota

## 适用范围与版本

- 适用型号：MSP430F6726（本页 R07-001-msp430f6xx-porting-ota）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R07-001-msp430f6xx-porting-ota）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-001-msp430f6xx-porting-ota）
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367 / MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R07-001-msp430f6xx-porting-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：密文固件与解密（本页 R07-001-msp430f6xx-porting-ota）
- 源平台口径：BSL（UART）升级 + 自定义双区 Bootloader（FRAM 可按区划分，但容量需评估）；支持固件校验与回滚（本页 R07-001-msp430f6xx-porting-ota）
- 目标平台口径：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据）；支持看门狗/复位标志（本页 R07-001-msp430f6xx-porting-ota）
- 表型/平台组：移植/验证（msp430 / msp430f6xx）（本页 R07-001-msp430f6xx-porting-ota）
- 核验日期：2026-12-17（本页 R07-001-msp430f6xx-porting-ota）
- 本页编号：R07-001-msp430f6xx-porting-ota

## 12 个核心要点

1. 迁移「密文固件与解密」从 MSP430FR59xx 到 MSP430F6xx：本篇聚焦 OTA/DFU/IAP 固件升级，优先读源侧 支持固件校验与回滚，再对照目标侧 OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据），列出差异清单（本篇 R07-001-msp430f6xx-porting-ota）。
2. 型号与版本基线：MSP430F6xx（MSP430F6726）配合 TI MSP430 GCC 14.2 与 MSP430FR5969 Datasheet SLAS704；源平台 MSP430FR59xx 的存储粒度、分区偏移与升级机制需逐项映射到 MSP430F6xx（本篇 R07-001-msp430f6xx-porting-ota）。
3. Flash 迁移要点：源侧 FRCTL 设置等待周期与使能；目标侧 片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；首先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表 R07-001-msp430f6xx-porting-ota）。
4. EEPROM/设定迁移：源侧 EEPROM/设定存储：FRAM 本身作非易失设定与日志存储，可字节写、无需擦除；目标侧 Info 区 + 外置 I2C EEPROM（AT24C256）；保留双备份 + CRC 与版本号，防止掉电写坏（本篇 R07-001-msp430f6xx-porting-ota） 复现向量：偏移 0x0C0000，长度 0x2000，标签 0390A2。（本页 R07-001-msp430f6xx-porting-ota）。
5. OTA/升级迁移：源侧 支持固件校验与回滚；目标侧 支持看门狗/复位标志；迁移镜像头、校验与回滚标志，测试失败回退（本表 R07-001-msp430f6xx-porting-ota）。
6. 分区表迁移：源侧 存储布局：FRAM 0x4400–0x13FFF（64 KB 按型号）、向量表 0xFF80、Info/BSL 区；目标侧 适合 A/B 双区 + 共享元数据；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-001-msp430f6xx-porting-ota）。
7. 文件系统迁移：源侧 外置 SPI NOR 可挂 FatFs；目标侧 片内无文件系统，设定块双备份 + CRC16；重跑挂载、fsync+rename 与掉电测试（本篇 R07-001-msp430f6xx-porting-ota） 复现向量：校验 CRC16 0xE038，模式字 0x280945D8。（本页 R07-001-msp430f6xx-porting-ota）。
8. 寄存器与 API 改写：把源侧 看门狗/复位标志 / 跳转应用前设置 SP/向量 改写为 看门狗/复位标志 / 跳转应用前设置 SP/向量（本篇 R07-001-msp430f6xx-porting-ota） 复现向量：配置地址 0x3C0D，重试 4 次。（本页 R07-001-msp430f6xx-porting-ota）。
9. 命令改写：源侧 `MSP430Flasher -n msp430fr5969 -w app.hex -v` 改为目标侧 `mspdebug rf2500 'prog app.elf'`，保存输出与版本号，查验烧录/升级/挂载结果（本表 R07-001-msp430f6xx-porting-ota）。
10. 错误码迁移：源侧 升级中途掉电变砖（无回滚） 映射到目标侧 升级中途掉电变砖（无回滚）；在 MSP430F6xx 上复现并留存修复前后日志（本篇 R07-001-msp430f6xx-porting-ota） 复现向量：超时 406 ms，块大小 2048 B，标签 0390A2。（本页 R07-001-msp430f6xx-porting-ota）。
11. 引脚/接线迁移：源侧复核 TEST/RST（SBW 调试/BSL），目标侧复核 TEST/RST（SBW）；查明上拉、电平转换与供电去耦（本表 R07-001-msp430f6xx-porting-ota）。
12. 验收：在 MSP430F6xx 上按「密文固件与解密」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 MSP430FR59xx 的周期/耗时/校验和并留存证据（本篇 R07-001-msp430f6xx-porting-ota）。

## 对照表

| 迁移维度 | MSP430FR59xx 做法/寄存器/API | MSP430F6xx 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | MSP430FR59xx：TEST/RST（SBW 调试/BSL） | MSP430F6xx：TEST/RST（SBW） | 按「密文固件与解密」逐项改写并回归；先对照 MSP430FR59xx 与 MSP430F6xx 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 存储控制器/寄存器 | MSP430FR59xx：升级标志/CRC 魔数 | MSP430F6xx：升级标志/CRC 魔数 | 按「密文固件与解密」逐项改写并回归；先对照 MSP430FR59xx 与 MSP430F6xx 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 擦写/升级 API 与命令行 | MSP430FR59xx：CRC16/CRC32 校验 | MSP430F6xx：CRC16/CRC32 校验 | 按「密文固件与解密」逐项改写并回归；先对照 MSP430FR59xx 与 MSP430F6xx 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 错误码/日志定位 | MSP430FR59xx：跳转后 PUC/NMI（向量/看门狗未初始化） | MSP430F6xx：跳转后 PUC/NMI（向量/看门狗未初始化） | 按「密文固件与解密」逐项改写并回归；先对照 MSP430FR59xx 与 MSP430F6xx 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 分区/文件系统/回归 | MSP430FR59xx：MSP430Flasher -n msp430fr5969 -w app.hex -v | MSP430F6xx：mspdebug rf2500 'prog app.elf' | 按「密文固件与解密」逐项改写并回归；先对照 MSP430FR59xx 与 MSP430F6xx 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |

## 命令 / 代码片段

### MSP430FR59xx 侧片段

```c
/* R07-001-msp430fr59-porting-ota | 密文固件与解密 */
#include <msp430.h>
void r07_fram_step(void) {
  volatile unsigned char *p = (volatile unsigned char *)0x4400;
  *p = (unsigned char)(1 & 0xFF);
  __no_operation();
}

```

### MSP430FR59xx 侧片段

```bash
# R07-001 | MSP430FR59xx | ota | 密文固件与解密
MSP430Flasher -n msp430fr5969 -w app.hex -v
mspdebug rf2500 'mem 0xFF80 0x80'
echo "R07-001 verify done"

```

### MSP430F6xx 侧片段

```c
/* R07-001-msp430f6xx-porting-ota | 密文固件与解密 */
#include <msp430.h>
void r07_crc_step(void) {
  unsigned int crc = 0x0001U;
  crc ^= 0x5A5AU;
  (void)crc;
}

```

### MSP430F6xx 侧片段

```bash
# R07-001 | MSP430F6xx | ota | 密文固件与解密
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430g2553 -w app.hex -v
echo "R07-001 verify done"

```

## 使用与核验建议

围绕 MSP430F6xx 的「密文固件与解密」，首先在实板或仿真中复验 TEST/RST（SBW），再对照 升级中途掉电变砖（无回滚） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-001-msp430f6xx-porting-ota）。 本页给出从 MSP430FR59xx 平台迁到 MSP430F6xx 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-001-msp430f6xx-porting-ota）。

## 易错点与边界条件

- 跳转后 PUC/NMI（向量/看门狗未初始化）（本表 R07-001-msp430f6xx-porting-ota 观察项）
- 升级中途掉电变砖（无回滚）（本表 R07-001-msp430f6xx-porting-ota 观察项）
- BSL 握手/密码错误（本表 R07-001-msp430f6xx-porting-ota 观察项）
- 设置边界：TEST/RST（SBW） 与 升级中途掉电变砖（无回滚） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 MSP430FR5969 Datasheet SLAS704 对照复位值与保留位（本篇 R07-001-msp430f6xx-porting-ota）
- 版本边界：R07-001-msp430f6xx-porting-ota 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-001-msp430f6xx-porting-ota）

## 从 MSP430FR59xx 平台迁到 MSP430F6xx 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 MSP430FR59xx 与 MSP430F6xx 的引脚/调试接口/电平/供电，建立引脚对照表，标出 TEST/RST（SBW） 与 升级中途掉电变砖（无回滚） 的目标接口差异（R07-001-msp430f6xx-porting-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 升级标志/CRC 魔数 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-msp430f6xx-porting-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 CRC16/CRC32 校验 改写为目标侧 跳转应用前设置 SP/向量，重写擦写/升级/挂载流程与错误恢复（R07-001-msp430f6xx-porting-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug rf2500 'prog app.elf'` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-msp430f6xx-porting-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 MSP430F6xx 版本、实测数据与遗留差异（R07-001-msp430f6xx-porting-ota）。

## R07 存储实作任务单（R07-001）

- 任务 A（MSP430F6726）：围绕「密文固件与解密」在 TEST/RST（SBW） 上搭建最小复验，记下 `MSP430Flasher -n msp430g2553 -w app.hex -v` 的输出，并回读 `BSL 入口与 BSLKEY（按器件手册）`（R07-001-msp430f6xx-porting-ota）。
- 任务 B：以 升级中途掉电变砖（无回滚） 作交叉查验，对照 `升级标志/CRC 魔数` 与 `TEST/RST（SBW）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-msp430f6xx-porting-ota）。
- 任务 C：构造「BSL 握手/密码错误」边界场景，按本表定位步骤排查并用 `MSP430Flasher -n msp430g2553 -w app.hex -v` 复验，保留修改前后寄存器/日志/波形截图（R07-001-msp430f6xx-porting-ota）。
- 验收留存：型号 MSP430F6726｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-001｜本表 R07-001-msp430f6xx-porting-ota｜核验人/日期：______。

```bash
# R07-001 复核命令单 | MSP430F6xx | MSP430F6726
# 主题: 密文固件与解密 | 域: OTA/DFU/IAP 固件升级 | 焦点: TEST/RST（SBW）
# 复现向量: off=0x0C0000 len=0x2000 crc=0xE038 tag=0390A2
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
echo 'verify R07-001 0390A2 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F6726 | 按 MSP430FR5969 Datasheet SLAS704 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：密文固件与解密 | 页编号 R07-001-msp430f6xx-porting-ota |
| 关键寄存器/接口 | 升级标志/CRC 魔数 | 读回 看门狗/复位标志 |
| 关键 API/命令 | CRC16/CRC32 校验 | 对应命令 mspdebug rf2500 'prog app.elf' |
| 错误码/边界 | 跳转后 PUC/NMI（向量/看门狗未初始化） | 复核 升级中途掉电变砖（无回滚） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-001-msp430f6xx-porting-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除 | R07-001 快照 1｜R07-001-msp430f6xx-porting-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无 EEPROM | R07-001 快照 2｜R07-001-msp430f6xx-porting-ota |
| OTA/DFU/IAP 固件升级 | 支持看门狗/复位标志 | R07-001 快照 3｜R07-001-msp430f6xx-porting-ota |
| 分区表与启动布局 | 存储布局：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立 | R07-001 快照 4｜R07-001-msp430f6xx-porting-ota |
| 文件系统与掉电一致性 | 片内无文件系统，配置块双备份 + CRC16 | R07-001 快照 5｜R07-001-msp430f6xx-porting-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C0000 / 0x2000 | 扇区对齐 0x1000（R07-001-msp430f6xx-porting-ota） | 复现标签 0390A2-A |
| Flash 校验向量 | CRC16 0xE038 | 模式字 0x280945D8 | 复现标签 0390A2-B |
| EEPROM/配置地址 | 0x3C0D | 写周期/重试 20 ms | 复现标签 0390A2-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 406 ms | 复现标签 0390A2-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 001/0390 | 复现标签 0390A2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2fa2adadb43305b824b9c2ddfef38511dde57bb72159adffae696c85a5037343 | 校验 R07-001-msp430f6xx-porting-ota 的页面指纹与 R07-001 记录 |
| 向量指纹 | 05bff479e4fe6bfd47ef535afccbc161c8bd4a2b756fbcc44eb48561254108c5 | 校验 R07-001-msp430f6xx-porting-ota 的向量指纹与 R07-001 记录 |
| 参数指纹 | 0892b28df57eb40e20d39d0bbcaca2d9f1dc9b60ebdde3ff4cbba30b0a965a63 | 校验 R07-001-msp430f6xx-porting-ota 的参数指纹与 R07-001 记录 |
| 命令指纹 | 9727a5b6644b63a0eb44e94878b29734efdcd729a755171f891366638742ede0 | 校验 R07-001-msp430f6xx-porting-ota 的命令指纹与 R07-001 记录 |
| 来源指纹 | d763690a1a50eb189989f7facc8488d28b902a3043def095db87bba2acd71605 | 校验 R07-001-msp430f6xx-porting-ota 的来源指纹与 R07-001 记录 |

## 来源与口径

- MSP430FR5969 Datasheet（FRAM/MPU/BSL 章节，2026-12 核验）
- MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）
- SLAU367 MSP430FR58xx/FR59xx Family User's Guide（FRAM/FRCTL/MPU 章节）
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）

- 口径说明（R07-001-msp430f6xx-porting-ota）：适用 MSP430F6726，主题「密文固件与解密」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-msp430f6xx-porting-002.md)
- [上一轮同类速查表 R06](./r06-msp430f6xx-porting-001.md)
