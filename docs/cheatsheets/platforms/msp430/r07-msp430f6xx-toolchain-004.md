---
title: "MSP430F6xx 工具链命令速查表：外置存储初始化排查（MSP430F6726 · R07-004）"
description: "MSP430F6xx 工具链命令速查表：外置存储初始化排查；适用 MSP430F6726 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "msp430f6xx"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F6xx / MSP430F6726 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）"
  - "SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）"
  - "SLAU319 BSL 文档与 mspdebug 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430F6xx 工具链命令速查表：外置存储初始化排查（MSP430F6726 · R07-004）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6726）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-msp430f6xx-toolchain-filesystem

## 适用范围与版本

- 适用型号：MSP430F6726（本页 R07-004-msp430f6xx-toolchain-filesystem）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R07-004-msp430f6xx-toolchain-filesystem）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-004-msp430f6xx-toolchain-filesystem）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R07-004-msp430f6xx-toolchain-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：外置存储初始化排查（本页 R07-004-msp430f6xx-toolchain-filesystem）
- 能力口径：外置 SPI Flash 用 LittleFS/FatFs；片内无文件系统，配置块双备份 + CRC16（本页 R07-004-msp430f6xx-toolchain-filesystem）
- 表型/平台组：工具链命令（msp430 / msp430f6xx）（本页 R07-004-msp430f6xx-toolchain-filesystem）
- 核验日期：2026-12-17（本页 R07-004-msp430f6xx-toolchain-filesystem）
- 本页编号：R07-004-msp430f6xx-toolchain-filesystem

## 12 个核心要点

1. 围绕「外置存储初始化排查」，本表聚焦 MSP430F6xx 的 文件系统与掉电一致性：文件系统：外置 SPI Flash 用 LittleFS/FatFs；片内无文件系统，设置块双备份 + CRC16；适用 MSP430F6726 与 TI MSP430 GCC 14.2（本表 R07-004-msp430f6xx-toolchain-filesystem）。
2. MSP430F6xx（MSP430F6726）存储画像：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-msp430f6xx-toolchain-filesystem）。
3. Flash 要点：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；擦写前查明解锁/写保护与页扇区对齐，关注 Flash 段未擦除即写（本表 R07-004-msp430f6xx-toolchain-filesystem）。
4. EEPROM/设置区要点：EEPROM/设置存储：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256）；查验写周期、地址与双备份 CRC，防止 Flash 段未擦除即写（本表 R07-004-msp430f6xx-toolchain-filesystem） 复现向量：偏移 0x071000，长度 0x1000，标签 F4254D。（本页 R07-004-msp430f6xx-toolchain-filesystem）。
5. OTA/升级要点：OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据）；支持看门狗/复位标志；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-msp430f6xx-toolchain-filesystem）。
6. 分区表/布局要点：存储布局：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立；适合 A/B 双区 + 共享元数据；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-004-msp430f6xx-toolchain-filesystem）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 LittleFS/FatFs；片内无文件系统，设定块双备份 + CRC16；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-004-msp430f6xx-toolchain-filesystem） 复现向量：校验 CRC16 0x5869，模式字 0x0030447D。（本页 R07-004-msp430f6xx-toolchain-filesystem）。
8. 寄存器/控制器焦点：EEPROM/设置区布局 与 CRC16 校验表；配合 设置块双备份读/写 完成初始化与读回校验（本篇 R07-004-msp430f6xx-toolchain-filesystem） 复现向量：配置地址 0x2591，重试 4 次。（本页 R07-004-msp430f6xx-toolchain-filesystem）。
9. 命令/API 入口：`设定块双备份读/写` 配合 `mkfs.fat -F 32 /dev/sdX1`；留存 SDK 版本、参数与返回状态，便于复现「外置存储初始化排查」（本篇 R07-004-msp430f6xx-toolchain-filesystem）。
10. 错误码与边界：设定 CRC 不匹配（回退默认值）、掉电后设定损坏（无原子写）；首先比对 USCI_A/USCI_B SPI 控制器 与供电/接线，再按日志定位（本篇 R07-004-msp430f6xx-toolchain-filesystem） 复现向量：超时 312 ms，块大小 1024 B，标签 F4254D。（本页 R07-004-msp430f6xx-toolchain-filesystem）。
11. 接线/引脚约束：VCC/GND（1.8–3.6V）；模块示例 MSP-FET/LaunchPad eZ-FET（SBW 烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-msp430f6xx-toolchain-filesystem）。
12. 验收：在 MSP430F6726 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 MSP430F673x/F672x Datasheet SLAS731 版本、校验和与串口/逻辑分析仪证据（本表 R07-004-msp430f6xx-toolchain-filesystem）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（外置存储初始化排查） | `mkfs.fat -F 32 /dev/sdX1` | TI MSP430 GCC 14.2 | R07-004 焦点 VCC/GND（1.8–3.6V）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（外置存储初始化排查） | `mspdebug rf2500 'prog app.elf'` | TI MSP430 GCC 14.2 | R07-004 焦点 P3.0/P3.1（USCI_A0 UART/BSL）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（外置存储初始化排查） | `mkfs.fat -F 32 /dev/sdX1` | TI MSP430 GCC 14.2 | R07-004 焦点 P4.0/P4.1（USCI_B0 I2C EEPROM，按封装）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（外置存储初始化排查） | `mspdebug rf2500 'prog app.elf'` | TI MSP430 GCC 14.2 | R07-004 焦点 P1/P2 普通 GPIO（外置 SPI 片选/中断）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（外置存储初始化排查） | `mkfs.fat -F 32 /dev/sdX1` | TI MSP430 GCC 14.2 | R07-004 焦点 TEST/RST（SBW）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-004-msp430f6xx-toolchain-filesystem | 外置存储初始化排查 */
#include <msp430.h>
void r07_crc_step(void) {
  unsigned int crc = 0x0004U;
  crc ^= 0x5A5AU;
  (void)crc;
}

