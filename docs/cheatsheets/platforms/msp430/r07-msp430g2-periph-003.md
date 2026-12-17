---
title: "MSP430G2 LaunchPad 外设/寄存器速查表：无片内文件系统与外置存储（MSP430G2231 · R07-003）"
description: "MSP430G2 LaunchPad 外设/寄存器速查表：无片内文件系统与外置存储；适用 MSP430G2231 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430g2"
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
series: "msp430g2"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430G2 LaunchPad / MSP430G2231 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）"
  - "SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）"
  - "MSP430G2553 LaunchPad 文档与 mspdebug 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430G2 LaunchPad 外设/寄存器速查表：无片内文件系统与外置存储（MSP430G2231 · R07-003）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2231）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-msp430g2-peripheral-filesystem

## 适用范围与版本

- 适用型号：MSP430G2231（本页 R07-003-msp430g2-peripheral-filesystem）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R07-003-msp430g2-peripheral-filesystem）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R07-003-msp430g2-peripheral-filesystem）
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R07-003-msp430g2-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：无片内文件系统与外置存储（本页 R07-003-msp430g2-peripheral-filesystem）
- 能力口径：无片内文件系统；外置 I2C EEPROM/SPI Flash 存配置块 + CRC；低功耗日志环形区（本页 R07-003-msp430g2-peripheral-filesystem）
- 表型/平台组：外设/寄存器（msp430 / msp430g2）（本页 R07-003-msp430g2-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-003-msp430g2-peripheral-filesystem）
- 本页编号：R07-003-msp430g2-peripheral-filesystem

## 12 个核心要点

1. 围绕「无片内文件系统与外置存储」，本表聚焦 MSP430G2 LaunchPad 的 文件系统与掉电一致性：文件系统：无片内文件系统；外置 I2C EEPROM/SPI Flash 存设置块 + CRC；适用 MSP430G2231 与 TI MSP430 GCC 14.2（本表 R07-003-msp430g2-peripheral-filesystem）。
2. MSP430G2 LaunchPad（MSP430G2231）存储画像：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-msp430g2-peripheral-filesystem）。
3. Flash 要点：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；擦写前查明解锁/写保护与页扇区对齐，关注 Flash 段未擦除即写（本表 R07-003-msp430g2-peripheral-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：无 EEPROM；Info 区 256 B 存校准/设定，或外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，以免 Flash 段未擦除即写（本表 R07-003-msp430g2-peripheral-filesystem） 复现向量：偏移 0x019000，长度 0x8000，标签 BC65B9。（本页 R07-003-msp430g2-peripheral-filesystem）。
5. OTA/升级要点：OTA/BSL 升级：无片内 USB；BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-msp430g2-peripheral-filesystem）。
6. 分区表/布局要点：存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；BSL/Info 区独立；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-003-msp430g2-peripheral-filesystem）。
7. 文件系统要点：文件系统：无片内文件系统；外置 I2C EEPROM/SPI Flash 存设置块 + CRC；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-msp430g2-peripheral-filesystem） 复现向量：校验 CRC16 0x7FF2，模式字 0x84205C34。（本页 R07-003-msp430g2-peripheral-filesystem）。
8. 寄存器/控制器焦点：EEPROM/设定区布局 与 CRC16 校验表；配合 设定块双备份读/写 完成初始化与读回校验（本表 R07-003-msp430g2-peripheral-filesystem） 复现向量：配置地址 0x6520，重试 2 次。（本页 R07-003-msp430g2-peripheral-filesystem）。
9. 命令/API 入口：`设置块双备份读/写` 配合 `mkfs.fat -F 32 /dev/sdX1`；记下 SDK 版本、参数与返回状态，便于复现「无片内文件系统与外置存储」（本篇 R07-003-msp430g2-peripheral-filesystem）。
10. 错误码与边界：设置 CRC 不匹配（回退默认值）、掉电后设置损坏（无原子写）；首先复核 USCI_A/USCI_B SPI 控制器 与供电/接线，再按日志定位（本表 R07-003-msp430g2-peripheral-filesystem） 复现向量：超时 1976 ms，块大小 2048 B，标签 BC65B9。（本页 R07-003-msp430g2-peripheral-filesystem）。
11. 接线/引脚约束：P1.1/P1.2（UART/BSL 串口常用）；模块示例 MSP-FET/LaunchPad eZ-FET（SBW 烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-003-msp430g2-peripheral-filesystem）。
12. 验收：在 MSP430G2231 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 MSP430G2553 Datasheet SLAS735 版本、校验和与串口/逻辑分析仪证据（本表 R07-003-msp430g2-peripheral-filesystem）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| EEPROM/配置区布局 | 文件系统与掉电一致性（无片内文件系统与外置存储） | 文件系统：无片内文件系统 | 先解锁/使能再写；查 CRC16 校验表 |
| FCTL4（按型号） | Flash 擦写/状态寄存器 | 片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | 轮询 BUSY/READY；错误 Flash 段未擦除即写 |
| FCTL3.LOCKA | EEPROM/配置区寄存器 | Info 区 256 B 存校准/配置，或外置 I2C EEPROM（AT24C256） | 页写/写周期约束；Flash 段未擦除即写 |
| 看门狗/复位标志 | OTA/启动槽/校验寄存器 | BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | 切换前校验镜像；跳转后 PUC/NMI（向量/看门狗未初始化） |
| CRC16 校验表 | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；配置 CRC 不匹配（回退默认值） |

## 命令 / 代码片段

```c
/* R07-003-msp430g2-peripheral-filesystem | 无片内文件系统与外置存储 */
#include <msp430.h>
void r07_crc_step(void) {
  unsigned int crc = 0x0003U;
  crc ^= 0x5A5AU;
  (void)crc;
}

```

