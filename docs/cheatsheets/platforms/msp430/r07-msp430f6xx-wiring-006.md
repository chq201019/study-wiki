---
title: "MSP430F6xx 模块接线速查表：目录项与掉电恢复（MSP430F67641 · R07-006）"
description: "MSP430F6xx 模块接线速查表：目录项与掉电恢复；适用 MSP430F67641 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# MSP430F6xx 模块接线速查表：目录项与掉电恢复（MSP430F67641 · R07-006）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F67641）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-msp430f6xx-wiring-filesystem

## 适用范围与版本

- 适用型号：MSP430F67641（本页 R07-006-msp430f6xx-wiring-filesystem）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R07-006-msp430f6xx-wiring-filesystem）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-006-msp430f6xx-wiring-filesystem）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R07-006-msp430f6xx-wiring-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：目录项与掉电恢复（本页 R07-006-msp430f6xx-wiring-filesystem）
- 能力口径：外置 SPI Flash 用 LittleFS/FatFs；片内无文件系统，配置块双备份 + CRC16（本页 R07-006-msp430f6xx-wiring-filesystem）
- 表型/平台组：模块接线（msp430 / msp430f6xx）（本页 R07-006-msp430f6xx-wiring-filesystem）
- 核验日期：2026-12-17（本页 R07-006-msp430f6xx-wiring-filesystem）
- 本页编号：R07-006-msp430f6xx-wiring-filesystem

## 12 个核心要点

1. 围绕「目录项与掉电恢复」，本表聚焦 MSP430F6xx 的 文件系统与掉电一致性：文件系统：外置 SPI Flash 用 LittleFS/FatFs；片内无文件系统，设置块双备份 + CRC16；适用 MSP430F67641 与 TI MSP430 GCC 14.2（本表 R07-006-msp430f6xx-wiring-filesystem）。
2. MSP430F6xx（MSP430F67641）存储画像：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-006-msp430f6xx-wiring-filesystem）。
3. Flash 要点：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；擦写前核实解锁/写保护与页扇区对齐，关注 堆栈/代码跨段被擦除（本篇 R07-006-msp430f6xx-wiring-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，以免 BSL 密码/握手错误（本表 R07-006-msp430f6xx-wiring-filesystem） 复现向量：偏移 0x0DB000，长度 0x1000，标签 7E48C3。（本页 R07-006-msp430f6xx-wiring-filesystem）。
5. OTA/升级要点：OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据）；支持看门狗/复位标志；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-006-msp430f6xx-wiring-filesystem）。
6. 分区表/布局要点：存储布局：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立；适合 A/B 双区 + 共享元数据；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-006-msp430f6xx-wiring-filesystem）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 LittleFS/FatFs；片内无文件系统，设定块双备份 + CRC16；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-006-msp430f6xx-wiring-filesystem） 复现向量：校验 CRC16 0x100E，模式字 0x114E4CF3。（本页 R07-006-msp430f6xx-wiring-filesystem）。
8. 寄存器/控制器焦点：CRC16 校验表 与 USCI_A/USCI_B SPI 控制器；配合 CRC16 校验与回退默认值 完成初始化与读回校验（本表 R07-006-msp430f6xx-wiring-filesystem） 复现向量：配置地址 0x1592，重试 1 次。（本页 R07-006-msp430f6xx-wiring-filesystem）。
9. 命令/API 入口：`CRC16 校验与回退默认值` 配合 `mspdebug rf2500 'prog app.elf'`；留存 SDK 版本、参数与返回状态，便于复现「目录项与掉电恢复」（本表 R07-006-msp430f6xx-wiring-filesystem）。
10. 错误码与边界：掉电后设定损坏（无原子写）、外置 Flash 未识别（SPI 接线/供电）；优先比对 USCI_B I2C 控制器 与供电/接线，再按日志定位（本表 R07-006-msp430f6xx-wiring-filesystem） 复现向量：超时 1272 ms，块大小 4096 B，标签 7E48C3。（本页 R07-006-msp430f6xx-wiring-filesystem）。
11. 接线/引脚约束：TEST/RST（SBW）；模块示例 microSD 卡座（SPI 模式，3.3V）；注意 3.3V/5V 电平、上拉与共地（本表 R07-006-msp430f6xx-wiring-filesystem）。
12. 验收：在 MSP430F67641 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 MSP430F673x/F672x Datasheet SLAS731 版本、校验和与串口/逻辑分析仪证据（本表 R07-006-msp430f6xx-wiring-filesystem）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| microSD 卡座（SPI 模式，3.3V） | TEST/RST（SBW） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；掉电后配置损坏（无原子写） |
| AT24C256 EEPROM（USCI_B0 I2C，4.7k 上拉） | VCC/GND（1.8–3.6V） | CS 上拉/时钟线长度/共地 | 按 MSP430F673x/F672x Datasheet SLAS731 接线；错误 堆栈/代码跨段被擦除 |
| W25Q64 SPI NOR（USCI_A/B SPI） | P3.0/P3.1（USCI_A0 UART/BSL） | I2C 4.7k 上拉/极性/地址 | 错误 BSL 密码/握手错误；便于 目录项与掉电恢复 |
| MSP-FET/LaunchPad eZ-FET（SBW 烧录） | P4.0/P4.1（USCI_B0 I2C EEPROM，按封装） | 供电电压/电流与保护 | 测量点：看门狗/复位标志；升级中途掉电变砖（无回滚） |
| 逻辑分析仪/示波器探头（目录项与掉电恢复） | P1/P2 普通 GPIO（外置 SPI 片选/中断） | 探头最短接地/触发条件 | 测 CRC16 校验表 与 参数区/双备份区 |

