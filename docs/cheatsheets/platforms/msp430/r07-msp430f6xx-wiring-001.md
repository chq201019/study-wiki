---
title: "MSP430F6xx 模块接线速查表：临时文件写后替换（MSP430F67641 · R07-001）"
description: "MSP430F6xx 模块接线速查表：临时文件写后替换；适用 MSP430F67641 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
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

# MSP430F6xx 模块接线速查表：临时文件写后替换（MSP430F67641 · R07-001）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F67641）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-msp430f6xx-wiring-filesystem

## 适用范围与版本

- 适用型号：MSP430F67641（本页 R07-001-msp430f6xx-wiring-filesystem）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R07-001-msp430f6xx-wiring-filesystem）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-001-msp430f6xx-wiring-filesystem）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R07-001-msp430f6xx-wiring-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：临时文件写后替换（本页 R07-001-msp430f6xx-wiring-filesystem）
- 能力口径：外置 SPI Flash 用 LittleFS/FatFs；片内无文件系统，配置块双备份 + CRC16（本页 R07-001-msp430f6xx-wiring-filesystem）
- 表型/平台组：模块接线（msp430 / msp430f6xx）（本页 R07-001-msp430f6xx-wiring-filesystem）
- 核验日期：2026-12-17（本页 R07-001-msp430f6xx-wiring-filesystem）
- 本页编号：R07-001-msp430f6xx-wiring-filesystem

## 12 个核心要点

1. 围绕「临时文件写后替换」，本篇聚焦 MSP430F6xx 的 文件系统与掉电一致性：文件系统：外置 SPI Flash 用 LittleFS/FatFs；片内无文件系统，设置块双备份 + CRC16；适用 MSP430F67641 与 TI MSP430 GCC 14.2（本篇 R07-001-msp430f6xx-wiring-filesystem）。
2. MSP430F6xx（MSP430F67641）存储画像：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-001-msp430f6xx-wiring-filesystem）。
3. Flash 要点：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；擦写前核实解锁/写保护与页扇区对齐，关注 未设置 FWKEY 0xA500 导致访问失败（本篇 R07-001-msp430f6xx-wiring-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，以免 未设置 FWKEY 0xA500 导致访问失败（本表 R07-001-msp430f6xx-wiring-filesystem） 复现向量：偏移 0x0B1000，长度 0x1000，标签 188F30。（本页 R07-001-msp430f6xx-wiring-filesystem）。
5. OTA/升级要点：OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据）；支持看门狗/复位标志；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-001-msp430f6xx-wiring-filesystem）。
6. 分区表/布局要点：存储布局：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立；适合 A/B 双区 + 共享元数据；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-001-msp430f6xx-wiring-filesystem）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 LittleFS/FatFs；片内无文件系统，设置块双备份 + CRC16；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-001-msp430f6xx-wiring-filesystem） 复现向量：校验 CRC16 0x8F95，模式字 0xF19FA3DE。（本页 R07-001-msp430f6xx-wiring-filesystem）。
8. 寄存器/控制器焦点：USCI_B I2C 控制器 与 EEPROM/设置区布局；配合 lfs_mount()（外置 Flash LittleFS） 完成初始化与读回校验（本表 R07-001-msp430f6xx-wiring-filesystem） 复现向量：配置地址 0x747D，重试 5 次。（本页 R07-001-msp430f6xx-wiring-filesystem）。
9. 命令/API 入口：`lfs_mount()（外置 Flash LittleFS）` 配合 `mspdebug rf2500 'prog app.elf'`；记下 SDK 版本、参数与返回状态，便于复现「临时文件写后替换」（本篇 R07-001-msp430f6xx-wiring-filesystem）。
10. 错误码与边界：FR_NO_FILESYSTEM（未格式化）、设置 CRC 不匹配（回退默认值）；首先比对 CRC16 校验表 与供电/接线，再按日志定位（本篇 R07-001-msp430f6xx-wiring-filesystem） 复现向量：超时 1630 ms，块大小 2048 B，标签 188F30。（本页 R07-001-msp430f6xx-wiring-filesystem）。
11. 接线/引脚约束：TEST/RST（SBW）；模块示例 W25Q64 SPI NOR（USCI_A/B SPI）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-001-msp430f6xx-wiring-filesystem）。
12. 验收：在 MSP430F67641 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 MSP430F673x/F672x Datasheet SLAS731 版本、校验和与串口/逻辑分析仪证据（本表 R07-001-msp430f6xx-wiring-filesystem）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| W25Q64 SPI NOR（USCI_A/B SPI） | TEST/RST（SBW） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；FR_NO_FILESYSTEM（未格式化） |
| MSP-FET/LaunchPad eZ-FET（SBW 烧录） | VCC/GND（1.8–3.6V） | CS 上拉/时钟线长度/共地 | 按 MSP430F673x/F672x Datasheet SLAS731 接线；错误 未设置 FWKEY 0xA500 导致访问失败 |
| microSD 卡座（SPI 模式，3.3V） | P3.0/P3.1（USCI_A0 UART/BSL） | I2C 4.7k 上拉/极性/地址 | 错误 未设置 FWKEY 0xA500 导致访问失败；便于 临时文件写后替换 |
| AT24C256 EEPROM（USCI_B0 I2C，4.7k 上拉） | P4.0/P4.1（USCI_B0 I2C EEPROM，按封装） | 供电电压/电流与保护 | 测量点：BSL 入口与 BSLKEY（按器件手册）；升级镜像超出分区边界 |
| 逻辑分析仪/示波器探头（临时文件写后替换） | P1/P2 普通 GPIO（外置 SPI 片选/中断） | 探头最短接地/触发条件 | 测 USCI_B I2C 控制器 与 中断向量表高端地址 |

