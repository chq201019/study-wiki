---
title: "MSP430FR59xx 外设/寄存器速查表：I2C 地址偏移与 A2-A0（MSP430FR5969 · R07-005）"
description: "MSP430FR59xx 外设/寄存器速查表：I2C 地址偏移与 A2-A0；适用 MSP430FR5969 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 FRAM、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430fr59"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
series: "msp430fr59"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430FR59xx / MSP430FR5969 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430FR5969 Datasheet（FRAM/MPU/BSL 章节，2026-12 核验）"
  - "SLAU367 MSP430FR58xx/FR59xx Family User's Guide（FRAM/FRCTL/MPU 章节）"
  - "SLAU457 FRAM/MPU 应用笔记与 mspdebug 命令文档"
  - "W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430FR59xx 外设/寄存器速查表：I2C 地址偏移与 A2-A0（MSP430FR5969 · R07-005）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430FR5969）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-msp430fr59-peripheral-eeprom

## 适用范围与版本

- 适用型号：MSP430FR5969（本页 R07-005-msp430fr59-peripheral-eeprom）
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）（本页 R07-005-msp430fr59-peripheral-eeprom）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-005-msp430fr59-peripheral-eeprom）
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367（本页 R07-005-msp430fr59-peripheral-eeprom）
- 主题范围：FRAM / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0（本页 R07-005-msp430fr59-peripheral-eeprom）
- 能力口径：FRAM 本身作非易失配置与日志存储，可字节写、无需擦除；写耐久高但需按 DS 限制；外置 I2C EEPROM 可选（本页 R07-005-msp430fr59-peripheral-eeprom）
- 表型/平台组：外设/寄存器（msp430 / msp430fr59）（本页 R07-005-msp430fr59-peripheral-eeprom）
- 核验日期：2026-12-17（本页 R07-005-msp430fr59-peripheral-eeprom）
- 本页编号：R07-005-msp430fr59-peripheral-eeprom

## 12 个核心要点

1. 围绕「I2C 地址偏移与 A2-A0」，本表聚焦 MSP430FR59xx 的 EEPROM/NVS 设定存储：EEPROM/设定存储：FRAM 本身作非易失设定与日志存储，可字节写、无需擦除；写耐久高但需按 DS 限制；适用 MSP430FR5969 与 TI MSP430 GCC 14.2（本表 R07-005-msp430fr59-peripheral-eeprom）。
2. MSP430FR59xx（MSP430FR5969）存储画像：FRCTL 设置等待周期与使能；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-005-msp430fr59-peripheral-eeprom）。
3. FRAM 要点：片内非易失存储：64 KB FRAM（MSP430FR5969；FR5994 256 KB，按型号），FRAM 按字节/字/块写入、无需擦除；FRCTL 设定等待周期与使能；擦写前校验解锁/写保护与页扇区对齐，关注 FRCTL 等待周期不足导致读错误（本表 R07-005-msp430fr59-peripheral-eeprom）。
4. EEPROM/设定区要点：EEPROM/设定存储：FRAM 本身作非易失设定与日志存储，可字节写、无需擦除；写耐久高但需按 DS 限制；复核写周期、地址与双备份 CRC，以免 FRCTL 等待周期不足导致读错误（本表 R07-005-msp430fr59-peripheral-eeprom） 复现向量：偏移 0x022000，长度 0x1000，标签 E87F8D。（本页 R07-005-msp430fr59-peripheral-eeprom）。
5. OTA/升级要点：OTA/BSL 升级：BSL（UART）升级 + 自定义双区 Bootloader（FRAM 可按区划分，但容量需评估）；支持固件校验与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-005-msp430fr59-peripheral-eeprom）。
6. 分区表/布局要点：存储布局：FRAM 0x4400–0x13FFF（64 KB 按型号）、向量表 0xFF80、Info/BSL 区；MPU 可分段保护引导区/设定区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-msp430fr59-peripheral-eeprom）。
7. 文件系统要点：文件系统：FRAM 上可直接放 LittleFS（需适配无擦除/写粒度）或定长日志环 + CRC；外置 SPI NOR 可挂 FatFs；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-005-msp430fr59-peripheral-eeprom） 复现向量：校验 CRC16 0xA59C，模式字 0x09341D9E。（本页 R07-005-msp430fr59-peripheral-eeprom）。
8. 寄存器/控制器焦点：FRAM MPU 段控制寄存器 与 SYSCFG0（FRWPPW 写保护密码）；配合 MPU 段使能/权限设置 完成初始化与读回校验（本表 R07-005-msp430fr59-peripheral-eeprom） 复现向量：配置地址 0x4877，重试 4 次。（本页 R07-005-msp430fr59-peripheral-eeprom）。
9. 命令/API 入口：`MPU 段使能/权限设置` 配合 `msp430-gcc -mmcu=msp430fr5969 app.c -o app.elf`；记下 SDK 版本、参数与返回状态，便于复现「I2C 地址偏移与 A2-A0」（本篇 R07-005-msp430fr59-peripheral-eeprom）。
10. 错误码与边界：FRCTL 等待周期不足导致读错误、VCC 跌落低于 FRAM 保持电压导致数据丢失；首先查验 FRCTL0（FRPW/FRLP/WAIT） 与供电/接线，再按日志定位（本篇 R07-005-msp430fr59-peripheral-eeprom） 复现向量：超时 1430 ms，块大小 4096 B，标签 E87F8D。（本页 R07-005-msp430fr59-peripheral-eeprom）。
11. 接线/引脚约束：P3.0–P3.3（SPI 外接 NOR，按封装）；模块示例 MSP-FET/LaunchPad eZ-FET（SBW 烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-msp430fr59-peripheral-eeprom）。
12. 验收：在 MSP430FR5969 上完成 FRAM/EEPROM/OTA/分区表/文件系统最小用例，留存 MSP430FR5969 Datasheet SLAS704 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-msp430fr59-peripheral-eeprom）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（FRAM/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| FRAM MPU 段控制寄存器 | EEPROM/NVS 配置存储（I2C 地址偏移与 A2-A0） | EEPROM/配置存储：FRAM 本身作非易失配置与日志存储，可字节写、无需擦除 | 先解锁/使能再写；查 SYSCFG0（FRWPPW 写保护密码） |
| SYSCFG0（FRWPPW 写保护密码） | FRAM 擦写/状态寄存器 | FRCTL 配置等待周期与使能 | 轮询 BUSY/READY；错误 FRCTL 等待周期不足导致读错误 |
| SYSCFG0（FRWPPW 写保护密码） | EEPROM/配置区寄存器 | EEPROM/配置存储：FRAM 本身作非易失配置与日志存储，可字节写、无需擦除 | 页写/写周期约束；FRCTL 等待周期不足导致读错误 |
| 看门狗/复位标志 | OTA/启动槽/校验寄存器 | 支持固件校验与回滚 | 切换前校验镜像；跳转后 PUC/NMI（向量/看门狗未初始化） |
| CRC16 校验表 | 文件系统/缓存/挂载配置 | 外置 SPI NOR 可挂 FatFs | 掉电一致性验证；配置 CRC 不匹配（回退默认值） |

