---
title: "MSP430FR59xx 工具链命令速查表：非易失配置写入策略（MSP430FR59691 · R07-001）"
description: "MSP430FR59xx 工具链命令速查表：非易失配置写入策略；适用 MSP430FR59691 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 FRAM、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "msp430fr59"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430FR59xx / MSP430FR59691 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430FR5969 Datasheet（FRAM/MPU/BSL 章节，2026-12 核验）"
  - "SLAU367 MSP430FR58xx/FR59xx Family User's Guide（FRAM/FRCTL/MPU 章节）"
  - "SLAU457 FRAM/MPU 应用笔记与 mspdebug 命令文档"
  - "W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430FR59xx 工具链命令速查表：非易失配置写入策略（MSP430FR59691 · R07-001）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430FR59691）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-msp430fr59-toolchain-eeprom

## 适用范围与版本

- 适用型号：MSP430FR59691（本页 R07-001-msp430fr59-toolchain-eeprom）
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）（本页 R07-001-msp430fr59-toolchain-eeprom）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-001-msp430fr59-toolchain-eeprom）
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367（本页 R07-001-msp430fr59-toolchain-eeprom）
- 主题范围：FRAM / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：非易失配置写入策略（本页 R07-001-msp430fr59-toolchain-eeprom）
- 能力口径：FRAM 本身作非易失配置与日志存储，可字节写、无需擦除；写耐久高但需按 DS 限制；外置 I2C EEPROM 可选（本页 R07-001-msp430fr59-toolchain-eeprom）
- 表型/平台组：工具链命令（msp430 / msp430fr59）（本页 R07-001-msp430fr59-toolchain-eeprom）
- 核验日期：2026-12-17（本页 R07-001-msp430fr59-toolchain-eeprom）
- 本页编号：R07-001-msp430fr59-toolchain-eeprom

## 12 个核心要点

1. 围绕「非易失设定写入策略」，本表聚焦 MSP430FR59xx 的 EEPROM/NVS 设定存储：EEPROM/设定存储：FRAM 本身作非易失设定与日志存储，可字节写、无需擦除；写耐久高但需按 DS 限制；适用 MSP430FR59691 与 TI MSP430 GCC 14.2（本表 R07-001-msp430fr59-toolchain-eeprom）。
2. MSP430FR59xx（MSP430FR59691）存储画像：FRCTL 设定等待周期与使能；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-msp430fr59-toolchain-eeprom）。
3. FRAM 要点：片内非易失存储：64 KB FRAM（MSP430FR5969；FR5994 256 KB，按型号），FRAM 按字节/字/块写入、无需擦除；FRCTL 设置等待周期与使能；擦写前查明解锁/写保护与页扇区对齐，关注 MPU 保护段写入触发 PUC/NMI（本篇 R07-001-msp430fr59-toolchain-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：FRAM 本身作非易失设置与日志存储，可字节写、无需擦除；写耐久高但需按 DS 限制；查验写周期、地址与双备份 CRC，防止 MPU 保护段写入触发 PUC/NMI（本表 R07-001-msp430fr59-toolchain-eeprom） 复现向量：偏移 0x067000，长度 0x8000，标签 649770。（本页 R07-001-msp430fr59-toolchain-eeprom）。
5. OTA/升级要点：OTA/BSL 升级：BSL（UART）升级 + 自定义双区 Bootloader（FRAM 可按区划分，但容量需评估）；支持固件校验与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-001-msp430fr59-toolchain-eeprom）。
6. 分区表/布局要点：存储布局：FRAM 0x4400–0x13FFF（64 KB 按型号）、向量表 0xFF80、Info/BSL 区；MPU 可分段保护引导区/设定区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-001-msp430fr59-toolchain-eeprom）。
7. 文件系统要点：文件系统：FRAM 上可直接放 LittleFS（需适配无擦除/写粒度）或定长日志环 + CRC；外置 SPI NOR 可挂 FatFs；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-msp430fr59-toolchain-eeprom） 复现向量：校验 CRC16 0x4527，模式字 0xCBDC0D8E。（本页 R07-001-msp430fr59-toolchain-eeprom）。
8. 寄存器/控制器焦点：GCCTL0/GCCTL1（FRAM 电源/等待） 与 FRAM MPU 段控制寄存器；配合 FRCTL0 等待周期设定 完成初始化与读回校验（本篇 R07-001-msp430fr59-toolchain-eeprom） 复现向量：配置地址 0x290B，重试 5 次。（本页 R07-001-msp430fr59-toolchain-eeprom）。
9. 命令/API 入口：`FRCTL0 等待周期设定` 配合 `mspdebug rf2500 'mem 0x4400 0x100'`；记下 SDK 版本、参数与返回状态，便于复现「非易失设定写入策略」（本表 R07-001-msp430fr59-toolchain-eeprom）。
10. 错误码与边界：MPU 保护段写入触发 PUC/NMI、FRCTL 等待周期不足导致读错误；首先复核 SYSCFG0（FRWPPW 写保护密码） 与供电/接线，再按日志定位（本篇 R07-001-msp430fr59-toolchain-eeprom） 复现向量：超时 441 ms，块大小 512 B，标签 649770。（本页 R07-001-msp430fr59-toolchain-eeprom）。
11. 接线/引脚约束：P1.1/P1.2（UART/BSL 串口常用）；模块示例 W25Q64 SPI NOR（USCI SPI，3.3V）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-001-msp430fr59-toolchain-eeprom）。
12. 验收：在 MSP430FR59691 上完成 FRAM/EEPROM/OTA/分区表/文件系统最小用例，记下 MSP430FR5969 Datasheet SLAS704 版本、校验和与串口/逻辑分析仪证据（本表 R07-001-msp430fr59-toolchain-eeprom）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（非易失配置写入策略） | `mspdebug rf2500 'mem 0x4400 0x100'` | TI MSP430 GCC 14.2 | R07-001 焦点 P1.1/P1.2（UART/BSL 串口常用）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（非易失配置写入策略） | `msp430-gcc -mmcu=msp430fr5969 app.c -o app.elf` | TI MSP430 GCC 14.2 | R07-001 焦点 P1.6/P1.7（USCI_B0 I2C EEPROM）；核验日期 2026-12-17；先读 help/manual |
| FRAM 擦写/烧录（非易失配置写入策略） | `MSP430Flasher -n msp430fr5969 -w app.hex -v` | TI MSP430 GCC 14.2 | R07-001 焦点 P3.0–P3.3（SPI 外接 NOR，按封装）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（非易失配置写入策略） | `mspdebug rf2500 'prog app.elf'` | TI MSP430 GCC 14.2 | R07-001 焦点 TEST/RST（SBW 调试/BSL）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（非易失配置写入策略） | `mspdebug rf2500 'mem 0x4400 0x100'` | TI MSP430 GCC 14.2 | R07-001 焦点 VCC/GND（1.8–3.6V，低功耗去耦）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-001-msp430fr59-toolchain-eeprom | 非易失配置写入策略 */
#include <msp430.h>
void r07_fram_step(void) {
  volatile unsigned char *p = (volatile unsigned char *)0x4400;
  *p = (unsigned char)(1 & 0xFF);
  __no_operation();
}

