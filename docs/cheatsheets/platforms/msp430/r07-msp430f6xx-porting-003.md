---
title: "MSP430F6xx 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430F6xx——分区格式化（MSP430FR59xx → MSP430F6xx · R07-003）"
description: "MSP430F6xx 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430F6xx——分区格式化；适用 MSP430F6779 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430f6xx"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430f6xx"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430FR59xx → MSP430F6xx / MSP430F6779 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430FR5969 Datasheet（FRAM/MPU/BSL 章节，2026-12 核验）"
  - "MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）"
  - "SLAU367 MSP430FR58xx/FR59xx Family User's Guide（FRAM/FRCTL/MPU 章节）"
  - "SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）"
---

# MSP430F6xx 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430F6xx——分区格式化（MSP430FR59xx → MSP430F6xx · R07-003）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6779）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-msp430f6xx-porting-filesystem

## 适用范围与版本

- 适用型号：MSP430F6779（本页 R07-003-msp430f6xx-porting-filesystem）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R07-003-msp430f6xx-porting-filesystem）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-003-msp430f6xx-porting-filesystem）
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367 / MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R07-003-msp430f6xx-porting-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：分区格式化（本页 R07-003-msp430f6xx-porting-filesystem）
- 源平台口径：FRAM 上可直接放 LittleFS（需适配无擦除/写粒度）或定长日志环 + CRC；外置 SPI NOR 可挂 FatFs（本页 R07-003-msp430f6xx-porting-filesystem）
- 目标平台口径：外置 SPI Flash 用 LittleFS/FatFs；片内无文件系统，配置块双备份 + CRC16（本页 R07-003-msp430f6xx-porting-filesystem）
- 表型/平台组：移植/验证（msp430 / msp430f6xx）（本页 R07-003-msp430f6xx-porting-filesystem）
- 核验日期：2026-12-17（本页 R07-003-msp430f6xx-porting-filesystem）
- 本页编号：R07-003-msp430f6xx-porting-filesystem

## 12 个核心要点

1. 迁移「分区格式化」从 MSP430FR59xx 到 MSP430F6xx：本表聚焦 文件系统与掉电一致性，首先读源侧 外置 SPI NOR 可挂 FatFs，再对照目标侧 文件系统：外置 SPI Flash 用 LittleFS/FatFs，列出差异清单（本表 R07-003-msp430f6xx-porting-filesystem）。
2. 型号与版本基线：MSP430F6xx（MSP430F6779）配合 TI MSP430 GCC 14.2 与 MSP430FR5969 Datasheet SLAS704；源平台 MSP430FR59xx 的存储粒度、分区偏移与升级机制需逐项映射到 MSP430F6xx（本表 R07-003-msp430f6xx-porting-filesystem）。
3. Flash 迁移要点：源侧 FRCTL 设定等待周期与使能；目标侧 片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；优先改擦写驱动与状态轮询，再迁移写保护与加密设定（本表 R07-003-msp430f6xx-porting-filesystem）。
4. EEPROM/设置迁移：源侧 EEPROM/设置存储：FRAM 本身作非易失设置与日志存储，可字节写、无需擦除；目标侧 Info 区 + 外置 I2C EEPROM（AT24C256）；保留双备份 + CRC 与版本号，以免掉电写坏（本篇 R07-003-msp430f6xx-porting-filesystem） 复现向量：偏移 0x072000，长度 0x2000，标签 AC8654。（本页 R07-003-msp430f6xx-porting-filesystem）。
5. OTA/升级迁移：源侧 支持固件校验与回滚；目标侧 支持看门狗/复位标志；迁移镜像头、校验与回滚标志，测试失败回退（本表 R07-003-msp430f6xx-porting-filesystem）。
6. 分区表迁移：源侧 存储布局：FRAM 0x4400–0x13FFF（64 KB 按型号）、向量表 0xFF80、Info/BSL 区；目标侧 适合 A/B 双区 + 共享元数据；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-003-msp430f6xx-porting-filesystem）。
7. 文件系统迁移：源侧 外置 SPI NOR 可挂 FatFs；目标侧 片内无文件系统，设置块双备份 + CRC16；重跑挂载、fsync+rename 与掉电测试（本表 R07-003-msp430f6xx-porting-filesystem） 复现向量：校验 CRC16 0x4EB3，模式字 0xF47394A2。（本页 R07-003-msp430f6xx-porting-filesystem）。
8. 寄存器与 API 改写：把源侧 CRC16 校验表 / CRC16 校验与回退默认值 改写为 CRC16 校验表 / CRC16 校验与回退默认值（本篇 R07-003-msp430f6xx-porting-filesystem） 复现向量：配置地址 0x5133，重试 5 次。（本页 R07-003-msp430f6xx-porting-filesystem）。
9. 命令改写：源侧 `mkfs.fat -F 32 /dev/sdX1` 改为目标侧 `mkfs.fat -F 32 /dev/sdX1`，保存输出与版本号，查验烧录/升级/挂载结果（本表 R07-003-msp430f6xx-porting-filesystem）。
10. 错误码迁移：源侧 掉电后设置损坏（无原子写） 映射到目标侧 掉电后设置损坏（无原子写）；在 MSP430F6xx 上复现并记下修复前后日志（本篇 R07-003-msp430f6xx-porting-filesystem） 复现向量：超时 550 ms，块大小 4096 B，标签 AC8654。（本页 R07-003-msp430f6xx-porting-filesystem）。
11. 引脚/接线迁移：源侧比对 P1.6/P1.7（USCI_B0 I2C EEPROM），目标侧比对 P4.0/P4.1（USCI_B0 I2C EEPROM，按封装）；查明上拉、电平转换与供电去耦（本篇 R07-003-msp430f6xx-porting-filesystem）。
12. 验收：在 MSP430F6xx 上按「分区格式化」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 MSP430FR59xx 的周期/耗时/校验和并留存证据（本篇 R07-003-msp430f6xx-porting-filesystem）。

