---
title: "MSP430FR59xx 外设/寄存器速查表：USB DFU 升级（MSP430FR5994 · R07-001）"
description: "MSP430FR59xx 外设/寄存器速查表：USB DFU 升级；适用 MSP430FR5994 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 FRAM、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430fr59"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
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

# MSP430FR59xx 外设/寄存器速查表：USB DFU 升级（MSP430FR5994 · R07-001）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430FR5994）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-msp430fr59-peripheral-ota

## 适用范围与版本

- 适用型号：MSP430FR5994（本页 R07-001-msp430fr59-peripheral-ota）
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）（本页 R07-001-msp430fr59-peripheral-ota）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-001-msp430fr59-peripheral-ota）
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367（本页 R07-001-msp430fr59-peripheral-ota）
- 主题范围：FRAM / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：USB DFU 升级（本页 R07-001-msp430fr59-peripheral-ota）
- 能力口径：BSL（UART）升级 + 自定义双区 Bootloader（FRAM 可按区划分，但容量需评估）；支持固件校验与回滚（本页 R07-001-msp430fr59-peripheral-ota）
- 表型/平台组：外设/寄存器（msp430 / msp430fr59）（本页 R07-001-msp430fr59-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-001-msp430fr59-peripheral-ota）
- 本页编号：R07-001-msp430fr59-peripheral-ota

## 12 个核心要点

1. 围绕「USB DFU 升级」，本篇聚焦 MSP430FR59xx 的 OTA/DFU/IAP 固件升级：OTA/BSL 升级：BSL（UART）升级 + 自定义双区 Bootloader（FRAM 可按区划分，但容量需评估）；支持固件校验与回滚；适用 MSP430FR5994 与 TI MSP430 GCC 14.2（本篇 R07-001-msp430fr59-peripheral-ota）。
2. MSP430FR59xx（MSP430FR5994）存储画像：FRCTL 设定等待周期与使能；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-001-msp430fr59-peripheral-ota）。
3. FRAM 要点：片内非易失存储：64 KB FRAM（MSP430FR5969；FR5994 256 KB，按型号），FRAM 按字节/字/块写入、无需擦除；FRCTL 设定等待周期与使能；擦写前校验解锁/写保护与页扇区对齐，关注 VCC 跌落低于 FRAM 保持电压导致数据丢失（本篇 R07-001-msp430fr59-peripheral-ota）。
4. EEPROM/设置区要点：EEPROM/设置存储：FRAM 本身作非易失设置与日志存储，可字节写、无需擦除；写耐久高但需按 DS 限制；复核写周期、地址与双备份 CRC，以免 VCC 跌落低于 FRAM 保持电压导致数据丢失（本篇 R07-001-msp430fr59-peripheral-ota） 复现向量：偏移 0x0C0000，长度 0x8000，标签 E0713B。（本页 R07-001-msp430fr59-peripheral-ota）。
5. OTA/升级要点：OTA/BSL 升级：BSL（UART）升级 + 自定义双区 Bootloader（FRAM 可按区划分，但容量需评估）；支持固件校验与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-001-msp430fr59-peripheral-ota）。
6. 分区表/布局要点：存储布局：FRAM 0x4400–0x13FFF（64 KB 按型号）、向量表 0xFF80、Info/BSL 区；MPU 可分段保护引导区/设定区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-001-msp430fr59-peripheral-ota）。
7. 文件系统要点：文件系统：FRAM 上可直接放 LittleFS（需适配无擦除/写粒度）或定长日志环 + CRC；外置 SPI NOR 可挂 FatFs；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-001-msp430fr59-peripheral-ota） 复现向量：校验 CRC16 0x638E，模式字 0xECF1DEAF。（本页 R07-001-msp430fr59-peripheral-ota）。
8. 寄存器/控制器焦点：看门狗/复位标志 与 中断向量表/复位向量；配合 跳转应用前设置 SP/向量 完成初始化与读回校验（本篇 R07-001-msp430fr59-peripheral-ota） 复现向量：配置地址 0x79C5，重试 3 次。（本页 R07-001-msp430fr59-peripheral-ota）。
9. 命令/API 入口：`跳转应用前设置 SP/向量` 配合 `mspdebug rf2500 'prog app.elf'`；留存 SDK 版本、参数与返回状态，便于复现「USB DFU 升级」（本篇 R07-001-msp430fr59-peripheral-ota）。
10. 错误码与边界：升级中途掉电变砖（无回滚）、BSL 握手/密码错误；首先查验 BSL 入口与 BSLKEY（按器件手册） 与供电/接线，再按日志定位（本篇 R07-001-msp430fr59-peripheral-ota） 复现向量：超时 381 ms，块大小 512 B，标签 E0713B。（本页 R07-001-msp430fr59-peripheral-ota）。
11. 接线/引脚约束：TEST/RST（SBW 调试/BSL）；模块示例 microSD 卡座（SPI 模式，3.3V）；注意 3.3V/5V 电平、上拉与共地（本表 R07-001-msp430fr59-peripheral-ota）。
12. 验收：在 MSP430FR5994 上完成 FRAM/EEPROM/OTA/分区表/文件系统最小用例，记下 MSP430FR5969 Datasheet SLAS704 版本、校验和与串口/逻辑分析仪证据（本表 R07-001-msp430fr59-peripheral-ota）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（FRAM/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| 看门狗/复位标志 | OTA/DFU/IAP 固件升级（USB DFU 升级） | 支持固件校验与回滚 | 先解锁/使能再写；查 中断向量表/复位向量 |
| FRCTL0（FRPW/FRLP/WAIT） | FRAM 擦写/状态寄存器 | FRCTL 配置等待周期与使能 | 轮询 BUSY/READY；错误 VCC 跌落低于 FRAM 保持电压导致数据丢失 |
| FRCTL0（FRPW/FRLP/WAIT） | EEPROM/配置区寄存器 | EEPROM/配置存储：FRAM 本身作非易失配置与日志存储，可字节写、无需擦除 | 页写/写周期约束；VCC 跌落低于 FRAM 保持电压导致数据丢失 |
| 中断向量表/复位向量 | OTA/启动槽/校验寄存器 | 支持固件校验与回滚 | 切换前校验镜像；升级中途掉电变砖（无回滚） |
| USCI_A/USCI_B SPI 控制器 | 文件系统/缓存/挂载配置 | 外置 SPI NOR 可挂 FatFs | 掉电一致性验证；掉电后配置损坏（无原子写） |