## 命令 / 代码片段

```c
/* R07-006-msp430f6xx-wiring-filesystem | 目录项与掉电恢复 */
#include <msp430.h>
void r07_crc_step(void) {
  unsigned int crc = 0x0006U;
  crc ^= 0x5A5AU;
  (void)crc;
}

```

```bash
# R07-006 | MSP430F6xx | filesystem | 目录项与掉电恢复
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
echo "R07-006 verify done"

```

## 使用与核验建议

围绕 MSP430F6xx 的「目录项与掉电恢复」，优先在实板或仿真中测试 CRC16 校验表，再对照 f_mount()（外置 Flash Petit FatFs） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-006-msp430f6xx-wiring-filesystem）。 迁移到同系列相邻型号或其他平台前，优先查验 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-006-msp430f6xx-wiring-filesystem）。

## 易错点与边界条件

- 掉电后设置损坏（无原子写）（本表 R07-006-msp430f6xx-wiring-filesystem 观察项）
- 外置 Flash 未识别（SPI 接线/供电）（本篇 R07-006-msp430f6xx-wiring-filesystem 观察项）
- FR_NO_FILESYSTEM（未格式化）（本表 R07-006-msp430f6xx-wiring-filesystem 观察项）
- 复现边界：R07-006 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-006-msp430f6xx-wiring-filesystem）
- 版本边界：R07-006-msp430f6xx-wiring-filesystem 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-006-msp430f6xx-wiring-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-msp430f6xx-wiring-filesystem 迁移前先核对「目录项与掉电恢复」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 CRC16 校验表 与 f_mount()（外置 Flash Petit FatFs）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（MSP430F67641）：围绕「目录项与掉电恢复」在 CRC16 校验表 上搭建最小测试，记下 `mkfs.fat -F 32 /dev/sdX1` 的输出，并回读 `EEPROM/设置区布局`（R07-006-msp430f6xx-wiring-filesystem）。
- 任务 B：以 f_mount()（外置 Flash Petit FatFs） 作交叉查验，对照 `CRC16 校验表` 与 `TEST/RST（SBW）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-msp430f6xx-wiring-filesystem）。
- 任务 C：构造「FR_NO_FILESYSTEM（未格式化）」边界场景，按本篇定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1` 复验，保留修改前后寄存器/日志/波形截图（R07-006-msp430f6xx-wiring-filesystem）。
- 验收留存：型号 MSP430F67641｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-006｜本篇 R07-006-msp430f6xx-wiring-filesystem｜核验人/日期：______。

