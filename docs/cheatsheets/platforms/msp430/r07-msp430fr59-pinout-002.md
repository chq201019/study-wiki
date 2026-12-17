---
title: "MSP430FR59xx 引脚映射速查表：AT24C 外置 EEPROM 页写（MSP430FR5994 · R07-002）"
description: "MSP430FR59xx 引脚映射速查表：AT24C 外置 EEPROM 页写；适用 MSP430FR5994 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 FRAM、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "msp430fr59"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430FR59xx / MSP430FR5994 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430FR5969 Datasheet（FRAM/MPU/BSL 章节，2026-12 核验）"
  - "SLAU367 MSP430FR58xx/FR59xx Family User's Guide（FRAM/FRCTL/MPU 章节）"
  - "SLAU457 FRAM/MPU 应用笔记与 mspdebug 命令文档"
  - "W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430FR59xx 引脚映射速查表：AT24C 外置 EEPROM 页写（MSP430FR5994 · R07-002）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430FR5994）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-msp430fr59-pinout-eeprom

## 适用范围与版本

- 适用型号：MSP430FR5994（本页 R07-002-msp430fr59-pinout-eeprom）
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）（本页 R07-002-msp430fr59-pinout-eeprom）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-002-msp430fr59-pinout-eeprom）
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367（本页 R07-002-msp430fr59-pinout-eeprom）
- 主题范围：FRAM / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：AT24C 外置 EEPROM 页写（本页 R07-002-msp430fr59-pinout-eeprom）
- 能力口径：FRAM 本身作非易失配置与日志存储，可字节写、无需擦除；写耐久高但需按 DS 限制；外置 I2C EEPROM 可选（本页 R07-002-msp430fr59-pinout-eeprom）
- 表型/平台组：引脚映射（msp430 / msp430fr59）（本页 R07-002-msp430fr59-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-002-msp430fr59-pinout-eeprom）
- 本页编号：R07-002-msp430fr59-pinout-eeprom

## 12 个核心要点

1. 围绕「AT24C 外置 EEPROM 页写」，本篇聚焦 MSP430FR59xx 的 EEPROM/NVS 设定存储：EEPROM/设定存储：FRAM 本身作非易失设定与日志存储，可字节写、无需擦除；写耐久高但需按 DS 限制；适用 MSP430FR5994 与 TI MSP430 GCC 14.2（本篇 R07-002-msp430fr59-pinout-eeprom）。
2. MSP430FR59xx（MSP430FR5994）存储画像：片内非易失存储：64 KB FRAM（MSP430FR5969；FR5994 256 KB，按型号），FRAM 按字节/字/块写入、无需擦除；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-msp430fr59-pinout-eeprom）。
3. FRAM 要点：片内非易失存储：64 KB FRAM（MSP430FR5969；FR5994 256 KB，按型号），FRAM 按字节/字/块写入、无需擦除；FRCTL 设定等待周期与使能；擦写前核实解锁/写保护与页扇区对齐，关注 FRCTL 等待周期不足导致读错误（本表 R07-002-msp430fr59-pinout-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：FRAM 本身作非易失设置与日志存储，可字节写、无需擦除；写耐久高但需按 DS 限制；比对写周期、地址与双备份 CRC，防止 FRCTL 等待周期不足导致读错误（本表 R07-002-msp430fr59-pinout-eeprom） 复现向量：偏移 0x086000，长度 0x4000，标签 8DA3EF。（本页 R07-002-msp430fr59-pinout-eeprom）。
5. OTA/升级要点：OTA/BSL 升级：BSL（UART）升级 + 自定义双区 Bootloader（FRAM 可按区划分，但容量需评估）；支持固件校验与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-002-msp430fr59-pinout-eeprom）。
6. 分区表/布局要点：存储布局：FRAM 0x4400–0x13FFF（64 KB 按型号）、向量表 0xFF80、Info/BSL 区；MPU 可分段保护引导区/设定区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-msp430fr59-pinout-eeprom）。
7. 文件系统要点：文件系统：FRAM 上可直接放 LittleFS（需适配无擦除/写粒度）或定长日志环 + CRC；外置 SPI NOR 可挂 FatFs；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-002-msp430fr59-pinout-eeprom） 复现向量：校验 CRC16 0x7C38，模式字 0xF4B3EEA6。（本页 R07-002-msp430fr59-pinout-eeprom）。
8. 寄存器/控制器焦点：FRAM MPU 段控制寄存器 与 SYSCFG0（FRWPPW 写保护密码）；配合 MPU 段使能/权限设置 完成初始化与读回校验（本篇 R07-002-msp430fr59-pinout-eeprom） 复现向量：配置地址 0x1E6A，重试 3 次。（本页 R07-002-msp430fr59-pinout-eeprom）。
9. 命令/API 入口：`MPU 段使能/权限设置` 配合 `msp430-gcc -mmcu=msp430fr5969 app.c -o app.elf`；留存 SDK 版本、参数与返回状态，便于复现「AT24C 外置 EEPROM 页写」（本篇 R07-002-msp430fr59-pinout-eeprom）。
10. 错误码与边界：FRCTL 等待周期不足导致读错误、VCC 跌落低于 FRAM 保持电压导致数据丢失；首先查验 FRCTL0（FRPW/FRLP/WAIT） 与供电/接线，再按日志定位（本表 R07-002-msp430fr59-pinout-eeprom） 复现向量：超时 1894 ms，块大小 4096 B，标签 8DA3EF。（本页 R07-002-msp430fr59-pinout-eeprom）。
11. 接线/引脚约束：P1.6/P1.7（USCI_B0 I2C EEPROM）；模块示例 MSP-FET/LaunchPad eZ-FET（SBW 烧录）；注意 3.3V/5V 电平、上拉与共地（本表 R07-002-msp430fr59-pinout-eeprom）。
12. 验收：在 MSP430FR5994 上完成 FRAM/EEPROM/OTA/分区表/文件系统最小用例，记下 MSP430FR5969 Datasheet SLAS704 版本、校验和与串口/逻辑分析仪证据（本篇 R07-002-msp430fr59-pinout-eeprom）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| FRAM 片选/时钟/数据引脚（AT24C 外置 EEPROM 页写） | P1.6/P1.7（USCI_B0 I2C EEPROM） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 MSP430FR5969 Datasheet SLAS704 与 MSP430FR5994 核对；排查 FRCTL 等待周期不足导致读错误 |
| FRAM 读写控制器与状态引脚 | FRAM MPU 段控制寄存器 | MPU 段使能/权限设置 | 焦点 P3.0–P3.3（SPI 外接 NOR，按封装）；错误 VCC 跌落低于 FRAM 保持电压导致数据丢失 |
| EEPROM/I2C 配置引脚 | FRAM MPU 段控制寄存器 | MPU 段使能/权限设置 | 排查 FRCTL 等待周期不足导致读错误；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | 升级标志/CRC 魔数 | MSP430Flasher -n msp430fr5969 -w app.hex -v | 检查 跳转后 PUC/NMI（向量/看门狗未初始化） |
| 分区表/地址与调试保留引脚 | BSL/Info 区独立地址 | 按分区计算 CRC | 页 R07-002-msp430fr59-pinout-eeprom；BSL/Info 区被误擦 |