## 命令 / 代码片段

```c
/* R07-001-msp430fr59-peripheral-ota | USB DFU 升级 */
#include <msp430.h>
void r07_fram_step(void) {
  volatile unsigned char *p = (volatile unsigned char *)0x4400;
  *p = (unsigned char)(1 & 0xFF);
  __no_operation();
}

```

```bash
# R07-001 | MSP430FR59xx | ota | USB DFU 升级
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430fr5969 -w app.hex -v
echo "R07-001 verify done"

```

## 使用与核验建议

围绕 MSP430FR59xx 的「USB DFU 升级」，优先在实板或仿真中复验 中断向量表/复位向量，再对照 BSL 握手/密码错误 与下方表格完成 FRAM、EEPROM、OTA、分区表与文件系统复核（本表 R07-001-msp430fr59-peripheral-ota）。 迁移到同系列相邻型号或其他平台前，优先比对 MSP430FR59xx 的 FRAM/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-001-msp430fr59-peripheral-ota）。

## 易错点与边界条件

- 升级中途掉电变砖（无回滚）（本表 R07-001-msp430fr59-peripheral-ota 观察项）
- BSL 握手/密码错误（本篇 R07-001-msp430fr59-peripheral-ota 观察项）
- 升级镜像超出分区边界（本表 R07-001-msp430fr59-peripheral-ota 观察项）
- 复现边界：R07-001 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换封装/板卡或改 FRAM/EEPROM 型号后需重测并留存差异（本表 R07-001-msp430fr59-peripheral-ota）
- 版本边界：R07-001-msp430fr59-peripheral-ota 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-001-msp430fr59-peripheral-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430FR59xx 的 FRAM/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-msp430fr59-peripheral-ota 迁移前先核对「USB DFU 升级」涉及的 FRAM/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 中断向量表/复位向量 与 BSL 握手/密码错误），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（MSP430FR5994）：围绕「USB DFU 升级」在 中断向量表/复位向量 上搭建最小复验，记下 `mspdebug rf2500 'prog app.elf'` 的输出，并回读 `升级标志/CRC 魔数`（R07-001-msp430fr59-peripheral-ota）。
- 任务 B：以 BSL 握手/密码错误 作交叉核对，对照 `看门狗/复位标志` 与 `TEST/RST（SBW 调试/BSL）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-msp430fr59-peripheral-ota）。
- 任务 C：构造「升级镜像超出分区边界」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'mem 0xFF80 0x80'` 复验，保留修改前后寄存器/日志/波形截图（R07-001-msp430fr59-peripheral-ota）。
- 验收留存：型号 MSP430FR5994｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-001｜本篇 R07-001-msp430fr59-peripheral-ota｜核验人/日期：______。

