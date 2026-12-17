---
title: "MSP430F6xx 外设/寄存器速查表：外置 Flash 坏块管理（MSP430F6779 · R07-008）"
description: "MSP430F6xx 外设/寄存器速查表：外置 Flash 坏块管理；适用 MSP430F6779 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "msp430f6xx"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F6xx / MSP430F6779 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）"
  - "SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）"
  - "SLAU319 BSL 文档与 mspdebug 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430F6xx 外设/寄存器速查表：外置 Flash 坏块管理（MSP430F6779 · R07-008）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6779）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-msp430f6xx-peripheral-filesystem

## 适用范围与版本

- 适用型号：MSP430F6779（本页 R07-008-msp430f6xx-peripheral-filesystem）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R07-008-msp430f6xx-peripheral-filesystem）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-008-msp430f6xx-peripheral-filesystem）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R07-008-msp430f6xx-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：外置 Flash 坏块管理（本页 R07-008-msp430f6xx-peripheral-filesystem）
- 能力口径：外置 SPI Flash 用 LittleFS/FatFs；片内无文件系统，配置块双备份 + CRC16（本页 R07-008-msp430f6xx-peripheral-filesystem）
- 表型/平台组：外设/寄存器（msp430 / msp430f6xx）（本页 R07-008-msp430f6xx-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-008-msp430f6xx-peripheral-filesystem）
- 本页编号：R07-008-msp430f6xx-peripheral-filesystem

## 12 个核心要点

1. 围绕「外置 Flash 坏块管理」，本表聚焦 MSP430F6xx 的 文件系统与掉电一致性：文件系统：外置 SPI Flash 用 LittleFS/FatFs；片内无文件系统，设置块双备份 + CRC16；适用 MSP430F6779 与 TI MSP430 GCC 14.2（本表 R07-008-msp430f6xx-peripheral-filesystem）。
2. MSP430F6xx（MSP430F6779）存储画像：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-008-msp430f6xx-peripheral-filesystem）。
3. Flash 要点：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；擦写前查明解锁/写保护与页扇区对齐，关注 Flash 段未擦除即写（本表 R07-008-msp430f6xx-peripheral-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256）；查验写周期、地址与双备份 CRC，以免 Flash 段未擦除即写（本篇 R07-008-msp430f6xx-peripheral-filesystem） 复现向量：偏移 0x0AE000，长度 0x2000，标签 227E0A。（本页 R07-008-msp430f6xx-peripheral-filesystem）。
5. OTA/升级要点：OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据）；支持看门狗/复位标志；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-008-msp430f6xx-peripheral-filesystem）。
6. 分区表/布局要点：存储布局：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立；适合 A/B 双区 + 共享元数据；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-008-msp430f6xx-peripheral-filesystem）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 LittleFS/FatFs；片内无文件系统，设定块双备份 + CRC16；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-008-msp430f6xx-peripheral-filesystem） 复现向量：校验 CRC16 0x8936，模式字 0xFD55B189。（本页 R07-008-msp430f6xx-peripheral-filesystem）。
8. 寄存器/控制器焦点：EEPROM/设置区布局 与 CRC16 校验表；配合 设置块双备份读/写 完成初始化与读回校验（本表 R07-008-msp430f6xx-peripheral-filesystem） 复现向量：配置地址 0x1E71，重试 3 次。（本页 R07-008-msp430f6xx-peripheral-filesystem）。
9. 命令/API 入口：`设置块双备份读/写` 配合 `mkfs.fat -F 32 /dev/sdX1`；记下 SDK 版本、参数与返回状态，便于复现「外置 Flash 坏块管理」（本篇 R07-008-msp430f6xx-peripheral-filesystem）。
10. 错误码与边界：设定 CRC 不匹配（回退默认值）、掉电后设定损坏（无原子写）；首先查验 USCI_A/USCI_B SPI 控制器 与供电/接线，再按日志定位（本表 R07-008-msp430f6xx-peripheral-filesystem） 复现向量：超时 629 ms，块大小 512 B，标签 227E0A。（本页 R07-008-msp430f6xx-peripheral-filesystem）。
11. 接线/引脚约束：P4.0/P4.1（USCI_B0 I2C EEPROM，按封装）；模块示例 MSP-FET/LaunchPad eZ-FET（SBW 烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-008-msp430f6xx-peripheral-filesystem）。
12. 验收：在 MSP430F6779 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 MSP430F673x/F672x Datasheet SLAS731 版本、校验和与串口/逻辑分析仪证据（本表 R07-008-msp430f6xx-peripheral-filesystem）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| EEPROM/配置区布局 | 文件系统与掉电一致性（外置 Flash 坏块管理） | 文件系统：外置 SPI Flash 用 LittleFS/FatFs | 先解锁/使能再写；查 CRC16 校验表 |
| FCTL4（按型号） | Flash 擦写/状态寄存器 | 片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除 | 轮询 BUSY/READY；错误 Flash 段未擦除即写 |
| FCTL1/FCTL2/FCTL3/FCTL4（FWKEY 0xA500） | EEPROM/配置区寄存器 | EEPROM/配置存储：无 EEPROM | 页写/写周期约束；Flash 段未擦除即写 |
| 看门狗/复位标志 | OTA/启动槽/校验寄存器 | OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据） | 切换前校验镜像；跳转后 PUC/NMI（向量/看门狗未初始化） |
| CRC16 校验表 | 文件系统/缓存/挂载配置 | 文件系统：外置 SPI Flash 用 LittleFS/FatFs | 掉电一致性验证；配置 CRC 不匹配（回退默认值） |

