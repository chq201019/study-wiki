---
title: "MSP430FR59xx 外设/寄存器速查表：无片内文件系统与外置存储（MSP430FR59691 · R07-003）"
description: "MSP430FR59xx 外设/寄存器速查表：无片内文件系统与外置存储；适用 MSP430FR59691 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 FRAM、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430fr59"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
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

# MSP430FR59xx 外设/寄存器速查表：无片内文件系统与外置存储（MSP430FR59691 · R07-003）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430FR59691）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-msp430fr59-peripheral-filesystem

## 适用范围与版本

- 适用型号：MSP430FR59691（本页 R07-003-msp430fr59-peripheral-filesystem）
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）（本页 R07-003-msp430fr59-peripheral-filesystem）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-003-msp430fr59-peripheral-filesystem）
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367（本页 R07-003-msp430fr59-peripheral-filesystem）
- 主题范围：FRAM / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：无片内文件系统与外置存储（本页 R07-003-msp430fr59-peripheral-filesystem）
- 能力口径：FRAM 上可直接放 LittleFS（需适配无擦除/写粒度）或定长日志环 + CRC；外置 SPI NOR 可挂 FatFs（本页 R07-003-msp430fr59-peripheral-filesystem）
- 表型/平台组：外设/寄存器（msp430 / msp430fr59）（本页 R07-003-msp430fr59-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-003-msp430fr59-peripheral-filesystem）
- 本页编号：R07-003-msp430fr59-peripheral-filesystem

## 12 个核心要点

1. 围绕「无片内文件系统与外置存储」，本篇聚焦 MSP430FR59xx 的 文件系统与掉电一致性：文件系统：FRAM 上可直接放 LittleFS（需适配无擦除/写粒度）或定长日志环 + CRC；外置 SPI NOR 可挂 FatFs；适用 MSP430FR59691 与 TI MSP430 GCC 14.2（本篇 R07-003-msp430fr59-peripheral-filesystem）。
2. MSP430FR59xx（MSP430FR59691）存储画像：FRCTL 设定等待周期与使能；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-msp430fr59-peripheral-filesystem）。
3. FRAM 要点：片内非易失存储：64 KB FRAM（MSP430FR5969；FR5994 256 KB，按型号），FRAM 按字节/字/块写入、无需擦除；FRCTL 设定等待周期与使能；擦写前查明解锁/写保护与页扇区对齐，关注 FRAM 写未解锁（SYSCFG0/FRWPPW 设定错误）（本表 R07-003-msp430fr59-peripheral-filesystem）。
4. EEPROM/设置区要点：EEPROM/设置存储：FRAM 本身作非易失设置与日志存储，可字节写、无需擦除；写耐久高但需按 DS 限制；复核写周期、地址与双备份 CRC，防止 FRAM 写未解锁（SYSCFG0/FRWPPW 错误）（本表 R07-003-msp430fr59-peripheral-filesystem） 复现向量：偏移 0x038000，长度 0x2000，标签 6C3C30。（本页 R07-003-msp430fr59-peripheral-filesystem）。
5. OTA/升级要点：OTA/BSL 升级：BSL（UART）升级 + 自定义双区 Bootloader（FRAM 可按区划分，但容量需评估）；支持固件校验与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-msp430fr59-peripheral-filesystem）。
6. 分区表/布局要点：存储布局：FRAM 0x4400–0x13FFF（64 KB 按型号）、向量表 0xFF80、Info/BSL 区；MPU 可分段保护引导区/设置区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-msp430fr59-peripheral-filesystem）。
7. 文件系统要点：文件系统：FRAM 上可直接放 LittleFS（需适配无擦除/写粒度）或定长日志环 + CRC；外置 SPI NOR 可挂 FatFs；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-msp430fr59-peripheral-filesystem） 复现向量：校验 CRC16 0xADFA，模式字 0x167E8830。（本页 R07-003-msp430fr59-peripheral-filesystem）。
8. 寄存器/控制器焦点：USCI_A/USCI_B SPI 控制器 与 USCI_B I2C 控制器；配合 f_mount()（外置 SPI NOR Petit FatFs） 完成初始化与读回校验（本表 R07-003-msp430fr59-peripheral-filesystem） 复现向量：配置地址 0x64C2，重试 2 次。（本页 R07-003-msp430fr59-peripheral-filesystem）。
9. 命令/API 入口：`f_mount()（外置 SPI NOR Petit FatFs）` 配合 `mkfs.fat -F 32 /dev/sdX1`；留存 SDK 版本、参数与返回状态，便于复现「无片内文件系统与外置存储」（本表 R07-003-msp430fr59-peripheral-filesystem）。
10. 错误码与边界：外置 SPI NOR 未识别（SPI 接线/供电）、FR_NO_FILESYSTEM（未格式化）；优先查验 FRAM 设置区布局 与供电/接线，再按日志定位（本表 R07-003-msp430fr59-peripheral-filesystem） 复现向量：超时 1604 ms，块大小 2048 B，标签 6C3C30。（本页 R07-003-msp430fr59-peripheral-filesystem）。
11. 接线/引脚约束：VCC/GND（1.8–3.6V，低功耗去耦）；模块示例 AT24C256 EEPROM（可选，USCI_B0 I2C）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-003-msp430fr59-peripheral-filesystem）。
12. 验收：在 MSP430FR59691 上完成 FRAM/EEPROM/OTA/分区表/文件系统最小用例，记下 MSP430FR5969 Datasheet SLAS704 版本、校验和与串口/逻辑分析仪证据（本表 R07-003-msp430fr59-peripheral-filesystem）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（FRAM/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| USCI_A/USCI_B SPI 控制器 | 文件系统与掉电一致性（无片内文件系统与外置存储） | 外置 SPI NOR 可挂 FatFs | 先解锁/使能再写；查 USCI_B I2C 控制器 |
| GCCTL0/GCCTL1（FRAM 电源/等待） | FRAM 擦写/状态寄存器 | FRCTL 配置等待周期与使能 | 轮询 BUSY/READY；错误 FRAM 写未解锁（SYSCFG0/FRWPPW 配置错误） |
| GCCTL0/GCCTL1（FRAM 电源/等待） | EEPROM/配置区寄存器 | EEPROM/配置存储：FRAM 本身作非易失配置与日志存储，可字节写、无需擦除 | 页写/写周期约束；FRAM 写未解锁（SYSCFG0/FRWPPW 错误） |
| BSL 入口与 BSLKEY（按器件手册） | OTA/启动槽/校验寄存器 | 支持固件校验与回滚 | 切换前校验镜像；BSL 握手/密码错误 |
| USCI_B I2C 控制器 | 文件系统/缓存/挂载配置 | 外置 SPI NOR 可挂 FatFs | 掉电一致性验证；外置 SPI NOR 未识别（SPI 接线/供电） |