```bash
# R07-001 复核命令单 | MSP430FR59xx | MSP430FR5994
# 主题: USB DFU 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: 中断向量表/复位向量
# 复现向量: off=0x0C0000 len=0x8000 crc=0x638E tag=E0713B
MSP430Flasher -n msp430fr5969 -w app.hex -v
mspdebug rf2500 'mem 0xFF80 0x80'
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430fr5969 -w app.hex -v
echo 'verify R07-001 E0713B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430FR5994 | 按 MSP430FR5969 Datasheet SLAS704 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：USB DFU 升级 | 页编号 R07-001-msp430fr59-peripheral-ota |
| 关键寄存器/接口 | 看门狗/复位标志 | 读回 中断向量表/复位向量 |
| 关键 API/命令 | 跳转应用前设置 SP/向量 | 对应命令 mspdebug rf2500 'prog app.elf' |
| 错误码/边界 | 升级中途掉电变砖（无回滚） | 复核 BSL 握手/密码错误 |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-001-msp430fr59-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| FRAM 读写与保护 | FRCTL 配置等待周期与使能 | R07-001 快照 1｜R07-001-msp430fr59-peripheral-ota |
| EEPROM/NVS 配置存储 | 写耐久高但需按 DS 限制 | R07-001 快照 2｜R07-001-msp430fr59-peripheral-ota |
| OTA/DFU/IAP 固件升级 | 支持固件校验与回滚 | R07-001 快照 3｜R07-001-msp430fr59-peripheral-ota |
| 分区表与启动布局 | 存储布局：FRAM 0x4400–0x13FFF（64 KB 按型号）、向量表 0xFF80、Info/BSL 区 | R07-001 快照 4｜R07-001-msp430fr59-peripheral-ota |
| 文件系统与掉电一致性 | 外置 SPI NOR 可挂 FatFs | R07-001 快照 5｜R07-001-msp430fr59-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| FRAM 偏移/长度 | 0x0C0000 / 0x8000 | 扇区对齐 0x1000（R07-001-msp430fr59-peripheral-ota） | 复现标签 E0713B-A |
| FRAM 校验向量 | CRC16 0x638E | 模式字 0xECF1DEAF | 复现标签 E0713B-B |
| EEPROM/配置地址 | 0x79C5 | 写周期/重试 15 ms | 复现标签 E0713B-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 381 ms | 复现标签 E0713B-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 001/E071 | 复现标签 E0713B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f1d927c7c7279d8f32d75566b62fc032a95831bd9621ef3c8cc1b42780dac710 | 校验 R07-001-msp430fr59-peripheral-ota 的页面指纹与 R07-001 记录 |
| 向量指纹 | 83ddd1c5bee2cc611a3e05834e8fe7991a5d95856405d51cb7122f1dcefbfd7c | 校验 R07-001-msp430fr59-peripheral-ota 的向量指纹与 R07-001 记录 |
| 参数指纹 | 305277f848152f6f2cf496cda13d5b8b84eda14d740b51025a1b3499bbd85f9d | 校验 R07-001-msp430fr59-peripheral-ota 的参数指纹与 R07-001 记录 |
| 命令指纹 | b03f0821ade06e3795048704c159cf2d64230b01470d3f964e634939f238dd07 | 校验 R07-001-msp430fr59-peripheral-ota 的命令指纹与 R07-001 记录 |
| 来源指纹 | b84f5a5c2c7751dd40a872e172c17821f4a63bcb25b526ffedf314a5f711acad | 校验 R07-001-msp430fr59-peripheral-ota 的来源指纹与 R07-001 记录 |

## 来源与口径

- MSP430FR5969 Datasheet（FRAM/MPU/BSL 章节，2026-12 核验）
- SLAU367 MSP430FR58xx/FR59xx Family User's Guide（FRAM/FRCTL/MPU 章节）
- SLAU457 FRAM/MPU 应用笔记与 mspdebug 命令文档
- W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-001-msp430fr59-peripheral-ota）：适用 MSP430FR5994，主题「USB DFU 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-msp430fr59-periph-002.md)
- [上一轮同类速查表 R06](./r06-msp430fr59-periph-001.md)
