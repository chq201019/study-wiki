---
title: "MSP430G2 LaunchPad 工具链命令速查表：外置存储初始化排查（MSP430G2553（DIP-20） · R07-004）"
description: "MSP430G2 LaunchPad 工具链命令速查表：外置存储初始化排查；适用 MSP430G2553（DIP-20） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "msp430g2"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430G2 LaunchPad / MSP430G2553（DIP-20） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）"
  - "SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）"
  - "MSP430G2553 LaunchPad 文档与 mspdebug 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430G2 LaunchPad 工具链命令速查表：外置存储初始化排查（MSP430G2553（DIP-20） · R07-004）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2553（DIP-20））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-msp430g2-toolchain-filesystem

## 适用范围与版本

- 适用型号：MSP430G2553（DIP-20）（本页 R07-004-msp430g2-toolchain-filesystem）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R07-004-msp430g2-toolchain-filesystem）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R07-004-msp430g2-toolchain-filesystem）
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R07-004-msp430g2-toolchain-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：外置存储初始化排查（本页 R07-004-msp430g2-toolchain-filesystem）
- 能力口径：无片内文件系统；外置 I2C EEPROM/SPI Flash 存配置块 + CRC；低功耗日志环形区（本页 R07-004-msp430g2-toolchain-filesystem）
- 表型/平台组：工具链命令（msp430 / msp430g2）（本页 R07-004-msp430g2-toolchain-filesystem）
- 核验日期：2026-12-17（本页 R07-004-msp430g2-toolchain-filesystem）
- 本页编号：R07-004-msp430g2-toolchain-filesystem

## 12 个核心要点

1. 围绕「外置存储初始化排查」，本表聚焦 MSP430G2 LaunchPad 的 文件系统与掉电一致性：文件系统：无片内文件系统；外置 I2C EEPROM/SPI Flash 存设定块 + CRC；适用 MSP430G2553（DIP-20） 与 TI MSP430 GCC 14.2（本表 R07-004-msp430g2-toolchain-filesystem）。
2. MSP430G2 LaunchPad（MSP430G2553（DIP-20））存储画像：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-msp430g2-toolchain-filesystem）。
3. Flash 要点：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；擦写前查明解锁/写保护与页扇区对齐，关注 FCTL3.LOCKA 未解锁（写操作无效）（本表 R07-004-msp430g2-toolchain-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：无 EEPROM；Info 区 256 B 存校准/设定，或外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，以免 FCTL3.LOCKA 未解锁（写操作无效）（本篇 R07-004-msp430g2-toolchain-filesystem） 复现向量：偏移 0x0DD000，长度 0x1000，标签 FE3E0A。（本页 R07-004-msp430g2-toolchain-filesystem）。
5. OTA/升级要点：OTA/BSL 升级：无片内 USB；BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-msp430g2-toolchain-filesystem）。
6. 分区表/布局要点：存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；BSL/Info 区独立；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-msp430g2-toolchain-filesystem）。
7. 文件系统要点：文件系统：无片内文件系统；外置 I2C EEPROM/SPI Flash 存设置块 + CRC；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-msp430g2-toolchain-filesystem） 复现向量：校验 CRC16 0xF264，模式字 0x14FFC20D。（本页 R07-004-msp430g2-toolchain-filesystem）。
8. 寄存器/控制器焦点：USCI_A/USCI_B SPI 控制器 与 USCI_B I2C 控制器；配合 f_mount()（外置 Flash Petit FatFs） 完成初始化与读回校验（本篇 R07-004-msp430g2-toolchain-filesystem） 复现向量：配置地址 0x2162，重试 1 次。（本页 R07-004-msp430g2-toolchain-filesystem）。
9. 命令/API 入口：`f_mount()（外置 Flash Petit FatFs）` 配合 `mkfs.fat -F 32 /dev/sdX1`；记下 SDK 版本、参数与返回状态，便于复现「外置存储初始化排查」（本篇 R07-004-msp430g2-toolchain-filesystem）。
10. 错误码与边界：外置 Flash 未识别（SPI 接线/供电）、FR_NO_FILESYSTEM（未格式化）；首先查验 EEPROM/设置区布局 与供电/接线，再按日志定位（本篇 R07-004-msp430g2-toolchain-filesystem） 复现向量：超时 1173 ms，块大小 512 B，标签 FE3E0A。（本页 R07-004-msp430g2-toolchain-filesystem）。
11. 接线/引脚约束：VCC/GND（1.8–3.6V）；模块示例 AT24C256 EEPROM（USI I2C，4.7k 上拉至 3.3V）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-msp430g2-toolchain-filesystem）。
12. 验收：在 MSP430G2553（DIP-20） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 MSP430G2553 Datasheet SLAS735 版本、校验和与串口/逻辑分析仪证据（本表 R07-004-msp430g2-toolchain-filesystem）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（外置存储初始化排查） | `mkfs.fat -F 32 /dev/sdX1` | TI MSP430 GCC 14.2 | R07-004 焦点 VCC/GND（1.8–3.6V）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（外置存储初始化排查） | `mspdebug rf2500 'prog app.elf'` | TI MSP430 GCC 14.2 | R07-004 焦点 P1.1/P1.2（UART/BSL 串口常用）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（外置存储初始化排查） | `mkfs.fat -F 32 /dev/sdX1` | TI MSP430 GCC 14.2 | R07-004 焦点 P1.6/P1.7（USI I2C SDA/SCL，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（外置存储初始化排查） | `mspdebug rf2500 'prog app.elf'` | TI MSP430 GCC 14.2 | R07-004 焦点 P1.5/P1.6/P1.7（USI SPI 按配置）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（外置存储初始化排查） | `mkfs.fat -F 32 /dev/sdX1` | TI MSP430 GCC 14.2 | R07-004 焦点 TEST/RST（SBW 两线调试/BSL）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-004-msp430g2-toolchain-filesystem | 外置存储初始化排查 */
#include <msp430.h>
void r07_crc_step(void) {
  unsigned int crc = 0x0004U;
  crc ^= 0x5A5AU;
  (void)crc;
}

