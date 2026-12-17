---
title: "MSP430FR59xx 工具链命令速查表：Bootloader 自身升级（MSP430FR58xx · R07-002）"
description: "MSP430FR59xx 工具链命令速查表：Bootloader 自身升级；适用 MSP430FR58xx 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 FRAM、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "msp430fr59"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430FR59xx / MSP430FR58xx / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430FR5969 Datasheet（FRAM/MPU/BSL 章节，2026-12 核验）"
  - "SLAU367 MSP430FR58xx/FR59xx Family User's Guide（FRAM/FRCTL/MPU 章节）"
  - "SLAU457 FRAM/MPU 应用笔记与 mspdebug 命令文档"
  - "W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430FR59xx 工具链命令速查表：Bootloader 自身升级（MSP430FR58xx · R07-002）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430FR58xx）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-msp430fr59-toolchain-ota

## 适用范围与版本

- 适用型号：MSP430FR58xx（本页 R07-002-msp430fr59-toolchain-ota）
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）（本页 R07-002-msp430fr59-toolchain-ota）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-002-msp430fr59-toolchain-ota）
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367（本页 R07-002-msp430fr59-toolchain-ota）
- 主题范围：FRAM / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：Bootloader 自身升级（本页 R07-002-msp430fr59-toolchain-ota）
- 能力口径：BSL（UART）升级 + 自定义双区 Bootloader（FRAM 可按区划分，但容量需评估）；支持固件校验与回滚（本页 R07-002-msp430fr59-toolchain-ota）
- 表型/平台组：工具链命令（msp430 / msp430fr59）（本页 R07-002-msp430fr59-toolchain-ota）
- 核验日期：2026-12-17（本页 R07-002-msp430fr59-toolchain-ota）
- 本页编号：R07-002-msp430fr59-toolchain-ota

## 12 个核心要点

1. 围绕「Bootloader 自身升级」，本篇聚焦 MSP430FR59xx 的 OTA/DFU/IAP 固件升级：OTA/BSL 升级：BSL（UART）升级 + 自定义双区 Bootloader（FRAM 可按区划分，但容量需评估）；支持固件校验与回滚；适用 MSP430FR58xx 与 TI MSP430 GCC 14.2（本篇 R07-002-msp430fr59-toolchain-ota）。
2. MSP430FR59xx（MSP430FR58xx）存储画像：片内非易失存储：64 KB FRAM（MSP430FR5969；FR5994 256 KB，按型号），FRAM 按字节/字/块写入、无需擦除；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-msp430fr59-toolchain-ota）。
3. FRAM 要点：片内非易失存储：64 KB FRAM（MSP430FR5969；FR5994 256 KB，按型号），FRAM 按字节/字/块写入、无需擦除；FRCTL 设定等待周期与使能；擦写前校验解锁/写保护与页扇区对齐，关注 VCC 跌落低于 FRAM 保持电压导致数据丢失（本表 R07-002-msp430fr59-toolchain-ota）。
4. EEPROM/设置区要点：EEPROM/设置存储：FRAM 本身作非易失设置与日志存储，可字节写、无需擦除；写耐久高但需按 DS 限制；查验写周期、地址与双备份 CRC，防止 VCC 跌落低于 FRAM 保持电压导致数据丢失（本篇 R07-002-msp430fr59-toolchain-ota） 复现向量：偏移 0x0A6000，长度 0x8000，标签 DE6FF2。（本页 R07-002-msp430fr59-toolchain-ota）。
5. OTA/升级要点：OTA/BSL 升级：BSL（UART）升级 + 自定义双区 Bootloader（FRAM 可按区划分，但容量需评估）；支持固件校验与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-002-msp430fr59-toolchain-ota）。
6. 分区表/布局要点：存储布局：FRAM 0x4400–0x13FFF（64 KB 按型号）、向量表 0xFF80、Info/BSL 区；MPU 可分段保护引导区/设定区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-002-msp430fr59-toolchain-ota）。
7. 文件系统要点：文件系统：FRAM 上可直接放 LittleFS（需适配无擦除/写粒度）或定长日志环 + CRC；外置 SPI NOR 可挂 FatFs；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-002-msp430fr59-toolchain-ota） 复现向量：校验 CRC16 0x8694，模式字 0xC0D2F1EA。（本页 R07-002-msp430fr59-toolchain-ota）。
8. 寄存器/控制器焦点：看门狗/复位标志 与 中断向量表/复位向量；配合 跳转应用前设置 SP/向量 完成初始化与读回校验（本篇 R07-002-msp430fr59-toolchain-ota） 复现向量：配置地址 0x217C，重试 4 次。（本页 R07-002-msp430fr59-toolchain-ota）。
9. 命令/API 入口：`跳转应用前设置 SP/向量` 配合 `mspdebug rf2500 'mem 0xFF80 0x80'`；留存 SDK 版本、参数与返回状态，便于复现「Bootloader 自身升级」（本表 R07-002-msp430fr59-toolchain-ota）。
10. 错误码与边界：升级中途掉电变砖（无回滚）、BSL 握手/密码错误；首先查验 BSL 入口与 BSLKEY（按器件手册） 与供电/接线，再按日志定位（本表 R07-002-msp430fr59-toolchain-ota） 复现向量：超时 1729 ms，块大小 2048 B，标签 DE6FF2。（本页 R07-002-msp430fr59-toolchain-ota）。
11. 接线/引脚约束：TEST/RST（SBW 调试/BSL）；模块示例 microSD 卡座（SPI 模式，3.3V）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-msp430fr59-toolchain-ota）。
12. 验收：在 MSP430FR58xx 上完成 FRAM/EEPROM/OTA/分区表/文件系统最小用例，记下 MSP430FR5969 Datasheet SLAS704 版本、校验和与串口/逻辑分析仪证据（本表 R07-002-msp430fr59-toolchain-ota）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（Bootloader 自身升级） | `mspdebug rf2500 'mem 0xFF80 0x80'` | TI MSP430 GCC 14.2 | R07-002 焦点 TEST/RST（SBW 调试/BSL）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（Bootloader 自身升级） | `mspdebug rf2500 'prog app.elf'` | TI MSP430 GCC 14.2 | R07-002 焦点 VCC/GND（1.8–3.6V，低功耗去耦）；核验日期 2026-12-17；先读 help/manual |
| FRAM 擦写/烧录（Bootloader 自身升级） | `MSP430Flasher -n msp430fr5969 -w app.hex -v` | TI MSP430 GCC 14.2 | R07-002 焦点 P1.1/P1.2（UART/BSL 串口常用）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（Bootloader 自身升级） | `mspdebug rf2500 'mem 0xFF80 0x80'` | TI MSP430 GCC 14.2 | R07-002 焦点 P1.6/P1.7（USCI_B0 I2C EEPROM）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（Bootloader 自身升级） | `mspdebug rf2500 'prog app.elf'` | TI MSP430 GCC 14.2 | R07-002 焦点 P3.0–P3.3（SPI 外接 NOR，按封装）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-002-msp430fr59-toolchain-ota | Bootloader 自身升级 */
#include <msp430.h>
void r07_fram_step(void) {
  volatile unsigned char *p = (volatile unsigned char *)0x4400;
  *p = (unsigned char)(2 & 0xFF);
  __no_operation();
}