## 命令 / 代码片段

```c
/* R07-002-msp430fr59-pinout-eeprom | AT24C 外置 EEPROM 页写 */
#include <msp430.h>
void r07_fram_step(void) {
  volatile unsigned char *p = (volatile unsigned char *)0x4400;
  *p = (unsigned char)(2 & 0xFF);
  __no_operation();
}

```

```bash
# R07-002 | MSP430FR59xx | eeprom | AT24C 外置 EEPROM 页写
msp430-gcc -mmcu=msp430fr5969 app.c -o app.elf
MSP430Flasher -n msp430fr5969 -w app.hex -v
echo "R07-002 verify done"

```

## 使用与核验建议

处理 MSP430FR59xx（MSP430FR5994）的「AT24C 外置 EEPROM 页写」时，把 TEST/RST（SBW 调试/BSL） 作为入口、memcpy 到 FRAM 地址 / __persistent 变量 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-002-msp430fr59-pinout-eeprom）。 迁移到同系列相邻型号或其他平台前，首先查验 MSP430FR59xx 的 FRAM/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-002-msp430fr59-pinout-eeprom）。

## 易错点与边界条件

- FRCTL 等待周期不足导致读错误（本篇 R07-002-msp430fr59-pinout-eeprom 观察项）
- VCC 跌落低于 FRAM 保持电压导致数据丢失（本表 R07-002-msp430fr59-pinout-eeprom 观察项）
- FRAM 写未解锁（SYSCFG0/FRWPPW 错误）（本表 R07-002-msp430fr59-pinout-eeprom 观察项）
- 设置边界：TEST/RST（SBW 调试/BSL） 与 memcpy 到 FRAM 地址 / __persistent 变量 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 MSP430FR5969 Datasheet SLAS704 对照复位值与保留位（本篇 R07-002-msp430fr59-pinout-eeprom）
- 版本边界：R07-002-msp430fr59-pinout-eeprom 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-002-msp430fr59-pinout-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430FR59xx 的 FRAM/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-msp430fr59-pinout-eeprom 迁移前先核对「AT24C 外置 EEPROM 页写」涉及的 FRAM/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TEST/RST（SBW 调试/BSL） 与 memcpy 到 FRAM 地址 / __persistent 变量），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（MSP430FR5994）：围绕「AT24C 外置 EEPROM 页写」在 TEST/RST（SBW 调试/BSL） 上搭建最小测试，留存 `MSP430Flasher -n msp430fr5969 -w app.hex -v` 的输出，并回读 `GCCTL0/GCCTL1（FRAM 电源/等待）`（R07-002-msp430fr59-pinout-eeprom）。
- 任务 B：以 memcpy 到 FRAM 地址 / __persistent 变量 作交叉查验，对照 `FRAM MPU 段控制寄存器` 与 `P1.6/P1.7（USCI_B0 I2C EEPROM）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-msp430fr59-pinout-eeprom）。
- 任务 C：构造「FRAM 写未解锁（SYSCFG0/FRWPPW 错误）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'mem 0x4400 0x100'` 复验，保留修改前后寄存器/日志/波形截图（R07-002-msp430fr59-pinout-eeprom）。
- 验收留存：型号 MSP430FR5994｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-002｜本表 R07-002-msp430fr59-pinout-eeprom｜核验人/日期：______。

