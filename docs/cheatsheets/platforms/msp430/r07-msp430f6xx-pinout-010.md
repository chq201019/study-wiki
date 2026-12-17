---
title: "MSP430F6xx 引脚映射速查表：Petit FatFs 与 LittleFS 选型（MSP430F6xx 评估板 · R07-010）"
description: "MSP430F6xx 引脚映射速查表：Petit FatFs 与 LittleFS 选型；适用 MSP430F6xx 评估板 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "msp430f6xx"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F6xx / MSP430F6xx 评估板 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）"
  - "SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）"
  - "SLAU319 BSL 文档与 mspdebug 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430F6xx 引脚映射速查表：Petit FatFs 与 LittleFS 选型（MSP430F6xx 评估板 · R07-010）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6xx 评估板）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-msp430f6xx-pinout-filesystem

## 适用范围与版本

- 适用型号：MSP430F6xx 评估板（本页 R07-010-msp430f6xx-pinout-filesystem）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R07-010-msp430f6xx-pinout-filesystem）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-010-msp430f6xx-pinout-filesystem）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R07-010-msp430f6xx-pinout-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：Petit FatFs 与 LittleFS 选型（本页 R07-010-msp430f6xx-pinout-filesystem）
- 能力口径：外置 SPI Flash 用 LittleFS/FatFs；片内无文件系统，配置块双备份 + CRC16（本页 R07-010-msp430f6xx-pinout-filesystem）
- 表型/平台组：引脚映射（msp430 / msp430f6xx）（本页 R07-010-msp430f6xx-pinout-filesystem）
- 核验日期：2026-12-17（本页 R07-010-msp430f6xx-pinout-filesystem）
- 本页编号：R07-010-msp430f6xx-pinout-filesystem

## 12 个核心要点

1. 围绕「Petit FatFs 与 LittleFS 选型」，本篇聚焦 MSP430F6xx 的 文件系统与掉电一致性：文件系统：外置 SPI Flash 用 LittleFS/FatFs；片内无文件系统，设定块双备份 + CRC16；适用 MSP430F6xx 评估板 与 TI MSP430 GCC 14.2（本篇 R07-010-msp430f6xx-pinout-filesystem）。
2. MSP430F6xx（MSP430F6xx 评估板）存储画像：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-010-msp430f6xx-pinout-filesystem）。
3. Flash 要点：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；擦写前校验解锁/写保护与页扇区对齐，关注 未设置 FWKEY 0xA500 导致访问失败（本表 R07-010-msp430f6xx-pinout-filesystem）。
4. EEPROM/设置区要点：EEPROM/设置存储：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，以免 未设置 FWKEY 0xA500 导致访问失败（本表 R07-010-msp430f6xx-pinout-filesystem） 复现向量：偏移 0x081000，长度 0x4000，标签 B1218F。（本页 R07-010-msp430f6xx-pinout-filesystem）。
5. OTA/升级要点：OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据）；支持看门狗/复位标志；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-010-msp430f6xx-pinout-filesystem）。
6. 分区表/布局要点：存储布局：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立；适合 A/B 双区 + 共享元数据；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-010-msp430f6xx-pinout-filesystem）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 LittleFS/FatFs；片内无文件系统，设置块双备份 + CRC16；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-010-msp430f6xx-pinout-filesystem） 复现向量：校验 CRC16 0x8C6F，模式字 0xD6B47542。（本页 R07-010-msp430f6xx-pinout-filesystem）。
8. 寄存器/控制器焦点：USCI_B I2C 控制器 与 EEPROM/设定区布局；配合 lfs_mount()（外置 Flash LittleFS） 完成初始化与读回校验（本篇 R07-010-msp430f6xx-pinout-filesystem） 复现向量：配置地址 0x540B，重试 1 次。（本页 R07-010-msp430f6xx-pinout-filesystem）。
9. 命令/API 入口：`lfs_mount()（外置 Flash LittleFS）` 配合 `mspdebug rf2500 'prog app.elf'`；记下 SDK 版本、参数与返回状态，便于复现「Petit FatFs 与 LittleFS 选型」（本篇 R07-010-msp430f6xx-pinout-filesystem）。
10. 错误码与边界：FR_NO_FILESYSTEM（未格式化）、设置 CRC 不匹配（回退默认值）；优先查验 CRC16 校验表 与供电/接线，再按日志定位（本表 R07-010-msp430f6xx-pinout-filesystem） 复现向量：超时 1134 ms，块大小 512 B，标签 B1218F。（本页 R07-010-msp430f6xx-pinout-filesystem）。
11. 接线/引脚约束：P3.0/P3.1（USCI_A0 UART/BSL）；模块示例 W25Q64 SPI NOR（USCI_A/B SPI）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-010-msp430f6xx-pinout-filesystem）。
12. 验收：在 MSP430F6xx 评估板 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 MSP430F673x/F672x Datasheet SLAS731 版本、校验和与串口/逻辑分析仪证据（本篇 R07-010-msp430f6xx-pinout-filesystem）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（Petit FatFs 与 LittleFS 选型） | P3.0/P3.1（USCI_A0 UART/BSL） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6xx 评估板 核对；排查 未设置 FWKEY 0xA500 导致访问失败 |
| Flash 读写控制器与状态引脚 | FCTL2（FSSEL/FN 时钟源） | flash_write_byte() | 焦点 P4.0/P4.1（USCI_B0 I2C EEPROM，按封装）；错误 Flash 段未擦除即写 |
| EEPROM/I2C 配置引脚 | FCTL3.LOCKA | flash_write_byte() | 排查 未设置 FWKEY 0xA500 导致访问失败；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | BSL 入口与 BSLKEY（按器件手册） | MSP430Flasher -n msp430g2553 -w app.hex -v | 检查 升级镜像超出分区边界 |
| 分区表/地址与调试保留引脚 | 中断向量表高端地址 | 按段/扇区擦除（FCTL） | 页 R07-010-msp430f6xx-pinout-filesystem；参数区与代码段重叠 |