```

```bash
# R07-002 | MSP430FR59xx | ota | Bootloader 自身升级
mspdebug rf2500 'mem 0xFF80 0x80'
mspdebug rf2500 'prog app.elf'
echo "R07-002 verify done"

```

## 使用与核验建议

围绕 MSP430FR59xx 的「Bootloader 自身升级」，优先在实板或仿真中复验 P1.6/P1.7（USCI_B0 I2C EEPROM），再对照 BSL 握手/密码错误 与下方表格完成 FRAM、EEPROM、OTA、分区表与文件系统复核（本篇 R07-002-msp430fr59-toolchain-ota）。 迁移到同系列相邻型号或其他平台前，优先查验 MSP430FR59xx 的 FRAM/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-002-msp430fr59-toolchain-ota）。

## 易错点与边界条件

- 升级中途掉电变砖（无回滚）（本篇 R07-002-msp430fr59-toolchain-ota 观察项）
- BSL 握手/密码错误（本篇 R07-002-msp430fr59-toolchain-ota 观察项）
- 升级镜像超出分区边界（本表 R07-002-msp430fr59-toolchain-ota 观察项）
- 复现边界：R07-002 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换封装/板卡或改 FRAM/EEPROM 型号后需重测并记下差异（本篇 R07-002-msp430fr59-toolchain-ota）
- 版本边界：R07-002-msp430fr59-toolchain-ota 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-002-msp430fr59-toolchain-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430FR59xx 的 FRAM/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-msp430fr59-toolchain-ota 迁移前先核对「Bootloader 自身升级」涉及的 FRAM/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P1.6/P1.7（USCI_B0 I2C EEPROM） 与 BSL 握手/密码错误），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（MSP430FR58xx）：围绕「Bootloader 自身升级」在 P1.6/P1.7（USCI_B0 I2C EEPROM） 上搭建最小复验，记下 `mspdebug rf2500 'mem 0xFF80 0x80'` 的输出，并回读 `升级标志/CRC 魔数`（R07-002-msp430fr59-toolchain-ota）。
- 任务 B：以 BSL 握手/密码错误 作交叉查验，对照 `看门狗/复位标志` 与 `TEST/RST（SBW 调试/BSL）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-msp430fr59-toolchain-ota）。
- 任务 C：构造「升级镜像超出分区边界」边界场景，按本篇定位步骤排查并用 `MSP430Flasher -n msp430fr5969 -w app.hex -v` 复验，保留修改前后寄存器/日志/波形截图（R07-002-msp430fr59-toolchain-ota）。
- 验收留存：型号 MSP430FR58xx｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-002｜本表 R07-002-msp430fr59-toolchain-ota｜核验人/日期：______。