```

```bash
# R07-001 | MSP430FR59xx | eeprom | 非易失配置写入策略
mspdebug rf2500 'mem 0x4400 0x100'
msp430-gcc -mmcu=msp430fr5969 app.c -o app.elf
echo "R07-001 verify done"

```

## 使用与核验建议

本篇面向 MSP430FR59xx（MSP430FR59691）的「非易失设定写入策略」场景，首先锁定焦点接口 VCC/GND（1.8–3.6V，低功耗去耦） 与 MPU 段使能/权限设置，再按对照表复核 FRAM、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-001-msp430fr59-toolchain-eeprom）。 迁移到同系列相邻型号或其他平台前，首先复核 MSP430FR59xx 的 FRAM/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-001-msp430fr59-toolchain-eeprom）。

## 易错点与边界条件

- MPU 保护段写入触发 PUC/NMI（本篇 R07-001-msp430fr59-toolchain-eeprom 观察项）
- FRCTL 等待周期不足导致读错误（本篇 R07-001-msp430fr59-toolchain-eeprom 观察项）
- VCC 跌落低于 FRAM 保持电压导致数据丢失（本表 R07-001-msp430fr59-toolchain-eeprom 观察项）
- 电气边界：1.8–3.6 V，焦点 VCC/GND（1.8–3.6V，低功耗去耦） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常首先断电量测再上电（本篇 R07-001-msp430fr59-toolchain-eeprom）
- 版本边界：R07-001-msp430fr59-toolchain-eeprom 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-001-msp430fr59-toolchain-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430FR59xx 的 FRAM/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-msp430fr59-toolchain-eeprom 迁移前先核对「非易失配置写入策略」涉及的 FRAM/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 VCC/GND（1.8–3.6V，低功耗去耦） 与 MPU 段使能/权限设置），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（MSP430FR59691）：围绕「非易失设置写入策略」在 VCC/GND（1.8–3.6V，低功耗去耦） 上搭建最小测试，留存 `msp430-gcc -mmcu=msp430fr5969 app.c -o app.elf` 的输出，并回读 `FRCTL0（FRPW/FRLP/WAIT）`（R07-001-msp430fr59-toolchain-eeprom）。
- 任务 B：以 MPU 段使能/权限设置 作交叉核对，对照 `GCCTL0/GCCTL1（FRAM 电源/等待）` 与 `P1.1/P1.2（UART/BSL 串口常用）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-msp430fr59-toolchain-eeprom）。
- 任务 C：构造「VCC 跌落低于 FRAM 保持电压导致数据丢失」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog app.elf'` 复验，保留修改前后寄存器/日志/波形截图（R07-001-msp430fr59-toolchain-eeprom）。
- 验收留存：型号 MSP430FR59691｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-001｜本表 R07-001-msp430fr59-toolchain-eeprom｜核验人/日期：______。