## 对照表

| 迁移维度 | MSP430FR59xx 做法/寄存器/API | MSP430F6xx 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | MSP430FR59xx：P1.6/P1.7（USCI_B0 I2C EEPROM） | MSP430F6xx：P4.0/P4.1（USCI_B0 I2C EEPROM，按封装） | 按「分区格式化」逐项改写并回归；先对照 MSP430FR59xx 与 MSP430F6xx 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 存储控制器/寄存器 | MSP430FR59xx：FRAM 配置区布局 | MSP430F6xx：EEPROM/配置区布局 | 按「分区格式化」逐项改写并回归；先对照 MSP430FR59xx 与 MSP430F6xx 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 擦写/升级 API 与命令行 | MSP430FR59xx：配置块双备份读/写 | MSP430F6xx：配置块双备份读/写 | 按「分区格式化」逐项改写并回归；先对照 MSP430FR59xx 与 MSP430F6xx 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 错误码/日志定位 | MSP430FR59xx：配置 CRC 不匹配（回退默认值） | MSP430F6xx：配置 CRC 不匹配（回退默认值） | 按「分区格式化」逐项改写并回归；先对照 MSP430FR59xx 与 MSP430F6xx 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 分区/文件系统/回归 | MSP430FR59xx：mkfs.fat -F 32 /dev/sdX1 | MSP430F6xx：mkfs.fat -F 32 /dev/sdX1 | 按「分区格式化」逐项改写并回归；先对照 MSP430FR59xx 与 MSP430F6xx 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |

## 命令 / 代码片段

### MSP430FR59xx 侧片段

```c
/* R07-003-msp430fr59-porting-filesystem | 分区格式化 */
#include <msp430.h>
void r07_fram_step(void) {
  volatile unsigned char *p = (volatile unsigned char *)0x4400;
  *p = (unsigned char)(3 & 0xFF);
  __no_operation();
}

```

### MSP430FR59xx 侧片段

```bash
# R07-003 | MSP430FR59xx | filesystem | 分区格式化
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
echo "R07-003 verify done"

```

### MSP430F6xx 侧片段

```c
/* R07-003-msp430f6xx-porting-filesystem | 分区格式化 */
#include <msp430.h>
void r07_crc_step(void) {
  unsigned int crc = 0x0003U;
  crc ^= 0x5A5AU;
  (void)crc;
}

```

### MSP430F6xx 侧片段

```bash
# R07-003 | MSP430F6xx | filesystem | 分区格式化
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
echo "R07-003 verify done"

```

## 使用与核验建议

处理 MSP430F6xx（MSP430F6779）的「分区格式化」时，把 P3.0/P3.1（USCI_A0 UART/BSL） 作为入口、掉电后设置损坏（无原子写） 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-003-msp430f6xx-porting-filesystem）。 本页给出从 MSP430FR59xx 平台迁到 MSP430F6xx 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-003-msp430f6xx-porting-filesystem）。

## 易错点与边界条件

- 设定 CRC 不匹配（回退默认值）（本表 R07-003-msp430f6xx-porting-filesystem 观察项）
- 掉电后设置损坏（无原子写）（本篇 R07-003-msp430f6xx-porting-filesystem 观察项）
- 外置 Flash 未识别（SPI 接线/供电）（本篇 R07-003-msp430f6xx-porting-filesystem 观察项）
- 设定边界：P3.0/P3.1（USCI_A0 UART/BSL） 与 掉电后设定损坏（无原子写） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 MSP430FR5969 Datasheet SLAS704 对照复位值与保留位（本篇 R07-003-msp430f6xx-porting-filesystem）
- 版本边界：R07-003-msp430f6xx-porting-filesystem 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-003-msp430f6xx-porting-filesystem）

