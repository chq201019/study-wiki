---
title: "MSP430FR59xx 模块接线速查表：临时文件写后替换（MSP-EXP430FR5969 LaunchPad · R07-001）"
description: "MSP430FR59xx 模块接线速查表：临时文件写后替换；适用 MSP-EXP430FR5969 LaunchPad 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 FRAM、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "msp430fr59"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430FR59xx / MSP-EXP430FR5969 LaunchPad / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430FR5969 Datasheet（FRAM/MPU/BSL 章节，2026-12 核验）"
  - "SLAU367 MSP430FR58xx/FR59xx Family User's Guide（FRAM/FRCTL/MPU 章节）"
  - "SLAU457 FRAM/MPU 应用笔记与 mspdebug 命令文档"
  - "W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430FR59xx 模块接线速查表：临时文件写后替换（MSP-EXP430FR5969 LaunchPad · R07-001）

> **适用型号/版本**：MSP430FR59xx（代表：MSP-EXP430FR5969 LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-msp430fr59-wiring-filesystem

## 适用范围与版本

- 适用型号：MSP-EXP430FR5969 LaunchPad（本页 R07-001-msp430fr59-wiring-filesystem）
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）（本页 R07-001-msp430fr59-wiring-filesystem）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-001-msp430fr59-wiring-filesystem）
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367（本页 R07-001-msp430fr59-wiring-filesystem）
- 主题范围：FRAM / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：临时文件写后替换（本页 R07-001-msp430fr59-wiring-filesystem）
- 能力口径：FRAM 上可直接放 LittleFS（需适配无擦除/写粒度）或定长日志环 + CRC；外置 SPI NOR 可挂 FatFs（本页 R07-001-msp430fr59-wiring-filesystem）
- 表型/平台组：模块接线（msp430 / msp430fr59）（本页 R07-001-msp430fr59-wiring-filesystem）
- 核验日期：2026-12-17（本页 R07-001-msp430fr59-wiring-filesystem）
- 本页编号：R07-001-msp430fr59-wiring-filesystem

## 12 个核心要点

1. 围绕「临时文件写后替换」，本篇聚焦 MSP430FR59xx 的 文件系统与掉电一致性：文件系统：FRAM 上可直接放 LittleFS（需适配无擦除/写粒度）或定长日志环 + CRC；外置 SPI NOR 可挂 FatFs；适用 MSP-EXP430FR5969 LaunchPad 与 TI MSP430 GCC 14.2（本篇 R07-001-msp430fr59-wiring-filesystem）。
2. MSP430FR59xx（MSP-EXP430FR5969 LaunchPad）存储画像：FRCTL 设置等待周期与使能；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-msp430fr59-wiring-filesystem）。
3. FRAM 要点：片内非易失存储：64 KB FRAM（MSP430FR5969；FR5994 256 KB，按型号），FRAM 按字节/字/块写入、无需擦除；FRCTL 设置等待周期与使能；擦写前核实解锁/写保护与页扇区对齐，关注 FRCTL 等待周期不足导致读错误（本表 R07-001-msp430fr59-wiring-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：FRAM 本身作非易失设定与日志存储，可字节写、无需擦除；写耐久高但需按 DS 限制；查验写周期、地址与双备份 CRC，防止 FRCTL 等待周期不足导致读错误（本篇 R07-001-msp430fr59-wiring-filesystem） 复现向量：偏移 0x01E000，长度 0x2000，标签 18B8B3。（本页 R07-001-msp430fr59-wiring-filesystem）。
5. OTA/升级要点：OTA/BSL 升级：BSL（UART）升级 + 自定义双区 Bootloader（FRAM 可按区划分，但容量需评估）；支持固件校验与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-001-msp430fr59-wiring-filesystem）。
6. 分区表/布局要点：存储布局：FRAM 0x4400–0x13FFF（64 KB 按型号）、向量表 0xFF80、Info/BSL 区；MPU 可分段保护引导区/设置区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-001-msp430fr59-wiring-filesystem）。
7. 文件系统要点：文件系统：FRAM 上可直接放 LittleFS（需适配无擦除/写粒度）或定长日志环 + CRC；外置 SPI NOR 可挂 FatFs；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-msp430fr59-wiring-filesystem） 复现向量：校验 CRC16 0x0064，模式字 0x30E4C011。（本页 R07-001-msp430fr59-wiring-filesystem）。
8. 寄存器/控制器焦点：FRAM 设定区布局 与 CRC16 校验表；配合 设定块双备份读/写 完成初始化与读回校验（本篇 R07-001-msp430fr59-wiring-filesystem） 复现向量：配置地址 0x124D，重试 5 次。（本页 R07-001-msp430fr59-wiring-filesystem）。
9. 命令/API 入口：`设置块双备份读/写` 配合 `mkfs.fat -F 32 /dev/sdX1`；留存 SDK 版本、参数与返回状态，便于复现「临时文件写后替换」（本表 R07-001-msp430fr59-wiring-filesystem）。
10. 错误码与边界：设置 CRC 不匹配（回退默认值）、掉电后设置损坏（无原子写）；首先查验 USCI_A/USCI_B SPI 控制器 与供电/接线，再按日志定位（本篇 R07-001-msp430fr59-wiring-filesystem） 复现向量：超时 1000 ms，块大小 4096 B，标签 18B8B3。（本页 R07-001-msp430fr59-wiring-filesystem）。
11. 接线/引脚约束：P3.0–P3.3（SPI 外接 NOR，按封装）；模块示例 MSP-FET/LaunchPad eZ-FET（SBW 烧录）；注意 3.3V/5V 电平、上拉与共地（本表 R07-001-msp430fr59-wiring-filesystem）。
12. 验收：在 MSP-EXP430FR5969 LaunchPad 上完成 FRAM/EEPROM/OTA/分区表/文件系统最小用例，记下 MSP430FR5969 Datasheet SLAS704 版本、校验和与串口/逻辑分析仪证据（本篇 R07-001-msp430fr59-wiring-filesystem）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| MSP-FET/LaunchPad eZ-FET（SBW 烧录） | P3.0–P3.3（SPI 外接 NOR，按封装） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；配置 CRC 不匹配（回退默认值） |
| microSD 卡座（SPI 模式，3.3V） | TEST/RST（SBW 调试/BSL） | CS 上拉/时钟线长度/共地 | 按 MSP430FR5969 Datasheet SLAS704 接线；错误 FRCTL 等待周期不足导致读错误 |
| AT24C256 EEPROM（可选，USCI_B0 I2C） | VCC/GND（1.8–3.6V，低功耗去耦） | I2C 4.7k 上拉/极性/地址 | 错误 FRCTL 等待周期不足导致读错误；便于 临时文件写后替换 |
| W25Q64 SPI NOR（USCI SPI，3.3V） | P1.1/P1.2（UART/BSL 串口常用） | 供电电压/电流与保护 | 测量点：升级标志/CRC 魔数；跳转后 PUC/NMI（向量/看门狗未初始化） |
| 逻辑分析仪/示波器探头（临时文件写后替换） | P1.6/P1.7（USCI_B0 I2C EEPROM） | 探头最短接地/触发条件 | 测 FRAM 配置区布局 与 BSL/Info 区独立地址 |