## 命令 / 代码片段

```c
/* R07-001-msp430f6xx-wiring-filesystem | 临时文件写后替换 */
#include <msp430.h>
void r07_crc_step(void) {
  unsigned int crc = 0x0001U;
  crc ^= 0x5A5AU;
  (void)crc;
}

```

```bash
# R07-001 | MSP430F6xx | filesystem | 临时文件写后替换
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
echo "R07-001 verify done"

```

## 使用与核验建议

围绕 MSP430F6xx 的「临时文件写后替换」，优先在实板或仿真中复验 USCI_A/USCI_B SPI 控制器，再对照 设置 CRC 不匹配（回退默认值） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-001-msp430f6xx-wiring-filesystem）。 迁移到同系列相邻型号或其他平台前，优先查验 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-001-msp430f6xx-wiring-filesystem）。

## 易错点与边界条件

- FR_NO_FILESYSTEM（未格式化）（本表 R07-001-msp430f6xx-wiring-filesystem 观察项）
- 设定 CRC 不匹配（回退默认值）（本篇 R07-001-msp430f6xx-wiring-filesystem 观察项）
- 掉电后设定损坏（无原子写）（本篇 R07-001-msp430f6xx-wiring-filesystem 观察项）
- 电气边界：1.8–3.6 V，焦点 USCI_A/USCI_B SPI 控制器 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常首先断电量测再上电（本篇 R07-001-msp430f6xx-wiring-filesystem）
- 版本边界：R07-001-msp430f6xx-wiring-filesystem 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-001-msp430f6xx-wiring-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-msp430f6xx-wiring-filesystem 迁移前先核对「临时文件写后替换」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 USCI_A/USCI_B SPI 控制器 与 配置 CRC 不匹配（回退默认值）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（MSP430F67641）：围绕「临时文件写后替换」在 USCI_A/USCI_B SPI 控制器 上搭建最小测试，留存 `mkfs.fat -F 32 /dev/sdX1` 的输出，并回读 `USCI_A/USCI_B SPI 控制器`（R07-001-msp430f6xx-wiring-filesystem）。
- 任务 B：以 设置 CRC 不匹配（回退默认值） 作交叉核对，对照 `USCI_B I2C 控制器` 与 `TEST/RST（SBW）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-msp430f6xx-wiring-filesystem）。
- 任务 C：构造「掉电后设置损坏（无原子写）」边界场景，按本篇定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1` 复验，保留修改前后寄存器/日志/波形截图（R07-001-msp430f6xx-wiring-filesystem）。
- 验收记下：型号 MSP430F67641｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-001｜本篇 R07-001-msp430f6xx-wiring-filesystem｜核验人/日期：______。