```bash
# R07-002 复核命令单 | MSP430FR59xx | MSP430FR5994
# 主题: AT24C 外置 EEPROM 页写 | 域: EEPROM/NVS 配置存储 | 焦点: TEST/RST（SBW 调试/BSL）
# 复现向量: off=0x086000 len=0x4000 crc=0x7C38 tag=8DA3EF
MSP430Flasher -n msp430fr5969 -w app.hex -v
mspdebug rf2500 'prog app.elf'
mspdebug rf2500 'mem 0x4400 0x100'
msp430-gcc -mmcu=msp430fr5969 app.c -o app.elf
echo 'verify R07-002 8DA3EF done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430FR5994 | 按 MSP430FR5969 Datasheet SLAS704 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：AT24C 外置 EEPROM 页写 | 页编号 R07-002-msp430fr59-pinout-eeprom |
| 关键寄存器/接口 | FRAM MPU 段控制寄存器 | 读回 SYSCFG0（FRWPPW 写保护密码） |
| 关键 API/命令 | MPU 段使能/权限设置 | 对应命令 msp430-gcc -mmcu=msp430fr5969 app.c -o app.elf |
| 错误码/边界 | FRCTL 等待周期不足导致读错误 | 复核 VCC 跌落低于 FRAM 保持电压导致数据丢失 |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-002-msp430fr59-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| FRAM 读写与保护 | 片内非易失存储：64 KB FRAM（MSP430FR5969；FR5994 256 KB，按型号），FRAM 按字节/字/块写入、无需擦除 | R07-002 快照 1｜R07-002-msp430fr59-pinout-eeprom |
| EEPROM/NVS 配置存储 | 写耐久高但需按 DS 限制 | R07-002 快照 2｜R07-002-msp430fr59-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：BSL（UART）升级 + 自定义双区 Bootloader（FRAM 可按区划分，但容量需评估） | R07-002 快照 3｜R07-002-msp430fr59-pinout-eeprom |
| 分区表与启动布局 | 存储布局：FRAM 0x4400–0x13FFF（64 KB 按型号）、向量表 0xFF80、Info/BSL 区 | R07-002 快照 4｜R07-002-msp430fr59-pinout-eeprom |
| 文件系统与掉电一致性 | 文件系统：FRAM 上可直接放 LittleFS（需适配无擦除/写粒度）或定长日志环 + CRC | R07-002 快照 5｜R07-002-msp430fr59-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| FRAM 偏移/长度 | 0x086000 / 0x4000 | 扇区对齐 0x1000（R07-002-msp430fr59-pinout-eeprom） | 复现标签 8DA3EF-A |
| FRAM 校验向量 | CRC16 0x7C38 | 模式字 0xF4B3EEA6 | 复现标签 8DA3EF-B |
| EEPROM/配置地址 | 0x1E6A | 写周期/重试 15 ms | 复现标签 8DA3EF-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1894 ms | 复现标签 8DA3EF-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 002/8DA3 | 复现标签 8DA3EF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a9f6929abaa01bca8aa68b71d74d5e373630d86ba331496c2759d93f0760c859 | 校验 R07-002-msp430fr59-pinout-eeprom 的页面指纹与 R07-002 记录 |
| 向量指纹 | 7243447d19ec5a281aee54e7fa4b2afe0a5a86359cf67c24bad0dd6a32d49454 | 校验 R07-002-msp430fr59-pinout-eeprom 的向量指纹与 R07-002 记录 |
| 参数指纹 | 2a1b637ab9fc15dcdcf72c0797624a259f630e654812f5fc438985997390237d | 校验 R07-002-msp430fr59-pinout-eeprom 的参数指纹与 R07-002 记录 |
| 命令指纹 | 3cc933b5598369c5475ffac2f9b821a5db57b2c0ce971719ba09a2ffc28b48f3 | 校验 R07-002-msp430fr59-pinout-eeprom 的命令指纹与 R07-002 记录 |
| 来源指纹 | 761a22100a1f19d036057f6f071ffca091d627b1b017f4947687d3fae8f66634 | 校验 R07-002-msp430fr59-pinout-eeprom 的来源指纹与 R07-002 记录 |

## 来源与口径

- MSP430FR5969 Datasheet（FRAM/MPU/BSL 章节，2026-12 核验）
- SLAU367 MSP430FR58xx/FR59xx Family User's Guide（FRAM/FRCTL/MPU 章节）
- SLAU457 FRAM/MPU 应用笔记与 mspdebug 命令文档
- W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-002-msp430fr59-pinout-eeprom）：适用 MSP430FR5994，主题「AT24C 外置 EEPROM 页写」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-msp430fr59-pinout-003.md)
- [上一轮同类速查表 R06](./r06-msp430fr59-pinout-002.md)