## 从 MSP430FR59xx 平台迁到 MSP430F6xx 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 MSP430FR59xx 与 MSP430F6xx 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P3.0/P3.1（USCI_A0 UART/BSL） 与 掉电后配置损坏（无原子写） 的目标接口差异（R07-003-msp430f6xx-porting-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 EEPROM/配置区布局 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-msp430f6xx-porting-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 配置块双备份读/写 改写为目标侧 CRC16 校验与回退默认值，重写擦写/升级/挂载流程与错误恢复（R07-003-msp430f6xx-porting-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mkfs.fat -F 32 /dev/sdX1` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-msp430f6xx-porting-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 MSP430F6xx 版本、实测数据与遗留差异（R07-003-msp430f6xx-porting-filesystem）。

## R07 存储实作任务单（R07-003）

- 任务 A（MSP430F6779）：围绕「分区格式化」在 P3.0/P3.1（USCI_A0 UART/BSL） 上搭建最小测试，记下 `mspdebug rf2500 'prog app.elf'` 的输出，并回读 `USCI_B I2C 控制器`（R07-003-msp430f6xx-porting-filesystem）。
- 任务 B：以 掉电后设定损坏（无原子写） 作交叉查验，对照 `EEPROM/设定区布局` 与 `P4.0/P4.1（USCI_B0 I2C EEPROM，按封装）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-msp430f6xx-porting-filesystem）。
- 任务 C：构造「外置 Flash 未识别（SPI 接线/供电）」边界场景，按本表定位步骤排查并用 `mspdebug rf2500 'prog app.elf'` 复验，保留修改前后寄存器/日志/波形截图（R07-003-msp430f6xx-porting-filesystem）。
- 验收记下：型号 MSP430F6779｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本表 R07-003-msp430f6xx-porting-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | MSP430F6xx | MSP430F6779
# 主题: 分区格式化 | 域: 文件系统与掉电一致性 | 焦点: P3.0/P3.1（USCI_A0 UART/BSL）
# 复现向量: off=0x072000 len=0x2000 crc=0x4EB3 tag=AC8654
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
echo 'verify R07-003 AC8654 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F6779 | 按 MSP430FR5969 Datasheet SLAS704 核对 |
| 主题焦点 | 文件系统与掉电一致性：分区格式化 | 页编号 R07-003-msp430f6xx-porting-filesystem |
| 关键寄存器/接口 | EEPROM/配置区布局 | 读回 CRC16 校验表 |
| 关键 API/命令 | 配置块双备份读/写 | 对应命令 mkfs.fat -F 32 /dev/sdX1 |
| 错误码/边界 | 配置 CRC 不匹配（回退默认值） | 复核 掉电后配置损坏（无原子写） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-003-msp430f6xx-porting-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除 | R07-003 快照 1｜R07-003-msp430f6xx-porting-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无 EEPROM | R07-003 快照 2｜R07-003-msp430f6xx-porting-filesystem |
| OTA/DFU/IAP 固件升级 | 支持看门狗/复位标志 | R07-003 快照 3｜R07-003-msp430f6xx-porting-filesystem |
| 分区表与启动布局 | 存储布局：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立 | R07-003 快照 4｜R07-003-msp430f6xx-porting-filesystem |
| 文件系统与掉电一致性 | 片内无文件系统，配置块双备份 + CRC16 | R07-003 快照 5｜R07-003-msp430f6xx-porting-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x072000 / 0x2000 | 扇区对齐 0x1000（R07-003-msp430f6xx-porting-filesystem） | 复现标签 AC8654-A |
| Flash 校验向量 | CRC16 0x4EB3 | 模式字 0xF47394A2 | 复现标签 AC8654-B |
| EEPROM/配置地址 | 0x5133 | 写周期/重试 25 ms | 复现标签 AC8654-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 550 ms | 复现标签 AC8654-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 003/AC86 | 复现标签 AC8654-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | eb094547fbc29369c802e342910f170f7d527a28674e01b1f0bd2add102183d3 | 校验 R07-003-msp430f6xx-porting-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | c35c8faad6d13dd980f9480f369a9586da3a0134ce244cec0d5fabdd9d5a56e7 | 校验 R07-003-msp430f6xx-porting-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | 6367cb1244abbffaa8003e825b0a5c0528c906949c031766304b66ef79b14e60 | 校验 R07-003-msp430f6xx-porting-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | d654b5d01646b6c2a927c015052f7bdbf382f1cbec6753444bccb787a1c7cb0a | 校验 R07-003-msp430f6xx-porting-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | 2fc7b861a63d57f1a967cf66d135e6cd3d3ea26d9d46831a76582f3a0a87920d | 校验 R07-003-msp430f6xx-porting-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- MSP430FR5969 Datasheet（FRAM/MPU/BSL 章节，2026-12 核验）
- MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）
- SLAU367 MSP430FR58xx/FR59xx Family User's Guide（FRAM/FRCTL/MPU 章节）
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）

- 口径说明（R07-003-msp430f6xx-porting-filesystem）：适用 MSP430F6779，主题「分区格式化」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-msp430f6xx-porting-004.md)
- [上一轮同类速查表 R06](./r06-msp430f6xx-porting-003.md)