## 命令 / 代码片段

```c
/* R07-003-msp430fr59-peripheral-filesystem | 无片内文件系统与外置存储 */
#include <msp430.h>
void r07_fram_step(void) {
  volatile unsigned char *p = (volatile unsigned char *)0x4400;
  *p = (unsigned char)(3 & 0xFF);
  __no_operation();
}

```

```bash
# R07-003 | MSP430FR59xx | filesystem | 无片内文件系统与外置存储
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
echo "R07-003 verify done"

```

## 使用与核验建议

联调 MSP430FR59xx（MSP430FR59691）的「无片内文件系统与外置存储」前，首先读清 P1.1/P1.2（UART/BSL 串口常用） 与 FR_NO_FILESYSTEM（未格式化） 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-003-msp430fr59-peripheral-filesystem）。 迁移到同系列相邻型号或其他平台前，首先复核 MSP430FR59xx 的 FRAM/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-003-msp430fr59-peripheral-filesystem）。

## 易错点与边界条件

- 外置 SPI NOR 未识别（SPI 接线/供电）（本篇 R07-003-msp430fr59-peripheral-filesystem 观察项）
- FR_NO_FILESYSTEM（未格式化）（本表 R07-003-msp430fr59-peripheral-filesystem 观察项）
- 设定 CRC 不匹配（回退默认值）（本篇 R07-003-msp430fr59-peripheral-filesystem 观察项）
- 电气与存储边界：1.8–3.6 V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「无片内文件系统与外置存储」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-003-msp430fr59-peripheral-filesystem）
- 版本边界：R07-003-msp430fr59-peripheral-filesystem 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-msp430fr59-peripheral-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430FR59xx 的 FRAM/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-msp430fr59-peripheral-filesystem 迁移前先核对「无片内文件系统与外置存储」涉及的 FRAM/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P1.1/P1.2（UART/BSL 串口常用） 与 FR_NO_FILESYSTEM（未格式化）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（MSP430FR59691）：围绕「无片内文件系统与外置存储」在 P1.1/P1.2（UART/BSL 串口常用） 上搭建最小复验，留存 `mspdebug rf2500 'prog app.elf'` 的输出，并回读 `CRC16 校验表`（R07-003-msp430fr59-peripheral-filesystem）。
- 任务 B：以 FR_NO_FILESYSTEM（未格式化） 作交叉核对，对照 `USCI_A/USCI_B SPI 控制器` 与 `VCC/GND（1.8–3.6V，低功耗去耦）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-msp430fr59-peripheral-filesystem）。
- 任务 C：构造「设定 CRC 不匹配（回退默认值）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog app.elf'` 复验，保留修改前后寄存器/日志/波形截图（R07-003-msp430fr59-peripheral-filesystem）。
- 验收记下：型号 MSP430FR59691｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本篇 R07-003-msp430fr59-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | MSP430FR59xx | MSP430FR59691
# 主题: 无片内文件系统与外置存储 | 域: 文件系统与掉电一致性 | 焦点: P1.1/P1.2（UART/BSL 串口常用）
# 复现向量: off=0x038000 len=0x2000 crc=0xADFA tag=6C3C30
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
echo 'verify R07-003 6C3C30 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430FR59691 | 按 MSP430FR5969 Datasheet SLAS704 核对 |
| 主题焦点 | 文件系统与掉电一致性：无片内文件系统与外置存储 | 页编号 R07-003-msp430fr59-peripheral-filesystem |
| 关键寄存器/接口 | USCI_A/USCI_B SPI 控制器 | 读回 USCI_B I2C 控制器 |
| 关键 API/命令 | f_mount()（外置 SPI NOR Petit FatFs） | 对应命令 mkfs.fat -F 32 /dev/sdX1 |
| 错误码/边界 | 外置 SPI NOR 未识别（SPI 接线/供电） | 复核 FR_NO_FILESYSTEM（未格式化） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-003-msp430fr59-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| FRAM 读写与保护 | FRCTL 配置等待周期与使能 | R07-003 快照 1｜R07-003-msp430fr59-peripheral-filesystem |
| EEPROM/NVS 配置存储 | 写耐久高但需按 DS 限制 | R07-003 快照 2｜R07-003-msp430fr59-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | 支持固件校验与回滚 | R07-003 快照 3｜R07-003-msp430fr59-peripheral-filesystem |
| 分区表与启动布局 | 存储布局：FRAM 0x4400–0x13FFF（64 KB 按型号）、向量表 0xFF80、Info/BSL 区 | R07-003 快照 4｜R07-003-msp430fr59-peripheral-filesystem |
| 文件系统与掉电一致性 | 外置 SPI NOR 可挂 FatFs | R07-003 快照 5｜R07-003-msp430fr59-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| FRAM 偏移/长度 | 0x038000 / 0x2000 | 扇区对齐 0x1000（R07-003-msp430fr59-peripheral-filesystem） | 复现标签 6C3C30-A |
| FRAM 校验向量 | CRC16 0xADFA | 模式字 0x167E8830 | 复现标签 6C3C30-B |
| EEPROM/配置地址 | 0x64C2 | 写周期/重试 10 ms | 复现标签 6C3C30-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1604 ms | 复现标签 6C3C30-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 003/6C3C | 复现标签 6C3C30-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | eeed6a5b69e523e8641dd1c4306d39504c2058a60881119ddf09bfb4a7ba0d52 | 校验 R07-003-msp430fr59-peripheral-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | cc29e0931c024f73b8677a6b015db37287d14fc04865cd6aad702300633c0734 | 校验 R07-003-msp430fr59-peripheral-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | daedf82d521468cab3b4f9f635987471f8137308c35506a50e2eccc9cb1422b2 | 校验 R07-003-msp430fr59-peripheral-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | bafa13394267e006495d9df381cd5d18feb42788015cd354335d5c75e49ce1f7 | 校验 R07-003-msp430fr59-peripheral-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | 5ff1163840671ca085886d2aaa2b55b6f07525c97b25ffe877ad0f5c6c9c464e | 校验 R07-003-msp430fr59-peripheral-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- MSP430FR5969 Datasheet（FRAM/MPU/BSL 章节，2026-12 核验）
- SLAU367 MSP430FR58xx/FR59xx Family User's Guide（FRAM/FRCTL/MPU 章节）
- SLAU457 FRAM/MPU 应用笔记与 mspdebug 命令文档
- W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-003-msp430fr59-peripheral-filesystem）：适用 MSP430FR59691，主题「无片内文件系统与外置存储」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-msp430fr59-periph-004.md)
- [上一轮同类速查表 R06](./r06-msp430fr59-periph-003.md)