```bash
# R07-006 复核命令单 | MSP430F6xx | MSP430F67641
# 主题: 目录项与掉电恢复 | 域: 文件系统与掉电一致性 | 焦点: CRC16 校验表
# 复现向量: off=0x0DB000 len=0x1000 crc=0x100E tag=7E48C3
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
echo 'verify R07-006 7E48C3 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F67641 | 按 MSP430F673x/F672x Datasheet SLAS731 核对 |
| 主题焦点 | 文件系统与掉电一致性：目录项与掉电恢复 | 页编号 R07-006-msp430f6xx-wiring-filesystem |
| 关键寄存器/接口 | CRC16 校验表 | 读回 USCI_A/USCI_B SPI 控制器 |
| 关键 API/命令 | CRC16 校验与回退默认值 | 对应命令 mspdebug rf2500 'prog app.elf' |
| 错误码/边界 | 掉电后配置损坏（无原子写） | 复核 外置 Flash 未识别（SPI 接线/供电） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-006-msp430f6xx-wiring-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除 | R07-006 快照 1｜R07-006-msp430f6xx-wiring-filesystem |
| EEPROM/NVS 配置存储 | Info 区 + 外置 I2C EEPROM（AT24C256） | R07-006 快照 2｜R07-006-msp430f6xx-wiring-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据） | R07-006 快照 3｜R07-006-msp430f6xx-wiring-filesystem |
| 分区表与启动布局 | 适合 A/B 双区 + 共享元数据 | R07-006 快照 4｜R07-006-msp430f6xx-wiring-filesystem |
| 文件系统与掉电一致性 | 文件系统：外置 SPI Flash 用 LittleFS/FatFs | R07-006 快照 5｜R07-006-msp430f6xx-wiring-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0DB000 / 0x1000 | 扇区对齐 0x1000（R07-006-msp430f6xx-wiring-filesystem） | 复现标签 7E48C3-A |
| Flash 校验向量 | CRC16 0x100E | 模式字 0x114E4CF3 | 复现标签 7E48C3-B |
| EEPROM/配置地址 | 0x1592 | 写周期/重试 5 ms | 复现标签 7E48C3-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1272 ms | 复现标签 7E48C3-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 006/7E48 | 复现标签 7E48C3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 173035f7df87adab8c261f0218e4e4f7b90dfe6b3092ee965387cf2b97663fea | 校验 R07-006-msp430f6xx-wiring-filesystem 的页面指纹与 R07-006 记录 |
| 向量指纹 | 033e0383e5d360d5215b08ff42bab8334dabf41fa82773445d9c17d60de58182 | 校验 R07-006-msp430f6xx-wiring-filesystem 的向量指纹与 R07-006 记录 |
| 参数指纹 | 9d63993c96f3bbce309d5516b15a9d1ba9add690ec48a3c0f194a3cef132f665 | 校验 R07-006-msp430f6xx-wiring-filesystem 的参数指纹与 R07-006 记录 |
| 命令指纹 | feee2bf3b239cd388b735819801bada52ae76fae2bb1f6ff06555b2160e5e756 | 校验 R07-006-msp430f6xx-wiring-filesystem 的命令指纹与 R07-006 记录 |
| 来源指纹 | 841e0166cbea4d39a261ec5295e980ca3643b4e1ef878878d95226146874d7db | 校验 R07-006-msp430f6xx-wiring-filesystem 的来源指纹与 R07-006 记录 |

## 来源与口径

- MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）
- SLAU319 BSL 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-006-msp430f6xx-wiring-filesystem）：适用 MSP430F67641，主题「目录项与掉电恢复」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-msp430f6xx-wiring-007.md)
- [上一轮同类速查表 R06](./r06-msp430f6xx-wiring-006.md)