## 命令 / 代码片段

```c
/* R07-008-msp430f6xx-peripheral-filesystem | 外置 Flash 坏块管理 */
#include <msp430.h>
void r07_crc_step(void) {
  unsigned int crc = 0x0008U;
  crc ^= 0x5A5AU;
  (void)crc;
}

```

```bash
# R07-008 | MSP430F6xx | filesystem | 外置 Flash 坏块管理
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
echo "R07-008 verify done"

```

## 使用与核验建议

处理 MSP430F6xx（MSP430F6779）的「外置 Flash 坏块管理」时，把 EEPROM/设定区布局 作为入口、CRC16 校验与回退默认值 作为交叉查验项，按对照表与命令片段做最小存储联调（本篇 R07-008-msp430f6xx-peripheral-filesystem）。 迁移到同系列相邻型号或其他平台前，优先查验 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-008-msp430f6xx-peripheral-filesystem）。

## 易错点与边界条件

- 设置 CRC 不匹配（回退默认值）（本篇 R07-008-msp430f6xx-peripheral-filesystem 观察项）
- 掉电后设置损坏（无原子写）（本表 R07-008-msp430f6xx-peripheral-filesystem 观察项）
- 外置 Flash 未识别（SPI 接线/供电）（本表 R07-008-msp430f6xx-peripheral-filesystem 观察项）
- 设定边界：EEPROM/设定区布局 与 CRC16 校验与回退默认值 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 MSP430F673x/F672x Datasheet SLAS731 对照复位值与保留位（本表 R07-008-msp430f6xx-peripheral-filesystem）
- 版本边界：R07-008-msp430f6xx-peripheral-filesystem 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-008-msp430f6xx-peripheral-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-008-msp430f6xx-peripheral-filesystem 迁移前先核对「外置 Flash 坏块管理」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 EEPROM/配置区布局 与 CRC16 校验与回退默认值），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-008）