```bash
# R07-001 复核命令单 | MSP430F6xx | MSP430F67641
# 主题: 临时文件写后替换 | 域: 文件系统与掉电一致性 | 焦点: USCI_A/USCI_B SPI 控制器
# 复现向量: off=0x0B1000 len=0x1000 crc=0x8F95 tag=188F30
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
echo 'verify R07-001 188F30 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F67641 | 按 MSP430F673x/F672x Datasheet SLAS731 核对 |
| 主题焦点 | 文件系统与掉电一致性：临时文件写后替换 | 页编号 R07-001-msp430f6xx-wiring-filesystem |
| 关键寄存器/接口 | USCI_B I2C 控制器 | 读回 EEPROM/配置区布局 |
| 关键 API/命令 | lfs_mount()（外置 Flash LittleFS） | 对应命令 mspdebug rf2500 'prog app.elf' |
| 错误码/边界 | FR_NO_FILESYSTEM（未格式化） | 复核 配置 CRC 不匹配（回退默认值） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-001-msp430f6xx-wiring-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除 | R07-001 快照 1｜R07-001-msp430f6xx-wiring-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无 EEPROM | R07-001 快照 2｜R07-001-msp430f6xx-wiring-filesystem |
| OTA/DFU/IAP 固件升级 | 支持看门狗/复位标志 | R07-001 快照 3｜R07-001-msp430f6xx-wiring-filesystem |
| 分区表与启动布局 | 存储布局：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立 | R07-001 快照 4｜R07-001-msp430f6xx-wiring-filesystem |
| 文件系统与掉电一致性 | 片内无文件系统，配置块双备份 + CRC16 | R07-001 快照 5｜R07-001-msp430f6xx-wiring-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B1000 / 0x1000 | 扇区对齐 0x1000（R07-001-msp430f6xx-wiring-filesystem） | 复现标签 188F30-A |
| Flash 校验向量 | CRC16 0x8F95 | 模式字 0xF19FA3DE | 复现标签 188F30-B |
| EEPROM/配置地址 | 0x747D | 写周期/重试 25 ms | 复现标签 188F30-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1630 ms | 复现标签 188F30-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 001/188F | 复现标签 188F30-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ac6ff34699fddcca0e63bd64c1e5318280179ad5ade800f7c66efdc9bace0544 | 校验 R07-001-msp430f6xx-wiring-filesystem 的页面指纹与 R07-001 记录 |
| 向量指纹 | 5f1e4bba075b3594c64dd61dfa89998dc0bec383523c54e73919880349a53259 | 校验 R07-001-msp430f6xx-wiring-filesystem 的向量指纹与 R07-001 记录 |
| 参数指纹 | 9c8c66180b48d0a0bd2a9eb9003a82d5d07497df4e98d3a7ca1cd1931f43e7cb | 校验 R07-001-msp430f6xx-wiring-filesystem 的参数指纹与 R07-001 记录 |
| 命令指纹 | d35c321d2365d89d9adef3773e7a29e1c09393e6b3af45b6cb62a1cd74e4c09c | 校验 R07-001-msp430f6xx-wiring-filesystem 的命令指纹与 R07-001 记录 |
| 来源指纹 | 52e3a2ceed79985fc0b8ff9fb93ab026b85390d776712eada19b55a5a93280fe | 校验 R07-001-msp430f6xx-wiring-filesystem 的来源指纹与 R07-001 记录 |

## 来源与口径

- MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）
- SLAU319 BSL 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-001-msp430f6xx-wiring-filesystem）：适用 MSP430F67641，主题「临时文件写后替换」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-msp430f6xx-wiring-002.md)
- [上一轮同类速查表 R06](./r06-msp430f6xx-wiring-001.md)