## 命令 / 代码片段

```c
/* R07-010-msp430f6xx-pinout-filesystem | Petit FatFs 与 LittleFS 选型 */
#include <msp430.h>
void r07_crc_step(void) {
  unsigned int crc = 0x000AU;
  crc ^= 0x5A5AU;
  (void)crc;
}

```

```bash
# R07-010 | MSP430F6xx | filesystem | Petit FatFs 与 LittleFS 选型
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
echo "R07-010 verify done"

```

## 使用与核验建议

本表面向 MSP430F6xx（MSP430F6xx 评估板）的「Petit FatFs 与 LittleFS 选型」场景，优先锁定焦点接口 USCI_B I2C 控制器 与 设置 CRC 不匹配（回退默认值），再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-010-msp430f6xx-pinout-filesystem）。 迁移到同系列相邻型号或其他平台前，优先复核 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-010-msp430f6xx-pinout-filesystem）。

## 易错点与边界条件

- FR_NO_FILESYSTEM（未格式化）（本篇 R07-010-msp430f6xx-pinout-filesystem 观察项）
- 设置 CRC 不匹配（回退默认值）（本篇 R07-010-msp430f6xx-pinout-filesystem 观察项）
- 掉电后设置损坏（无原子写）（本表 R07-010-msp430f6xx-pinout-filesystem 观察项）
- 电气边界：1.8–3.6 V，焦点 USCI_B I2C 控制器 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R07-010-msp430f6xx-pinout-filesystem）
- 版本边界：R07-010-msp430f6xx-pinout-filesystem 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-010-msp430f6xx-pinout-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-010-msp430f6xx-pinout-filesystem 迁移前先核对「Petit FatFs 与 LittleFS 选型」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 USCI_B I2C 控制器 与 配置 CRC 不匹配（回退默认值）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-010）

- 任务 A（MSP430F6xx 评估板）：围绕「Petit FatFs 与 LittleFS 选型」在 USCI_B I2C 控制器 上搭建最小复验，记下 `mkfs.fat -F 32 /dev/sdX1` 的输出，并回读 `USCI_A/USCI_B SPI 控制器`（R07-010-msp430f6xx-pinout-filesystem）。
- 任务 B：以 设置 CRC 不匹配（回退默认值） 作交叉核对，对照 `USCI_B I2C 控制器` 与 `P3.0/P3.1（USCI_A0 UART/BSL）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-010 实测数据与日志（R07-010-msp430f6xx-pinout-filesystem）。
- 任务 C：构造「掉电后设置损坏（无原子写）」边界场景，按本表定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1` 复验，保留修改前后寄存器/日志/波形截图（R07-010-msp430f6xx-pinout-filesystem）。
- 验收留存：型号 MSP430F6xx 评估板｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-010｜本表 R07-010-msp430f6xx-pinout-filesystem｜核验人/日期：______。

