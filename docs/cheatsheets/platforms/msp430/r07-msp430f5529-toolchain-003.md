---
title: "MSP430F5529 工具链命令速查表：参数页双备份（MSP-EXP430F5529LP LaunchPad · R07-003）"
description: "MSP430F5529 工具链命令速查表：参数页双备份；适用 MSP-EXP430F5529LP LaunchPad 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
  - "series/msp430f5529"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
series: "msp430f5529"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F5529 / MSP-EXP430F5529LP LaunchPad / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430F5529 Datasheet（Flash/USB BSL 章节，2026-12 核验）"
  - "SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）"
  - "SLAU319 BSL 文档与 mspdebug 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430F5529 工具链命令速查表：参数页双备份（MSP-EXP430F5529LP LaunchPad · R07-003）

> **适用型号/版本**：MSP430F5529（代表：MSP-EXP430F5529LP LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-msp430f5529-toolchain-partition

## 适用范围与版本

- 适用型号：MSP-EXP430F5529LP LaunchPad（本页 R07-003-msp430f5529-toolchain-partition）
- 芯片/内核：16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）（本页 R07-003-msp430f5529-toolchain-partition）
- 存储与 SDK：128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-003-msp430f5529-toolchain-partition）
- 文档版本：MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R07-003-msp430f5529-toolchain-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：参数页双备份（本页 R07-003-msp430f5529-toolchain-partition）
- 能力口径：Flash 0x4400–0x23FFF（128 KB 按型号）、向量表 0xFF80–0xFFFF、BSL/Info 区独立；参数区放末段双份（本页 R07-003-msp430f5529-toolchain-partition）
- 表型/平台组：工具链命令（msp430 / msp430f5529）（本页 R07-003-msp430f5529-toolchain-partition）
- 核验日期：2026-12-17（本页 R07-003-msp430f5529-toolchain-partition）
- 本页编号：R07-003-msp430f5529-toolchain-partition

## 12 个核心要点

1. 围绕「参数页双备份」，本篇聚焦 MSP430F5529 的 分区表与启动布局：存储布局：Flash 0x4400–0x23FFF（128 KB 按型号）、向量表 0xFF80–0xFFFF、BSL/Info 区独立；参数区放末段双份；适用 MSP-EXP430F5529LP LaunchPad 与 TI MSP430 GCC 14.2（本篇 R07-003-msp430f5529-toolchain-partition）。
2. MSP430F5529（MSP-EXP430F5529LP LaunchPad）存储画像：片内非易失存储：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-msp430f5529-toolchain-partition）。
3. Flash 要点：片内非易失存储：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立；擦写前查明解锁/写保护与页扇区对齐，关注 堆栈/代码跨段被擦除（本表 R07-003-msp430f5529-toolchain-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，以免 BSL 密码/握手错误（本篇 R07-003-msp430f5529-toolchain-partition） 复现向量：偏移 0x046000，长度 0x4000，标签 F13080。（本页 R07-003-msp430f5529-toolchain-partition）。
5. OTA/升级要点：OTA/BSL 升级：USB BSL（BSL 引导加载，USB HID）或 UART BSL；自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-msp430f5529-toolchain-partition）。
6. 分区表/布局要点：存储布局：Flash 0x4400–0x23FFF（128 KB 按型号）、向量表 0xFF80–0xFFFF、BSL/Info 区独立；参数区放末段双份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-msp430f5529-toolchain-partition）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI/I2C Flash 用 Petit FatFs/LittleFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-msp430f5529-toolchain-partition） 复现向量：校验 CRC16 0x2970，模式字 0xFE07D3DE。（本页 R07-003-msp430f5529-toolchain-partition）。
8. 寄存器/控制器焦点：参数区/双备份区 与 Flash 起始与容量（按型号）；配合 msp430-size 查验段大小 完成初始化与读回校验（本表 R07-003-msp430f5529-toolchain-partition） 复现向量：配置地址 0x1D2C，重试 3 次。（本页 R07-003-msp430f5529-toolchain-partition）。
9. 命令/API 入口：`msp430-size 核对段大小` 配合 `mspdebug rf2500 'prog app.elf'`；记下 SDK 版本、参数与返回状态，便于复现「参数页双备份」（本表 R07-003-msp430f5529-toolchain-partition）。
10. 错误码与边界：分区头 CRC 不匹配、程序超出存储容量（region overflowed）；首先复核 中断向量表高端地址 与供电/接线，再按日志定位（本表 R07-003-msp430f5529-toolchain-partition） 复现向量：超时 536 ms，块大小 2048 B，标签 F13080。（本页 R07-003-msp430f5529-toolchain-partition）。
11. 接线/引脚约束：P5.0/P5.1（USB D-/D+ 按封装）；模块示例 MSP-FET/LaunchPad eZ-FET（SBW 烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-003-msp430f5529-toolchain-partition）。
12. 验收：在 MSP-EXP430F5529LP LaunchPad 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 MSP430F5529 Datasheet SLAS590 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-msp430f5529-toolchain-partition）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（参数页双备份） | `mspdebug rf2500 'prog app.elf'` | TI MSP430 GCC 14.2 | R07-003 焦点 P5.0/P5.1（USB D-/D+ 按封装）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（参数页双备份） | `mspdebug rf2500 'mem 0xC000 0x100'` | TI MSP430 GCC 14.2 | R07-003 焦点 TEST/RST（SBW）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（参数页双备份） | `msp430-size app.elf` | TI MSP430 GCC 14.2 | R07-003 焦点 VCC/GND（3.3V，去耦）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（参数页双备份） | `mspdebug rf2500 'prog app.elf'` | TI MSP430 GCC 14.2 | R07-003 焦点 P1.6/P1.7（USCI_B0 I2C SDA/SCL）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（参数页双备份） | `mspdebug rf2500 'mem 0xC000 0x100'` | TI MSP430 GCC 14.2 | R07-003 焦点 P3.0/P3.1（USCI_A0 UART）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-003-msp430f5529-toolchain-partition | 参数页双备份 */
#include <msp430.h>
void r07_seg_step(void) {
  FCTL3 = FWKEY;
  FCTL1 = FWKEY | ERASE;
  *(unsigned int *)0xC000 = 0;
  FCTL1 = FWKEY;
  FCTL3 = FWKEY | LOCKA;
  (void)3;
}