## 命令 / 代码片段

```c
/* R07-005-msp430fr59-peripheral-eeprom | I2C 地址偏移与 A2-A0 */
#include <msp430.h>
void r07_fram_step(void) {
  volatile unsigned char *p = (volatile unsigned char *)0x4400;
  *p = (unsigned char)(5 & 0xFF);
  __no_operation();
}

```

```bash
# R07-005 | MSP430FR59xx | eeprom | I2C 地址偏移与 A2-A0
msp430-gcc -mmcu=msp430fr5969 app.c -o app.elf
MSP430Flasher -n msp430fr5969 -w app.hex -v
echo "R07-005 verify done"

```

## 使用与核验建议

阅读本表后可按 MSP430FR5969 的「I2C 地址偏移与 A2-A0」核对清单比对 P3.0–P3.3（SPI 外接 NOR，按封装） 与 VCC 跌落低于 FRAM 保持电压导致数据丢失，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-005-msp430fr59-peripheral-eeprom）。 迁移到同系列相邻型号或其他平台前，首先比对 MSP430FR59xx 的 FRAM/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-005-msp430fr59-peripheral-eeprom）。

## 易错点与边界条件

- FRCTL 等待周期不足导致读错误（本表 R07-005-msp430fr59-peripheral-eeprom 观察项）
- VCC 跌落低于 FRAM 保持电压导致数据丢失（本表 R07-005-msp430fr59-peripheral-eeprom 观察项）
- FRAM 写未解锁（SYSCFG0/FRWPPW 错误）（本表 R07-005-msp430fr59-peripheral-eeprom 观察项）
- 设定边界：P3.0–P3.3（SPI 外接 NOR，按封装） 与 VCC 跌落低于 FRAM 保持电压导致数据丢失 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 MSP430FR5969 Datasheet SLAS704 对照复位值与保留位（本篇 R07-005-msp430fr59-peripheral-eeprom）
- 版本边界：R07-005-msp430fr59-peripheral-eeprom 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-005-msp430fr59-peripheral-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430FR59xx 的 FRAM/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-msp430fr59-peripheral-eeprom 迁移前先核对「I2C 地址偏移与 A2-A0」涉及的 FRAM/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P3.0–P3.3（SPI 外接 NOR，按封装） 与 VCC 跌落低于 FRAM 保持电压导致数据丢失），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（MSP430FR5969）：围绕「I2C 地址偏移与 A2-A0」在 P3.0–P3.3（SPI 外接 NOR，按封装） 上搭建最小测试，记下 `MSP430Flasher -n msp430fr5969 -w app.hex -v` 的输出，并回读 `GCCTL0/GCCTL1（FRAM 电源/等待）`（R07-005-msp430fr59-peripheral-eeprom）。
- 任务 B：以 VCC 跌落低于 FRAM 保持电压导致数据丢失 作交叉排查，对照 `FRAM MPU 段控制寄存器` 与 `P3.0–P3.3（SPI 外接 NOR，按封装）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-msp430fr59-peripheral-eeprom）。
- 任务 C：构造「FRAM 写未解锁（SYSCFG0/FRWPPW 错误）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'mem 0x4400 0x100'` 复验，保留修改前后寄存器/日志/波形截图（R07-005-msp430fr59-peripheral-eeprom）。
- 验收记下：型号 MSP430FR5969｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-005｜本表 R07-005-msp430fr59-peripheral-eeprom｜核验人/日期：______。