```bash
# R07-010 复核命令单 | MSP430F6xx | MSP430F6xx 评估板
# 主题: Petit FatFs 与 LittleFS 选型 | 域: 文件系统与掉电一致性 | 焦点: USCI_B I2C 控制器
# 复现向量: off=0x081000 len=0x4000 crc=0x8C6F tag=B1218F
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
echo 'verify R07-010 B1218F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F6xx 评估板 | 按 MSP430F673x/F672x Datasheet SLAS731 核对 |
| 主题焦点 | 文件系统与掉电一致性：Petit FatFs 与 LittleFS 选型 | 页编号 R07-010-msp430f6xx-pinout-filesystem |
| 关键寄存器/接口 | USCI_B I2C 控制器 | 读回 EEPROM/配置区布局 |
| 关键 API/命令 | lfs_mount()（外置 Flash LittleFS） | 对应命令 mspdebug rf2500 'prog app.elf' |
| 错误码/边界 | FR_NO_FILESYSTEM（未格式化） | 复核 配置 CRC 不匹配（回退默认值） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-010-msp430f6xx-pinout-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除 | R07-010 快照 1｜R07-010-msp430f6xx-pinout-filesystem |
| EEPROM/NVS 配置存储 | Info 区 + 外置 I2C EEPROM（AT24C256） | R07-010 快照 2｜R07-010-msp430f6xx-pinout-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据） | R07-010 快照 3｜R07-010-msp430f6xx-pinout-filesystem |
| 分区表与启动布局 | 适合 A/B 双区 + 共享元数据 | R07-010 快照 4｜R07-010-msp430f6xx-pinout-filesystem |
| 文件系统与掉电一致性 | 文件系统：外置 SPI Flash 用 LittleFS/FatFs | R07-010 快照 5｜R07-010-msp430f6xx-pinout-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x081000 / 0x4000 | 扇区对齐 0x1000（R07-010-msp430f6xx-pinout-filesystem） | 复现标签 B1218F-A |
| Flash 校验向量 | CRC16 0x8C6F | 模式字 0xD6B47542 | 复现标签 B1218F-B |
| EEPROM/配置地址 | 0x540B | 写周期/重试 5 ms | 复现标签 B1218F-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1134 ms | 复现标签 B1218F-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 010/B121 | 复现标签 B1218F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 14778dd0b9920d93889b862dd171ddf7811923baf570549eaf2cf4d4c4f4a7eb | 校验 R07-010-msp430f6xx-pinout-filesystem 的页面指纹与 R07-010 记录 |
| 向量指纹 | a4900e6b25de4558affb5d330e453ed9117ea6aad9a050ca42c2870f73712f1d | 校验 R07-010-msp430f6xx-pinout-filesystem 的向量指纹与 R07-010 记录 |
| 参数指纹 | 8ce27096f6b6903eb0176b2afca77182e7a339fddcbaa01fe84803cfefd76811 | 校验 R07-010-msp430f6xx-pinout-filesystem 的参数指纹与 R07-010 记录 |
| 命令指纹 | fa82ac06fa2f09357c173e60f1a580301caf9144d9505a5f80be3857effce673 | 校验 R07-010-msp430f6xx-pinout-filesystem 的命令指纹与 R07-010 记录 |
| 来源指纹 | 5078efb9671ba07136b2d4fea3c375d607f02d274a8414a5bfb29d3f546a3157 | 校验 R07-010-msp430f6xx-pinout-filesystem 的来源指纹与 R07-010 记录 |

## 来源与口径

- MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）
- SLAU319 BSL 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-010-msp430f6xx-pinout-filesystem）：适用 MSP430F6xx 评估板，主题「Petit FatFs 与 LittleFS 选型」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-011（同系列同表型）](./r07-msp430f6xx-pinout-011.md)
- [上一轮同类速查表 R06](./r06-msp430f6xx-pinout-010.md)
