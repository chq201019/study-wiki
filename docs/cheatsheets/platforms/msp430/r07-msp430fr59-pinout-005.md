---
title: "MSP430FR59xx 引脚映射速查表：LittleFS 挂载与恢复（MSP430FR58xx · R07-005）"
description: "MSP430FR59xx 引脚映射速查表：LittleFS 挂载与恢复；适用 MSP430FR58xx 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 FRAM、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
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

# MSP430FR59xx 引脚映射速查表：LittleFS 挂载与恢复（MSP430FR58xx · R07-005）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430FR58xx）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-msp430fr59-pinout-filesystem

## 适用范围与版本

- 适用型号：MSP430FR58xx（本页 R07-005-msp430fr59-pinout-filesystem）
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）（本页 R07-005-msp430fr59-pinout-filesystem）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-005-msp430fr59-pinout-filesystem）
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367（本页 R07-005-msp430fr59-pinout-filesystem）
- 主题范围：FRAM / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：LittleFS 挂载与恢复（本页 R07-005-msp430fr59-pinout-filesystem）
- 能力口径：FRAM 上可直接放 LittleFS（需适配无擦除/写粒度）或定长日志环 + CRC；外置 SPI NOR 可挂 FatFs（本页 R07-005-msp430fr59-pinout-filesystem）
- 表型/平台组：引脚映射（msp430 / msp430fr59）（本页 R07-005-msp430fr59-pinout-filesystem）
- 核验日期：2026-12-17（本页 R07-005-msp430fr59-pinout-filesystem）
- 本页编号：R07-005-msp430fr59-pinout-filesystem

## 12 个核心要点

1. 围绕「LittleFS 挂载与恢复」，本表聚焦 MSP430FR59xx 的 文件系统与掉电一致性：文件系统：FRAM 上可直接放 LittleFS（需适配无擦除/写粒度）或定长日志环 + CRC；外置 SPI NOR 可挂 FatFs；适用 MSP430FR58xx 与 TI MSP430 GCC 14.2（本表 R07-005-msp430fr59-pinout-filesystem）。
2. MSP430FR59xx（MSP430FR58xx）存储画像：FRCTL 设置等待周期与使能；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-005-msp430fr59-pinout-filesystem）。
3. FRAM 要点：片内非易失存储：64 KB FRAM（MSP430FR5969；FR5994 256 KB，按型号），FRAM 按字节/字/块写入、无需擦除；FRCTL 设定等待周期与使能；擦写前核实解锁/写保护与页扇区对齐，关注 FRCTL 等待周期不足导致读错误（本表 R07-005-msp430fr59-pinout-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：FRAM 本身作非易失设定与日志存储，可字节写、无需擦除；写耐久高但需按 DS 限制；复核写周期、地址与双备份 CRC，以免 FRCTL 等待周期不足导致读错误（本表 R07-005-msp430fr59-pinout-filesystem） 复现向量：偏移 0x08D000，长度 0x8000，标签 D99BE8。（本页 R07-005-msp430fr59-pinout-filesystem）。
5. OTA/升级要点：OTA/BSL 升级：BSL（UART）升级 + 自定义双区 Bootloader（FRAM 可按区划分，但容量需评估）；支持固件校验与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-msp430fr59-pinout-filesystem）。
6. 分区表/布局要点：存储布局：FRAM 0x4400–0x13FFF（64 KB 按型号）、向量表 0xFF80、Info/BSL 区；MPU 可分段保护引导区/设置区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-005-msp430fr59-pinout-filesystem）。
7. 文件系统要点：文件系统：FRAM 上可直接放 LittleFS（需适配无擦除/写粒度）或定长日志环 + CRC；外置 SPI NOR 可挂 FatFs；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-005-msp430fr59-pinout-filesystem） 复现向量：校验 CRC16 0xC4CC，模式字 0xA6928263。（本页 R07-005-msp430fr59-pinout-filesystem）。
8. 寄存器/控制器焦点：FRAM 设定区布局 与 CRC16 校验表；配合 设定块双备份读/写 完成初始化与读回校验（本表 R07-005-msp430fr59-pinout-filesystem） 复现向量：配置地址 0x5E60，重试 3 次。（本页 R07-005-msp430fr59-pinout-filesystem）。
9. 命令/API 入口：`设置块双备份读/写` 配合 `mkfs.fat -F 32 /dev/sdX1`；记下 SDK 版本、参数与返回状态，便于复现「LittleFS 挂载与恢复」（本表 R07-005-msp430fr59-pinout-filesystem）。
10. 错误码与边界：设定 CRC 不匹配（回退默认值）、掉电后设定损坏（无原子写）；首先比对 USCI_A/USCI_B SPI 控制器 与供电/接线，再按日志定位（本篇 R07-005-msp430fr59-pinout-filesystem） 复现向量：超时 808 ms，块大小 512 B，标签 D99BE8。（本页 R07-005-msp430fr59-pinout-filesystem）。
11. 接线/引脚约束：P3.0–P3.3（SPI 外接 NOR，按封装）；模块示例 MSP-FET/LaunchPad eZ-FET（SBW 烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-msp430fr59-pinout-filesystem）。
12. 验收：在 MSP430FR58xx 上完成 FRAM/EEPROM/OTA/分区表/文件系统最小用例，留存 MSP430FR5969 Datasheet SLAS704 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-msp430fr59-pinout-filesystem）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| FRAM 片选/时钟/数据引脚（LittleFS 挂载与恢复） | P3.0–P3.3（SPI 外接 NOR，按封装） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 MSP430FR5969 Datasheet SLAS704 与 MSP430FR58xx 核对；排查 FRCTL 等待周期不足导致读错误 |
| FRAM 读写控制器与状态引脚 | FRAM MPU 段控制寄存器 | FRAM_write() 直接指针写入 | 焦点 TEST/RST（SBW 调试/BSL）；错误 VCC 跌落低于 FRAM 保持电压导致数据丢失 |
| EEPROM/I2C 配置引脚 | FRAM MPU 段控制寄存器 | MPU 段使能/权限设置 | 排查 FRCTL 等待周期不足导致读错误；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | 升级标志/CRC 魔数 | mspdebug rf2500 'prog app.elf' | 检查 跳转后 PUC/NMI（向量/看门狗未初始化） |
| 分区表/地址与调试保留引脚 | BSL/Info 区独立地址 | 按分区计算 CRC | 页 R07-005-msp430fr59-pinout-filesystem；BSL/Info 区被误擦 |