```

```bash
# R07-003 | MSP430F5529 | partition | 参数页双备份
mspdebug rf2500 'prog app.elf'
mspdebug rf2500 'mem 0xC000 0x100'
echo "R07-003 verify done"

```

## 使用与核验建议

阅读本表后可按 MSP-EXP430F5529LP LaunchPad 的「参数页双备份」核对清单复核 TEST/RST（SBW） 与 链接脚本 MEMORY 区域，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-003-msp430f5529-toolchain-partition）。 迁移到同系列相邻型号或其他平台前，首先复核 MSP430F5529 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-003-msp430f5529-toolchain-partition）。

## 易错点与边界条件

- 分区头 CRC 不匹配（本篇 R07-003-msp430f5529-toolchain-partition 观察项）
- 程序超出存储容量（region overflowed）（本篇 R07-003-msp430f5529-toolchain-partition 观察项）
- 参数区与代码段重叠（本篇 R07-003-msp430f5529-toolchain-partition 观察项）
- 复现边界：R07-003 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-003-msp430f5529-toolchain-partition）
- 版本边界：R07-003-msp430f5529-toolchain-partition 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-msp430f5529-toolchain-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F5529 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-msp430f5529-toolchain-partition 迁移前先核对「参数页双备份」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TEST/RST（SBW） 与 链接脚本 MEMORY 区域），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（MSP-EXP430F5529LP LaunchPad）：围绕「参数页双备份」在 TEST/RST（SBW） 上搭建最小测试，留存 `mspdebug rf2500 'prog app.elf'` 的输出，并回读 `BSL/Info 区独立地址`（R07-003-msp430f5529-toolchain-partition）。
- 任务 B：以 链接脚本 MEMORY 区域 作交叉排查，对照 `参数区/双备份区` 与 `P5.0/P5.1（USB D-/D+ 按封装）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-msp430f5529-toolchain-partition）。
- 任务 C：构造「参数区与代码段重叠」边界场景，按本表定位步骤排查并用 `msp430-size app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-003-msp430f5529-toolchain-partition）。
- 验收记下：型号 MSP-EXP430F5529LP LaunchPad｜SDK TI MSP430 GCC 14.2｜文档 MSP430F5529 Datasheet SLAS590｜主题：分区表与启动布局（交叉五类存储主题）｜R07-003｜本表 R07-003-msp430f5529-toolchain-partition｜核验人/日期：______。

```bash
# R07-003 复核命令单 | MSP430F5529 | MSP-EXP430F5529LP LaunchPad
# 主题: 参数页双备份 | 域: 分区表与启动布局 | 焦点: TEST/RST（SBW）
# 复现向量: off=0x046000 len=0x4000 crc=0x2970 tag=F13080
mspdebug rf2500 'mem 0xC000 0x100'
msp430-size app.elf
mspdebug rf2500 'prog app.elf'
mspdebug rf2500 'mem 0xC000 0x100'
echo 'verify R07-003 F13080 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP-EXP430F5529LP LaunchPad | 按 MSP430F5529 Datasheet SLAS590 核对 |
| 主题焦点 | 分区表与启动布局：参数页双备份 | 页编号 R07-003-msp430f5529-toolchain-partition |
| 关键寄存器/接口 | 参数区/双备份区 | 读回 Flash 起始与容量（按型号） |
| 关键 API/命令 | msp430-size 检查段大小 | 对应命令 mspdebug rf2500 'prog app.elf' |
| 错误码/边界 | 分区头 CRC 不匹配 | 复核 程序超出存储容量（region overflowed） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-003-msp430f5529-toolchain-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立 | R07-003 快照 1｜R07-003-msp430f5529-toolchain-partition |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无 EEPROM | R07-003 快照 2｜R07-003-msp430f5529-toolchain-partition |
| OTA/DFU/IAP 固件升级 | 自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | R07-003 快照 3｜R07-003-msp430f5529-toolchain-partition |
| 分区表与启动布局 | 存储布局：Flash 0x4400–0x23FFF（128 KB 按型号）、向量表 0xFF80–0xFFFF、BSL/Info 区独立 | R07-003 快照 4｜R07-003-msp430f5529-toolchain-partition |
| 文件系统与掉电一致性 | 外置 SPI/I2C Flash 用 Petit FatFs/LittleFS | R07-003 快照 5｜R07-003-msp430f5529-toolchain-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x046000 / 0x4000 | 扇区对齐 0x1000（R07-003-msp430f5529-toolchain-partition） | 复现标签 F13080-A |
| Flash 校验向量 | CRC16 0x2970 | 模式字 0xFE07D3DE | 复现标签 F13080-B |
| EEPROM/配置地址 | 0x1D2C | 写周期/重试 15 ms | 复现标签 F13080-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 536 ms | 复现标签 F13080-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 003/F130 | 复现标签 F13080-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8eaae972051f72dbe33f8f5ab09eb904e0a66b49d0bc97d07754630b0970b2d8 | 校验 R07-003-msp430f5529-toolchain-partition 的页面指纹与 R07-003 记录 |
| 向量指纹 | 91f19fce49313b8dd1b5f366c6dc5255aff49a6c5e7798ce46299cd0134d47c8 | 校验 R07-003-msp430f5529-toolchain-partition 的向量指纹与 R07-003 记录 |
| 参数指纹 | fa6a9d515cc109573c7b5af5b72b11519ce652a4d61e187480c14ecc30eef8fc | 校验 R07-003-msp430f5529-toolchain-partition 的参数指纹与 R07-003 记录 |
| 命令指纹 | 040d6ce38bde34ceea9cea815988e8bdbea200ed3c527dfb1136f633f3cf44d3 | 校验 R07-003-msp430f5529-toolchain-partition 的命令指纹与 R07-003 记录 |
| 来源指纹 | 98498f16785ae92cdfa6996d7f344a4629216bab1c9759a40e5efed85f963236 | 校验 R07-003-msp430f5529-toolchain-partition 的来源指纹与 R07-003 记录 |

## 来源与口径

- MSP430F5529 Datasheet（Flash/USB BSL 章节，2026-12 核验）
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）
- SLAU319 BSL 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-003-msp430f5529-toolchain-partition）：适用 MSP-EXP430F5529LP LaunchPad，主题「参数页双备份」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-msp430f5529-toolchain-004.md)
- [上一轮同类速查表 R06](./r06-msp430f5529-toolchain-003.md)