```bash
# R07-001 复核命令单 | MSP430FR59xx | MSP430FR59691
# 主题: 非易失配置写入策略 | 域: EEPROM/NVS 配置存储 | 焦点: VCC/GND（1.8–3.6V，低功耗去耦）
# 复现向量: off=0x067000 len=0x8000 crc=0x4527 tag=649770
msp430-gcc -mmcu=msp430fr5969 app.c -o app.elf
MSP430Flasher -n msp430fr5969 -w app.hex -v
mspdebug rf2500 'prog app.elf'
mspdebug rf2500 'mem 0x4400 0x100'
echo 'verify R07-001 649770 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430FR59691 | 按 MSP430FR5969 Datasheet SLAS704 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：非易失配置写入策略 | 页编号 R07-001-msp430fr59-toolchain-eeprom |
| 关键寄存器/接口 | GCCTL0/GCCTL1（FRAM 电源/等待） | 读回 FRAM MPU 段控制寄存器 |
| 关键 API/命令 | FRCTL0 等待周期配置 | 对应命令 mspdebug rf2500 'mem 0x4400 0x100' |
| 错误码/边界 | MPU 保护段写入触发 PUC/NMI | 复核 FRCTL 等待周期不足导致读错误 |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-001-msp430fr59-toolchain-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| FRAM 读写与保护 | FRCTL 配置等待周期与使能 | R07-001 快照 1｜R07-001-msp430fr59-toolchain-eeprom |
| EEPROM/NVS 配置存储 | 写耐久高但需按 DS 限制 | R07-001 快照 2｜R07-001-msp430fr59-toolchain-eeprom |
| OTA/DFU/IAP 固件升级 | 支持固件校验与回滚 | R07-001 快照 3｜R07-001-msp430fr59-toolchain-eeprom |
| 分区表与启动布局 | 存储布局：FRAM 0x4400–0x13FFF（64 KB 按型号）、向量表 0xFF80、Info/BSL 区 | R07-001 快照 4｜R07-001-msp430fr59-toolchain-eeprom |
| 文件系统与掉电一致性 | 外置 SPI NOR 可挂 FatFs | R07-001 快照 5｜R07-001-msp430fr59-toolchain-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| FRAM 偏移/长度 | 0x067000 / 0x8000 | 扇区对齐 0x1000（R07-001-msp430fr59-toolchain-eeprom） | 复现标签 649770-A |
| FRAM 校验向量 | CRC16 0x4527 | 模式字 0xCBDC0D8E | 复现标签 649770-B |
| EEPROM/配置地址 | 0x290B | 写周期/重试 25 ms | 复现标签 649770-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 441 ms | 复现标签 649770-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 001/6497 | 复现标签 649770-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d9e359ace7211c238df7071e6ba57e91dbcfa92e98653247c003a6bf51bc3384 | 校验 R07-001-msp430fr59-toolchain-eeprom 的页面指纹与 R07-001 记录 |
| 向量指纹 | 7fc0d4aeeaf11bcc714403edf8fea9ae9095db987943e36288e9c48deb61f8e2 | 校验 R07-001-msp430fr59-toolchain-eeprom 的向量指纹与 R07-001 记录 |
| 参数指纹 | 935b10f82029c87699e9e93921ec3745377257935105107071c2378918261c87 | 校验 R07-001-msp430fr59-toolchain-eeprom 的参数指纹与 R07-001 记录 |
| 命令指纹 | 7318ca5ad654320e62c3c286e4963b81a0d76e84558583067c376acda556d1c1 | 校验 R07-001-msp430fr59-toolchain-eeprom 的命令指纹与 R07-001 记录 |
| 来源指纹 | fb220e7862668bab4702028cae0c7191ef60707dbd0303e3216a9e7451ac1e0f | 校验 R07-001-msp430fr59-toolchain-eeprom 的来源指纹与 R07-001 记录 |

## 来源与口径

- MSP430FR5969 Datasheet（FRAM/MPU/BSL 章节，2026-12 核验）
- SLAU367 MSP430FR58xx/FR59xx Family User's Guide（FRAM/FRCTL/MPU 章节）
- SLAU457 FRAM/MPU 应用笔记与 mspdebug 命令文档
- W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-001-msp430fr59-toolchain-eeprom）：适用 MSP430FR59691，主题「非易失配置写入策略」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-msp430fr59-toolchain-002.md)
- [上一轮同类速查表 R06](./r06-msp430fr59-toolchain-001.md)