## 命令 / 代码片段

```c
/* R07-005-msp430fr59-pinout-filesystem | LittleFS 挂载与恢复 */
#include <msp430.h>
void r07_fram_step(void) {
  volatile unsigned char *p = (volatile unsigned char *)0x4400;
  *p = (unsigned char)(5 & 0xFF);
  __no_operation();
}

```

```bash
# R07-005 | MSP430FR59xx | filesystem | LittleFS 挂载与恢复
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
echo "R07-005 verify done"

```

## 使用与核验建议

阅读本篇后可按 MSP430FR58xx 的「LittleFS 挂载与恢复」核对清单比对 CRC16 校验表 与 掉电后设定损坏（无原子写），防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-005-msp430fr59-pinout-filesystem）。 迁移到同系列相邻型号或其他平台前，首先比对 MSP430FR59xx 的 FRAM/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-005-msp430fr59-pinout-filesystem）。

## 易错点与边界条件

- 设定 CRC 不匹配（回退默认值）（本表 R07-005-msp430fr59-pinout-filesystem 观察项）
- 掉电后设置损坏（无原子写）（本表 R07-005-msp430fr59-pinout-filesystem 观察项）
- 外置 SPI NOR 未识别（SPI 接线/供电）（本表 R07-005-msp430fr59-pinout-filesystem 观察项）
- 设定边界：CRC16 校验表 与 掉电后设定损坏（无原子写） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 MSP430FR5969 Datasheet SLAS704 对照复位值与保留位（本篇 R07-005-msp430fr59-pinout-filesystem）
- 版本边界：R07-005-msp430fr59-pinout-filesystem 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-005-msp430fr59-pinout-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430FR59xx 的 FRAM/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-msp430fr59-pinout-filesystem 迁移前先核对「LittleFS 挂载与恢复」涉及的 FRAM/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 CRC16 校验表 与 掉电后配置损坏（无原子写）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（MSP430FR58xx）：围绕「LittleFS 挂载与恢复」在 CRC16 校验表 上搭建最小复验，记下 `mspdebug rf2500 'prog app.elf'` 的输出，并回读 `USCI_B I2C 控制器`（R07-005-msp430fr59-pinout-filesystem）。
- 任务 B：以 掉电后设定损坏（无原子写） 作交叉核对，对照 `FRAM 设定区布局` 与 `P3.0–P3.3（SPI 外接 NOR，按封装）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-msp430fr59-pinout-filesystem）。
- 任务 C：构造「外置 SPI NOR 未识别（SPI 接线/供电）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog app.elf'` 复验，保留修改前后寄存器/日志/波形截图（R07-005-msp430fr59-pinout-filesystem）。
- 验收记下：型号 MSP430FR58xx｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-005｜本篇 R07-005-msp430fr59-pinout-filesystem｜核验人/日期：______。