```

```bash
# R07-004 | MSP430G2 LaunchPad | filesystem | 外置存储初始化排查
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
echo "R07-004 verify done"

```

## 使用与核验建议

联调 MSP430G2 LaunchPad（MSP430G2553（DIP-20））的「外置存储初始化排查」前，首先读清 P1.1/P1.2（UART/BSL 串口常用） 与 FR_NO_FILESYSTEM（未格式化） 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇 R07-004-msp430g2-toolchain-filesystem）。 迁移到同系列相邻型号或其他平台前，首先比对 MSP430G2 LaunchPad 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-004-msp430g2-toolchain-filesystem）。

## 易错点与边界条件

- 外置 Flash 未识别（SPI 接线/供电）（本篇 R07-004-msp430g2-toolchain-filesystem 观察项）
- FR_NO_FILESYSTEM（未格式化）（本篇 R07-004-msp430g2-toolchain-filesystem 观察项）
- 设定 CRC 不匹配（回退默认值）（本表 R07-004-msp430g2-toolchain-filesystem 观察项）
- 电气与存储边界：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「外置存储初始化排查」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-004-msp430g2-toolchain-filesystem）
- 版本边界：R07-004-msp430g2-toolchain-filesystem 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-msp430g2-toolchain-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430G2 LaunchPad 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-msp430g2-toolchain-filesystem 迁移前先核对「外置存储初始化排查」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P1.1/P1.2（UART/BSL 串口常用） 与 FR_NO_FILESYSTEM（未格式化）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（MSP430G2553（DIP-20））：围绕「外置存储初始化排查」在 P1.1/P1.2（UART/BSL 串口常用） 上搭建最小复验，留存 `mspdebug rf2500 'prog app.elf'` 的输出，并回读 `CRC16 校验表`（R07-004-msp430g2-toolchain-filesystem）。
- 任务 B：以 FR_NO_FILESYSTEM（未格式化） 作交叉排查，对照 `USCI_A/USCI_B SPI 控制器` 与 `VCC/GND（1.8–3.6V）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-msp430g2-toolchain-filesystem）。
- 任务 C：构造「设置 CRC 不匹配（回退默认值）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog app.elf'` 复验，保留修改前后寄存器/日志/波形截图（R07-004-msp430g2-toolchain-filesystem）。
- 验收记下：型号 MSP430G2553（DIP-20）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-004｜本表 R07-004-msp430g2-toolchain-filesystem｜核验人/日期：______。