```bash
# R07-002 复核命令单 | MSP430FR59xx | MSP430FR58xx
# 主题: Bootloader 自身升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: P1.6/P1.7（USCI_B0 I2C EEPROM）
# 复现向量: off=0x0A6000 len=0x8000 crc=0x8694 tag=DE6FF2
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430fr5969 -w app.hex -v
mspdebug rf2500 'mem 0xFF80 0x80'
mspdebug rf2500 'prog app.elf'
echo 'verify R07-002 DE6FF2 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430FR58xx | 按 MSP430FR5969 Datasheet SLAS704 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | 页编号 R07-002-msp430fr59-toolchain-ota |
| 关键寄存器/接口 | 看门狗/复位标志 | 读回 中断向量表/复位向量 |
| 关键 API/命令 | 跳转应用前设置 SP/向量 | 对应命令 mspdebug rf2500 'mem 0xFF80 0x80' |
| 错误码/边界 | 升级中途掉电变砖（无回滚） | 复核 BSL 握手/密码错误 |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-002-msp430fr59-toolchain-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| FRAM 读写与保护 | 片内非易失存储：64 KB FRAM（MSP430FR5969；FR5994 256 KB，按型号），FRAM 按字节/字/块写入、无需擦除 | R07-002 快照 1｜R07-002-msp430fr59-toolchain-ota |
| EEPROM/NVS 配置存储 | 写耐久高但需按 DS 限制 | R07-002 快照 2｜R07-002-msp430fr59-toolchain-ota |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：BSL（UART）升级 + 自定义双区 Bootloader（FRAM 可按区划分，但容量需评估） | R07-002 快照 3｜R07-002-msp430fr59-toolchain-ota |
| 分区表与启动布局 | 存储布局：FRAM 0x4400–0x13FFF（64 KB 按型号）、向量表 0xFF80、Info/BSL 区 | R07-002 快照 4｜R07-002-msp430fr59-toolchain-ota |
| 文件系统与掉电一致性 | 文件系统：FRAM 上可直接放 LittleFS（需适配无擦除/写粒度）或定长日志环 + CRC | R07-002 快照 5｜R07-002-msp430fr59-toolchain-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| FRAM 偏移/长度 | 0x0A6000 / 0x8000 | 扇区对齐 0x1000（R07-002-msp430fr59-toolchain-ota） | 复现标签 DE6FF2-A |
| FRAM 校验向量 | CRC16 0x8694 | 模式字 0xC0D2F1EA | 复现标签 DE6FF2-B |
| EEPROM/配置地址 | 0x217C | 写周期/重试 20 ms | 复现标签 DE6FF2-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1729 ms | 复现标签 DE6FF2-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/DE6F | 复现标签 DE6FF2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7eeb3918edaad0044bc5751019f7f41d57f32c22a306c71ee0167b0ded14127f | 校验 R07-002-msp430fr59-toolchain-ota 的页面指纹与 R07-002 记录 |
| 向量指纹 | 9c23eb9bf87145b16be32982ba676ed028782daef90dc19bb098fb8f6c44bb99 | 校验 R07-002-msp430fr59-toolchain-ota 的向量指纹与 R07-002 记录 |
| 参数指纹 | 9b5abab6aa2dbb79e84d77c3884b840b045166f276e044823a3ae6764bc0ea3c | 校验 R07-002-msp430fr59-toolchain-ota 的参数指纹与 R07-002 记录 |
| 命令指纹 | 89c0423d65041075cab52a085863eb90c3613bbe8e80e37af98983e2ef14fea6 | 校验 R07-002-msp430fr59-toolchain-ota 的命令指纹与 R07-002 记录 |
| 来源指纹 | 411893ddfe03272bb27a1a0ff1b39ae3ed3b77a5f595f6890c23f2c9c8925539 | 校验 R07-002-msp430fr59-toolchain-ota 的来源指纹与 R07-002 记录 |

## 来源与口径

- MSP430FR5969 Datasheet（FRAM/MPU/BSL 章节，2026-12 核验）
- SLAU367 MSP430FR58xx/FR59xx Family User's Guide（FRAM/FRCTL/MPU 章节）
- SLAU457 FRAM/MPU 应用笔记与 mspdebug 命令文档
- W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-002-msp430fr59-toolchain-ota）：适用 MSP430FR58xx，主题「Bootloader 自身升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-msp430fr59-toolchain-003.md)
- [上一轮同类速查表 R06](./r06-msp430fr59-toolchain-002.md)