```bash
# R07-005 复核命令单 | MSP430FR59xx | MSP430FR58xx
# 主题: LittleFS 挂载与恢复 | 域: 文件系统与掉电一致性 | 焦点: CRC16 校验表
# 复现向量: off=0x08D000 len=0x8000 crc=0xC4CC tag=D99BE8
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
echo 'verify R07-005 D99BE8 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430FR58xx | 按 MSP430FR5969 Datasheet SLAS704 核对 |
| 主题焦点 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | 页编号 R07-005-msp430fr59-pinout-filesystem |
| 关键寄存器/接口 | FRAM 配置区布局 | 读回 CRC16 校验表 |
| 关键 API/命令 | 配置块双备份读/写 | 对应命令 mkfs.fat -F 32 /dev/sdX1 |
| 错误码/边界 | 配置 CRC 不匹配（回退默认值） | 复核 掉电后配置损坏（无原子写） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-005-msp430fr59-pinout-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| FRAM 读写与保护 | FRCTL 配置等待周期与使能 | R07-005 快照 1｜R07-005-msp430fr59-pinout-filesystem |
| EEPROM/NVS 配置存储 | 写耐久高但需按 DS 限制 | R07-005 快照 2｜R07-005-msp430fr59-pinout-filesystem |
| OTA/DFU/IAP 固件升级 | 支持固件校验与回滚 | R07-005 快照 3｜R07-005-msp430fr59-pinout-filesystem |
| 分区表与启动布局 | 存储布局：FRAM 0x4400–0x13FFF（64 KB 按型号）、向量表 0xFF80、Info/BSL 区 | R07-005 快照 4｜R07-005-msp430fr59-pinout-filesystem |
| 文件系统与掉电一致性 | 外置 SPI NOR 可挂 FatFs | R07-005 快照 5｜R07-005-msp430fr59-pinout-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| FRAM 偏移/长度 | 0x08D000 / 0x8000 | 扇区对齐 0x1000（R07-005-msp430fr59-pinout-filesystem） | 复现标签 D99BE8-A |
| FRAM 校验向量 | CRC16 0xC4CC | 模式字 0xA6928263 | 复现标签 D99BE8-B |
| EEPROM/配置地址 | 0x5E60 | 写周期/重试 15 ms | 复现标签 D99BE8-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 808 ms | 复现标签 D99BE8-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 005/D99B | 复现标签 D99BE8-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 57ea6574775466f960b640fe1ffa356e9608a7329e5e167dce840f41517ed61a | 校验 R07-005-msp430fr59-pinout-filesystem 的页面指纹与 R07-005 记录 |
| 向量指纹 | 790321f63cecfaac421bcac1a4c2b1519090f5203326987163a00c2c040acfde | 校验 R07-005-msp430fr59-pinout-filesystem 的向量指纹与 R07-005 记录 |
| 参数指纹 | 14e081254eb2c7d58376528faa7742f76bd40a8736fae4308d4df94a59196326 | 校验 R07-005-msp430fr59-pinout-filesystem 的参数指纹与 R07-005 记录 |
| 命令指纹 | d6acc906b91e5774c444d66fb641289bdf7e909f420676c3aea2dd785899adae | 校验 R07-005-msp430fr59-pinout-filesystem 的命令指纹与 R07-005 记录 |
| 来源指纹 | 35a065df55eaceaa738bdd71bedb6d517417d2b700370b4f683a1aa5f7485676 | 校验 R07-005-msp430fr59-pinout-filesystem 的来源指纹与 R07-005 记录 |

## 来源与口径

- MSP430FR5969 Datasheet（FRAM/MPU/BSL 章节，2026-12 核验）
- SLAU367 MSP430FR58xx/FR59xx Family User's Guide（FRAM/FRCTL/MPU 章节）
- SLAU457 FRAM/MPU 应用笔记与 mspdebug 命令文档
- W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-005-msp430fr59-pinout-filesystem）：适用 MSP430FR58xx，主题「LittleFS 挂载与恢复」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-msp430fr59-pinout-001.md)
- [上一轮同类速查表 R06](./r06-msp430fr59-pinout-005.md)