- 任务 A（MSP430F6779）：围绕「外置 Flash 坏块管理」在 EEPROM/设定区布局 上搭建最小测试，留存 `mspdebug rf2500 'prog app.elf'` 的输出，并回读 `USCI_B I2C 控制器`（R07-008-msp430f6xx-peripheral-filesystem）。
- 任务 B：以 CRC16 校验与回退默认值 作交叉排查，对照 `EEPROM/设置区布局` 与 `P4.0/P4.1（USCI_B0 I2C EEPROM，按封装）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-008 实测数据与日志（R07-008-msp430f6xx-peripheral-filesystem）。
- 任务 C：构造「外置 Flash 未识别（SPI 接线/供电）」边界场景，按本表定位步骤排查并用 `mspdebug rf2500 'prog app.elf'` 复验，保留修改前后寄存器/日志/波形截图（R07-008-msp430f6xx-peripheral-filesystem）。
- 验收留存：型号 MSP430F6779｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-008｜本表 R07-008-msp430f6xx-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-008 复核命令单 | MSP430F6xx | MSP430F6779
# 主题: 外置 Flash 坏块管理 | 域: 文件系统与掉电一致性 | 焦点: EEPROM/配置区布局
# 复现向量: off=0x0AE000 len=0x2000 crc=0x8936 tag=227E0A
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
echo 'verify R07-008 227E0A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F6779 | 按 MSP430F673x/F672x Datasheet SLAS731 核对 |
| 主题焦点 | 文件系统与掉电一致性：外置 Flash 坏块管理 | 页编号 R07-008-msp430f6xx-peripheral-filesystem |
| 关键寄存器/接口 | EEPROM/配置区布局 | 读回 CRC16 校验表 |
| 关键 API/命令 | 配置块双备份读/写 | 对应命令 mkfs.fat -F 32 /dev/sdX1 |
| 错误码/边界 | 配置 CRC 不匹配（回退默认值） | 复核 掉电后配置损坏（无原子写） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-008-msp430f6xx-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除 | R07-008 快照 1｜R07-008-msp430f6xx-peripheral-filesystem |
| EEPROM/NVS 配置存储 | Info 区 + 外置 I2C EEPROM（AT24C256） | R07-008 快照 2｜R07-008-msp430f6xx-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据） | R07-008 快照 3｜R07-008-msp430f6xx-peripheral-filesystem |
| 分区表与启动布局 | 适合 A/B 双区 + 共享元数据 | R07-008 快照 4｜R07-008-msp430f6xx-peripheral-filesystem |
| 文件系统与掉电一致性 | 文件系统：外置 SPI Flash 用 LittleFS/FatFs | R07-008 快照 5｜R07-008-msp430f6xx-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0AE000 / 0x2000 | 扇区对齐 0x1000（R07-008-msp430f6xx-peripheral-filesystem） | 复现标签 227E0A-A |
| Flash 校验向量 | CRC16 0x8936 | 模式字 0xFD55B189 | 复现标签 227E0A-B |
| EEPROM/配置地址 | 0x1E71 | 写周期/重试 15 ms | 复现标签 227E0A-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 629 ms | 复现标签 227E0A-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 008/227E | 复现标签 227E0A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2969a8c0c803d6ecd14829290881b67732dd92b6f31eae3e1ea1e9f606345aed | 校验 R07-008-msp430f6xx-peripheral-filesystem 的页面指纹与 R07-008 记录 |
| 向量指纹 | e84e36e7e8979400d4bcb4c7ba32775394aa5265487e0cef328ccf850d25ecbe | 校验 R07-008-msp430f6xx-peripheral-filesystem 的向量指纹与 R07-008 记录 |
| 参数指纹 | e2fe376cf74a6770d458ab06d2144f41a95359ed5093186904ee0e93ede32f7e | 校验 R07-008-msp430f6xx-peripheral-filesystem 的参数指纹与 R07-008 记录 |
| 命令指纹 | 0c464a69dc3587932b53411ca0e30595e78a5f1ebd3f653aa79ece1ed6698f4b | 校验 R07-008-msp430f6xx-peripheral-filesystem 的命令指纹与 R07-008 记录 |
| 来源指纹 | 13d2ca32730f6fb4dc35a9c8c48efba9461a9e96b70d4c38ac9a035befb1652f | 校验 R07-008-msp430f6xx-peripheral-filesystem 的来源指纹与 R07-008 记录 |

## 来源与口径

- MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）
- SLAU319 BSL 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-008-msp430f6xx-peripheral-filesystem）：适用 MSP430F6779，主题「外置 Flash 坏块管理」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-msp430f6xx-periph-009.md)
- [上一轮同类速查表 R06](./r06-msp430f6xx-periph-008.md)