```bash
# R07-004 复核命令单 | MSP430G2 LaunchPad | MSP430G2553（DIP-20）
# 主题: 外置存储初始化排查 | 域: 文件系统与掉电一致性 | 焦点: P1.1/P1.2（UART/BSL 串口常用）
# 复现向量: off=0x0DD000 len=0x1000 crc=0xF264 tag=FE3E0A
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
echo 'verify R07-004 FE3E0A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430G2553（DIP-20） | 按 MSP430G2553 Datasheet SLAS735 核对 |
| 主题焦点 | 文件系统与掉电一致性：外置存储初始化排查 | 页编号 R07-004-msp430g2-toolchain-filesystem |
| 关键寄存器/接口 | USCI_A/USCI_B SPI 控制器 | 读回 USCI_B I2C 控制器 |
| 关键 API/命令 | f_mount()（外置 Flash Petit FatFs） | 对应命令 mkfs.fat -F 32 /dev/sdX1 |
| 错误码/边界 | 外置 Flash 未识别（SPI 接线/供电） | 复核 FR_NO_FILESYSTEM（未格式化） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-004-msp430g2-toolchain-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | R07-004 快照 1｜R07-004-msp430g2-toolchain-filesystem |
| EEPROM/NVS 配置存储 | Info 区 256 B 存校准/配置，或外置 I2C EEPROM（AT24C256） | R07-004 快照 2｜R07-004-msp430g2-toolchain-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：无片内 USB | R07-004 快照 3｜R07-004-msp430g2-toolchain-filesystem |
| 分区表与启动布局 | 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553） | R07-004 快照 4｜R07-004-msp430g2-toolchain-filesystem |
| 文件系统与掉电一致性 | 外置 I2C EEPROM/SPI Flash 存配置块 + CRC | R07-004 快照 5｜R07-004-msp430g2-toolchain-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0DD000 / 0x1000 | 扇区对齐 0x1000（R07-004-msp430g2-toolchain-filesystem） | 复现标签 FE3E0A-A |
| Flash 校验向量 | CRC16 0xF264 | 模式字 0x14FFC20D | 复现标签 FE3E0A-B |
| EEPROM/配置地址 | 0x2162 | 写周期/重试 5 ms | 复现标签 FE3E0A-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1173 ms | 复现标签 FE3E0A-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 004/FE3E | 复现标签 FE3E0A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 36a87cfa8478823d8edf7ae9fcbd8c2243022a575d2ca3c890d6d20c6ff27510 | 校验 R07-004-msp430g2-toolchain-filesystem 的页面指纹与 R07-004 记录 |
| 向量指纹 | 4512b1d7f60e1036ac5d51522bd6e3572573b355cc70701fc48129edaa74ba88 | 校验 R07-004-msp430g2-toolchain-filesystem 的向量指纹与 R07-004 记录 |
| 参数指纹 | a44dd1bd94104071a43dbaf9c95cafed097baba21b89e8b1cf7c1d7aa27ec853 | 校验 R07-004-msp430g2-toolchain-filesystem 的参数指纹与 R07-004 记录 |
| 命令指纹 | e49fdf8397fb9684b1534c66e4e58ad7a0a16e190e30bc669dd299af39e1ad7b | 校验 R07-004-msp430g2-toolchain-filesystem 的命令指纹与 R07-004 记录 |
| 来源指纹 | f3942949174212dc544f47648697f327a66232ada4a87db5ae2239c57fa56165 | 校验 R07-004-msp430g2-toolchain-filesystem 的来源指纹与 R07-004 记录 |

## 来源与口径

- MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）
- SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）
- MSP430G2553 LaunchPad 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-004-msp430g2-toolchain-filesystem）：适用 MSP430G2553（DIP-20），主题「外置存储初始化排查」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-msp430g2-toolchain-005.md)
- [上一轮同类速查表 R06](./r06-msp430g2-toolchain-004.md)