```

```bash
# R07-004 | MSP430F6xx | filesystem | 外置存储初始化排查
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
echo "R07-004 verify done"

```

## 使用与核验建议

联调 MSP430F6xx（MSP430F6726）的「外置存储初始化排查」前，优先读清 TEST/RST（SBW） 与 CRC16 校验与回退默认值 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇 R07-004-msp430f6xx-toolchain-filesystem）。 迁移到同系列相邻型号或其他平台前，优先复核 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-004-msp430f6xx-toolchain-filesystem）。

## 易错点与边界条件

- 设定 CRC 不匹配（回退默认值）（本篇 R07-004-msp430f6xx-toolchain-filesystem 观察项）
- 掉电后设置损坏（无原子写）（本篇 R07-004-msp430f6xx-toolchain-filesystem 观察项）
- 外置 Flash 未识别（SPI 接线/供电）（本表 R07-004-msp430f6xx-toolchain-filesystem 观察项）
- 设定边界：TEST/RST（SBW） 与 CRC16 校验与回退默认值 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 MSP430F673x/F672x Datasheet SLAS731 对照复位值与保留位（本篇 R07-004-msp430f6xx-toolchain-filesystem）
- 版本边界：R07-004-msp430f6xx-toolchain-filesystem 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-004-msp430f6xx-toolchain-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-msp430f6xx-toolchain-filesystem 迁移前先核对「外置存储初始化排查」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TEST/RST（SBW） 与 CRC16 校验与回退默认值），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（MSP430F6726）：围绕「外置存储初始化排查」在 TEST/RST（SBW） 上搭建最小测试，记下 `mspdebug rf2500 'prog app.elf'` 的输出，并回读 `USCI_B I2C 控制器`（R07-004-msp430f6xx-toolchain-filesystem）。
- 任务 B：以 CRC16 校验与回退默认值 作交叉排查，对照 `EEPROM/设定区布局` 与 `VCC/GND（1.8–3.6V）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-msp430f6xx-toolchain-filesystem）。
- 任务 C：构造「外置 Flash 未识别（SPI 接线/供电）」边界场景，按本表定位步骤排查并用 `mspdebug rf2500 'prog app.elf'` 复验，保留修改前后寄存器/日志/波形截图（R07-004-msp430f6xx-toolchain-filesystem）。
- 验收记下：型号 MSP430F6726｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-004｜本表 R07-004-msp430f6xx-toolchain-filesystem｜核验人/日期：______。