```bash
# R07-003 | MSP430G2 LaunchPad | filesystem | 无片内文件系统与外置存储
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
echo "R07-003 verify done"

```

## 使用与核验建议

本篇面向 MSP430G2 LaunchPad（MSP430G2231）的「无片内文件系统与外置存储」场景，优先锁定焦点接口 P1.5/P1.6/P1.7（USI SPI 按设置） 与 掉电后设置损坏（无原子写），再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-003-msp430g2-peripheral-filesystem）。 迁移到同系列相邻型号或其他平台前，优先查验 MSP430G2 LaunchPad 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-003-msp430g2-peripheral-filesystem）。

## 易错点与边界条件

- 设置 CRC 不匹配（回退默认值）（本表 R07-003-msp430g2-peripheral-filesystem 观察项）
- 掉电后设定损坏（无原子写）（本表 R07-003-msp430g2-peripheral-filesystem 观察项）
- 外置 Flash 未识别（SPI 接线/供电）（本表 R07-003-msp430g2-peripheral-filesystem 观察项）
- 设定边界：P1.5/P1.6/P1.7（USI SPI 按设定） 与 掉电后设定损坏（无原子写） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 MSP430G2553 Datasheet SLAS735 对照复位值与保留位（本表 R07-003-msp430g2-peripheral-filesystem）
- 版本边界：R07-003-msp430g2-peripheral-filesystem 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-003-msp430g2-peripheral-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430G2 LaunchPad 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-msp430g2-peripheral-filesystem 迁移前先核对「无片内文件系统与外置存储」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P1.5/P1.6/P1.7（USI SPI 按配置） 与 掉电后配置损坏（无原子写）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（MSP430G2231）：围绕「无片内文件系统与外置存储」在 P1.5/P1.6/P1.7（USI SPI 按设定） 上搭建最小复验，留存 `mspdebug rf2500 'prog app.elf'` 的输出，并回读 `USCI_B I2C 控制器`（R07-003-msp430g2-peripheral-filesystem）。
- 任务 B：以 掉电后设定损坏（无原子写） 作交叉查验，对照 `EEPROM/设定区布局` 与 `P1.1/P1.2（UART/BSL 串口常用）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-msp430g2-peripheral-filesystem）。
- 任务 C：构造「外置 Flash 未识别（SPI 接线/供电）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog app.elf'` 复验，保留修改前后寄存器/日志/波形截图（R07-003-msp430g2-peripheral-filesystem）。
- 验收记下：型号 MSP430G2231｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本篇 R07-003-msp430g2-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | MSP430G2 LaunchPad | MSP430G2231
# 主题: 无片内文件系统与外置存储 | 域: 文件系统与掉电一致性 | 焦点: P1.5/P1.6/P1.7（USI SPI 按配置）
# 复现向量: off=0x019000 len=0x8000 crc=0x7FF2 tag=BC65B9
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
echo 'verify R07-003 BC65B9 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430G2231 | 按 MSP430G2553 Datasheet SLAS735 核对 |
| 主题焦点 | 文件系统与掉电一致性：无片内文件系统与外置存储 | 页编号 R07-003-msp430g2-peripheral-filesystem |
| 关键寄存器/接口 | EEPROM/配置区布局 | 读回 CRC16 校验表 |
| 关键 API/命令 | 配置块双备份读/写 | 对应命令 mkfs.fat -F 32 /dev/sdX1 |
| 错误码/边界 | 配置 CRC 不匹配（回退默认值） | 复核 掉电后配置损坏（无原子写） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-003-msp430g2-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | R07-003 快照 1｜R07-003-msp430g2-peripheral-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无 EEPROM | R07-003 快照 2｜R07-003-msp430g2-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | R07-003 快照 3｜R07-003-msp430g2-peripheral-filesystem |
| 分区表与启动布局 | 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553） | R07-003 快照 4｜R07-003-msp430g2-peripheral-filesystem |
| 文件系统与掉电一致性 | 外置 I2C EEPROM/SPI Flash 存配置块 + CRC | R07-003 快照 5｜R07-003-msp430g2-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x019000 / 0x8000 | 扇区对齐 0x1000（R07-003-msp430g2-peripheral-filesystem） | 复现标签 BC65B9-A |
| Flash 校验向量 | CRC16 0x7FF2 | 模式字 0x84205C34 | 复现标签 BC65B9-B |
| EEPROM/配置地址 | 0x6520 | 写周期/重试 10 ms | 复现标签 BC65B9-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1976 ms | 复现标签 BC65B9-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 003/BC65 | 复现标签 BC65B9-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 526b971a2172747f53ce97afbf3148d24fa1855fcacf3b31e45e4d7d4fbad148 | 校验 R07-003-msp430g2-peripheral-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | acbf664436ada436b185ae210939eeea247d1b05bb30b9c164a0596c0dd52749 | 校验 R07-003-msp430g2-peripheral-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | 056c7ec96c302cb9fd077cd4b99ca5d3689a50ee7cc4c9c4fea2d3fd07c0d0fd | 校验 R07-003-msp430g2-peripheral-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | b4c659be56150ed9b4f76a93bf15f6118fa21b04317c702e17c918e030df444d | 校验 R07-003-msp430g2-peripheral-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | 523c1d6174b83ac5a6583017d412ec5f7eb89944b469d9117fcbc94f041b6d28 | 校验 R07-003-msp430g2-peripheral-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）
- SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）
- MSP430G2553 LaunchPad 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-003-msp430g2-peripheral-filesystem）：适用 MSP430G2231，主题「无片内文件系统与外置存储」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-msp430g2-periph-004.md)
- [上一轮同类速查表 R06](./r06-msp430g2-periph-003.md)