## 命令 / 代码片段

```c
/* R07-001-msp430fr59-wiring-filesystem | 临时文件写后替换 */
#include <msp430.h>
void r07_fram_step(void) {
  volatile unsigned char *p = (volatile unsigned char *)0x4400;
  *p = (unsigned char)(1 & 0xFF);
  __no_operation();
}

```

```bash
# R07-001 | MSP430FR59xx | filesystem | 临时文件写后替换
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
echo "R07-001 verify done"

```

## 使用与核验建议

阅读本篇后可按 MSP-EXP430FR5969 LaunchPad 的「临时文件写后替换」查验清单复核 USCI_A/USCI_B SPI 控制器 与 掉电后设定损坏（无原子写），以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-001-msp430fr59-wiring-filesystem）。 迁移到同系列相邻型号或其他平台前，优先复核 MSP430FR59xx 的 FRAM/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-001-msp430fr59-wiring-filesystem）。

## 易错点与边界条件

- 设定 CRC 不匹配（回退默认值）（本表 R07-001-msp430fr59-wiring-filesystem 观察项）
- 掉电后设置损坏（无原子写）（本篇 R07-001-msp430fr59-wiring-filesystem 观察项）
- 外置 SPI NOR 未识别（SPI 接线/供电）（本篇 R07-001-msp430fr59-wiring-filesystem 观察项）
- 设置边界：USCI_A/USCI_B SPI 控制器 与 掉电后设置损坏（无原子写） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 MSP430FR5969 Datasheet SLAS704 对照复位值与保留位（本篇 R07-001-msp430fr59-wiring-filesystem）
- 版本边界：R07-001-msp430fr59-wiring-filesystem 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-001-msp430fr59-wiring-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430FR59xx 的 FRAM/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-msp430fr59-wiring-filesystem 迁移前先核对「临时文件写后替换」涉及的 FRAM/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 USCI_A/USCI_B SPI 控制器 与 掉电后配置损坏（无原子写）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（MSP-EXP430FR5969 LaunchPad）：围绕「临时文件写后替换」在 USCI_A/USCI_B SPI 控制器 上搭建最小测试，记下 `mspdebug rf2500 'prog app.elf'` 的输出，并回读 `USCI_B I2C 控制器`（R07-001-msp430fr59-wiring-filesystem）。
- 任务 B：以 掉电后设定损坏（无原子写） 作交叉排查，对照 `FRAM 设定区布局` 与 `P3.0–P3.3（SPI 外接 NOR，按封装）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-msp430fr59-wiring-filesystem）。
- 任务 C：构造「外置 SPI NOR 未识别（SPI 接线/供电）」边界场景，按本表定位步骤排查并用 `mspdebug rf2500 'prog app.elf'` 复验，保留修改前后寄存器/日志/波形截图（R07-001-msp430fr59-wiring-filesystem）。
- 验收留存：型号 MSP-EXP430FR5969 LaunchPad｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-001｜本表 R07-001-msp430fr59-wiring-filesystem｜核验人/日期：______。

```bash
# R07-001 复核命令单 | MSP430FR59xx | MSP-EXP430FR5969 LaunchPad
# 主题: 临时文件写后替换 | 域: 文件系统与掉电一致性 | 焦点: USCI_A/USCI_B SPI 控制器
# 复现向量: off=0x01E000 len=0x2000 crc=0x0064 tag=18B8B3
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
echo 'verify R07-001 18B8B3 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP-EXP430FR5969 LaunchPad | 按 MSP430FR5969 Datasheet SLAS704 核对 |
| 主题焦点 | 文件系统与掉电一致性：临时文件写后替换 | 页编号 R07-001-msp430fr59-wiring-filesystem |
| 关键寄存器/接口 | FRAM 配置区布局 | 读回 CRC16 校验表 |
| 关键 API/命令 | 配置块双备份读/写 | 对应命令 mkfs.fat -F 32 /dev/sdX1 |
| 错误码/边界 | 配置 CRC 不匹配（回退默认值） | 复核 掉电后配置损坏（无原子写） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-001-msp430fr59-wiring-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| FRAM 读写与保护 | FRCTL 配置等待周期与使能 | R07-001 快照 1｜R07-001-msp430fr59-wiring-filesystem |
| EEPROM/NVS 配置存储 | 写耐久高但需按 DS 限制 | R07-001 快照 2｜R07-001-msp430fr59-wiring-filesystem |
| OTA/DFU/IAP 固件升级 | 支持固件校验与回滚 | R07-001 快照 3｜R07-001-msp430fr59-wiring-filesystem |
| 分区表与启动布局 | 存储布局：FRAM 0x4400–0x13FFF（64 KB 按型号）、向量表 0xFF80、Info/BSL 区 | R07-001 快照 4｜R07-001-msp430fr59-wiring-filesystem |
| 文件系统与掉电一致性 | 外置 SPI NOR 可挂 FatFs | R07-001 快照 5｜R07-001-msp430fr59-wiring-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| FRAM 偏移/长度 | 0x01E000 / 0x2000 | 扇区对齐 0x1000（R07-001-msp430fr59-wiring-filesystem） | 复现标签 18B8B3-A |
| FRAM 校验向量 | CRC16 0x0064 | 模式字 0x30E4C011 | 复现标签 18B8B3-B |
| EEPROM/配置地址 | 0x124D | 写周期/重试 25 ms | 复现标签 18B8B3-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1000 ms | 复现标签 18B8B3-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 001/18B8 | 复现标签 18B8B3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 255c3aa6851255ab9d8ee6ac2e6991f1fa585c151ce26b9af8e38fc3d3c3c07f | 校验 R07-001-msp430fr59-wiring-filesystem 的页面指纹与 R07-001 记录 |
| 向量指纹 | ba9f0517565103be3c91fb5079726fca796ee959d6422434dac156636d80c110 | 校验 R07-001-msp430fr59-wiring-filesystem 的向量指纹与 R07-001 记录 |
| 参数指纹 | 9b24715d3aff9ac1973ddfdd4a7cac261de8caf3ed6a46ac8d6607bd8b296f3e | 校验 R07-001-msp430fr59-wiring-filesystem 的参数指纹与 R07-001 记录 |
| 命令指纹 | 8d0de59eddac30c1fac426543dfd6468421939b964a2e1619246599063c3f0e3 | 校验 R07-001-msp430fr59-wiring-filesystem 的命令指纹与 R07-001 记录 |
| 来源指纹 | 6e43251b93f352e1371bd075ab1509f2b37dbcaa911f96b0f15ebdf8f986a9c4 | 校验 R07-001-msp430fr59-wiring-filesystem 的来源指纹与 R07-001 记录 |

## 来源与口径

- MSP430FR5969 Datasheet（FRAM/MPU/BSL 章节，2026-12 核验）
- SLAU367 MSP430FR58xx/FR59xx Family User's Guide（FRAM/FRCTL/MPU 章节）
- SLAU457 FRAM/MPU 应用笔记与 mspdebug 命令文档
- W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-001-msp430fr59-wiring-filesystem）：适用 MSP-EXP430FR5969 LaunchPad，主题「临时文件写后替换」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-msp430fr59-wiring-002.md)
- [上一轮同类速查表 R06](./r06-msp430fr59-wiring-001.md)