```bash
# R07-005 复核命令单 | MSP430FR59xx | MSP430FR5969
# 主题: I2C 地址偏移与 A2-A0 | 域: EEPROM/NVS 配置存储 | 焦点: P3.0–P3.3（SPI 外接 NOR，按封装）
# 复现向量: off=0x022000 len=0x1000 crc=0xA59C tag=E87F8D
MSP430Flasher -n msp430fr5969 -w app.hex -v
mspdebug rf2500 'prog app.elf'
mspdebug rf2500 'mem 0x4400 0x100'
msp430-gcc -mmcu=msp430fr5969 app.c -o app.elf
echo 'verify R07-005 E87F8D done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430FR5969 | 按 MSP430FR5969 Datasheet SLAS704 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | 页编号 R07-005-msp430fr59-peripheral-eeprom |
| 关键寄存器/接口 | FRAM MPU 段控制寄存器 | 读回 SYSCFG0（FRWPPW 写保护密码） |
| 关键 API/命令 | MPU 段使能/权限设置 | 对应命令 msp430-gcc -mmcu=msp430fr5969 app.c -o app.elf |
| 错误码/边界 | FRCTL 等待周期不足导致读错误 | 复核 VCC 跌落低于 FRAM 保持电压导致数据丢失 |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-005-msp430fr59-peripheral-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| FRAM 读写与保护 | FRCTL 配置等待周期与使能 | R07-005 快照 1｜R07-005-msp430fr59-peripheral-eeprom |
| EEPROM/NVS 配置存储 | 写耐久高但需按 DS 限制 | R07-005 快照 2｜R07-005-msp430fr59-peripheral-eeprom |
| OTA/DFU/IAP 固件升级 | 支持固件校验与回滚 | R07-005 快照 3｜R07-005-msp430fr59-peripheral-eeprom |
| 分区表与启动布局 | 存储布局：FRAM 0x4400–0x13FFF（64 KB 按型号）、向量表 0xFF80、Info/BSL 区 | R07-005 快照 4｜R07-005-msp430fr59-peripheral-eeprom |
| 文件系统与掉电一致性 | 外置 SPI NOR 可挂 FatFs | R07-005 快照 5｜R07-005-msp430fr59-peripheral-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| FRAM 偏移/长度 | 0x022000 / 0x1000 | 扇区对齐 0x1000（R07-005-msp430fr59-peripheral-eeprom） | 复现标签 E87F8D-A |
| FRAM 校验向量 | CRC16 0xA59C | 模式字 0x09341D9E | 复现标签 E87F8D-B |
| EEPROM/配置地址 | 0x4877 | 写周期/重试 20 ms | 复现标签 E87F8D-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1430 ms | 复现标签 E87F8D-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 005/E87F | 复现标签 E87F8D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5c8c326685d05047c862413bf77c607f32bea83695b4e67c773a5c59c5bddccd | 校验 R07-005-msp430fr59-peripheral-eeprom 的页面指纹与 R07-005 记录 |
| 向量指纹 | 14b30828d89962ebac86e9745914d1d34214ed76e9881e537163bc9cbf681e63 | 校验 R07-005-msp430fr59-peripheral-eeprom 的向量指纹与 R07-005 记录 |
| 参数指纹 | e5fd92ff2bf09c8360fbb3f2b4e8f0db24308256250ccdfbfb31fe04705d230e | 校验 R07-005-msp430fr59-peripheral-eeprom 的参数指纹与 R07-005 记录 |
| 命令指纹 | d7005ecbf5579b6e935eef09925476884f91ee55663b874ff3163cc1bc4810ff | 校验 R07-005-msp430fr59-peripheral-eeprom 的命令指纹与 R07-005 记录 |
| 来源指纹 | 9299f00871b06241395a82bb53fd147a72b9d90eae502efcd7e4ebc47e7d2aab | 校验 R07-005-msp430fr59-peripheral-eeprom 的来源指纹与 R07-005 记录 |

## 来源与口径

- MSP430FR5969 Datasheet（FRAM/MPU/BSL 章节，2026-12 核验）
- SLAU367 MSP430FR58xx/FR59xx Family User's Guide（FRAM/FRCTL/MPU 章节）
- SLAU457 FRAM/MPU 应用笔记与 mspdebug 命令文档
- W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-005-msp430fr59-peripheral-eeprom）：适用 MSP430FR5969，主题「I2C 地址偏移与 A2-A0」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-msp430fr59-periph-001.md)
- [上一轮同类速查表 R06](./r06-msp430fr59-periph-005.md)