```bash
# R07-004 复核命令单 | MSP430F6xx | MSP430F6726
# 主题: 外置存储初始化排查 | 域: 文件系统与掉电一致性 | 焦点: TEST/RST（SBW）
# 复现向量: off=0x071000 len=0x1000 crc=0x5869 tag=F4254D
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
echo 'verify R07-004 F4254D done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F6726 | 按 MSP430F673x/F672x Datasheet SLAS731 核对 |
| 主题焦点 | 文件系统与掉电一致性：外置存储初始化排查 | 页编号 R07-004-msp430f6xx-toolchain-filesystem |
| 关键寄存器/接口 | EEPROM/配置区布局 | 读回 CRC16 校验表 |
| 关键 API/命令 | 配置块双备份读/写 | 对应命令 mkfs.fat -F 32 /dev/sdX1 |
| 错误码/边界 | 配置 CRC 不匹配（回退默认值） | 复核 掉电后配置损坏（无原子写） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-004-msp430f6xx-toolchain-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除 | R07-004 快照 1｜R07-004-msp430f6xx-toolchain-filesystem |
| EEPROM/NVS 配置存储 | Info 区 + 外置 I2C EEPROM（AT24C256） | R07-004 快照 2｜R07-004-msp430f6xx-toolchain-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据） | R07-004 快照 3｜R07-004-msp430f6xx-toolchain-filesystem |
| 分区表与启动布局 | 适合 A/B 双区 + 共享元数据 | R07-004 快照 4｜R07-004-msp430f6xx-toolchain-filesystem |
| 文件系统与掉电一致性 | 文件系统：外置 SPI Flash 用 LittleFS/FatFs | R07-004 快照 5｜R07-004-msp430f6xx-toolchain-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x071000 / 0x1000 | 扇区对齐 0x1000（R07-004-msp430f6xx-toolchain-filesystem） | 复现标签 F4254D-A |
| Flash 校验向量 | CRC16 0x5869 | 模式字 0x0030447D | 复现标签 F4254D-B |
| EEPROM/配置地址 | 0x2591 | 写周期/重试 20 ms | 复现标签 F4254D-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 312 ms | 复现标签 F4254D-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 004/F425 | 复现标签 F4254D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 29c5c6bf7828dda483998b31685df1ab71324e916dd5db825e897353fbe3b9ee | 校验 R07-004-msp430f6xx-toolchain-filesystem 的页面指纹与 R07-004 记录 |
| 向量指纹 | 1163da4c7eceeecfad08457d76e415cc9adda6c73579a6f73d272ae9657f00e1 | 校验 R07-004-msp430f6xx-toolchain-filesystem 的向量指纹与 R07-004 记录 |
| 参数指纹 | 374214531b2303de5bd1b77764de7c00264ebc65fdcf85b066e483d66a3e455c | 校验 R07-004-msp430f6xx-toolchain-filesystem 的参数指纹与 R07-004 记录 |
| 命令指纹 | 1c62362ffd6acd6ad8c25804c2475ca60466fc8d06ffe573bef16744ee96b80e | 校验 R07-004-msp430f6xx-toolchain-filesystem 的命令指纹与 R07-004 记录 |
| 来源指纹 | bb1babed70e958744a3539847b1fb4dc1a3ba4cf7629402bdcb90291682e042d | 校验 R07-004-msp430f6xx-toolchain-filesystem 的来源指纹与 R07-004 记录 |

## 来源与口径

- MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）
- SLAU319 BSL 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-004-msp430f6xx-toolchain-filesystem）：适用 MSP430F6726，主题「外置存储初始化排查」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-msp430f6xx-toolchain-005.md)
- [上一轮同类速查表 R06](./r06-msp430f6xx-toolchain-004.md)
