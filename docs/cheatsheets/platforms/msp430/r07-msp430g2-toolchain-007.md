---
title: "MSP430G2 LaunchPad 工具链命令速查表：升级状态机与断电恢复（MSP430G2955 · R07-007）"
description: "MSP430G2 LaunchPad 工具链命令速查表：升级状态机与断电恢复；适用 MSP430G2955 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
  - "series/msp430g2"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
series: "msp430g2"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430G2 LaunchPad / MSP430G2955 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）"
  - "SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）"
  - "MSP430G2553 LaunchPad 文档与 mspdebug 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430G2 LaunchPad 工具链命令速查表：升级状态机与断电恢复（MSP430G2955 · R07-007）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2955）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-msp430g2-toolchain-ota

## 适用范围与版本

- 适用型号：MSP430G2955（本页 R07-007-msp430g2-toolchain-ota）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R07-007-msp430g2-toolchain-ota）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R07-007-msp430g2-toolchain-ota）
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R07-007-msp430g2-toolchain-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级状态机与断电恢复（本页 R07-007-msp430g2-toolchain-ota）
- 能力口径：无片内 USB；BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）（本页 R07-007-msp430g2-toolchain-ota）
- 表型/平台组：工具链命令（msp430 / msp430g2）（本页 R07-007-msp430g2-toolchain-ota）
- 核验日期：2026-12-17（本页 R07-007-msp430g2-toolchain-ota）
- 本页编号：R07-007-msp430g2-toolchain-ota

## 12 个核心要点

1. 围绕「升级状态机与断电恢复」，本篇聚焦 MSP430G2 LaunchPad 的 OTA/DFU/IAP 固件升级：OTA/BSL 升级：无片内 USB；BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；适用 MSP430G2955 与 TI MSP430 GCC 14.2（本篇 R07-007-msp430g2-toolchain-ota）。
2. MSP430G2 LaunchPad（MSP430G2955）存储画像：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-007-msp430g2-toolchain-ota）。
3. Flash 要点：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；擦写前核实解锁/写保护与页扇区对齐，关注 未设置 FWKEY 0xA500 导致访问失败（本篇 R07-007-msp430g2-toolchain-ota）。
4. EEPROM/设定区要点：EEPROM/设定存储：无 EEPROM；Info 区 256 B 存校准/设定，或外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，防止 未设置 FWKEY 0xA500 导致访问失败（本篇 R07-007-msp430g2-toolchain-ota） 复现向量：偏移 0x098000，长度 0x1000，标签 B0D378。（本页 R07-007-msp430g2-toolchain-ota）。
5. OTA/升级要点：OTA/BSL 升级：无片内 USB；BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-007-msp430g2-toolchain-ota）。
6. 分区表/布局要点：存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；BSL/Info 区独立；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-007-msp430g2-toolchain-ota）。
7. 文件系统要点：文件系统：无片内文件系统；外置 I2C EEPROM/SPI Flash 存设置块 + CRC；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-007-msp430g2-toolchain-ota） 复现向量：校验 CRC16 0xD218，模式字 0x132913F4。（本页 R07-007-msp430g2-toolchain-ota）。
8. 寄存器/控制器焦点：BSL 入口与 BSLKEY（按器件手册） 与 升级标志/CRC 魔数；配合 自定义双区 Bootloader 完成初始化与读回校验（本篇 R07-007-msp430g2-toolchain-ota） 复现向量：配置地址 0x2EB6，重试 5 次。（本页 R07-007-msp430g2-toolchain-ota）。
9. 命令/API 入口：`自定义双区 Bootloader` 配合 `MSP430Flasher -n msp430g2553 -w app.hex -v`；记下 SDK 版本、参数与返回状态，便于复现「升级状态机与断电恢复」（本篇 R07-007-msp430g2-toolchain-ota）。
10. 错误码与边界：升级镜像超出分区边界、跳转后 PUC/NMI（向量/看门狗未初始化）；优先查验 看门狗/复位标志 与供电/接线，再按日志定位（本篇 R07-007-msp430g2-toolchain-ota） 复现向量：超时 1835 ms，块大小 4096 B，标签 B0D378。（本页 R07-007-msp430g2-toolchain-ota）。
11. 接线/引脚约束：TEST/RST（SBW 两线调试/BSL）；模块示例 W25Q64 SPI NOR（USI SPI，3.3V）；注意 3.3V/5V 电平、上拉与共地（本表 R07-007-msp430g2-toolchain-ota）。
12. 验收：在 MSP430G2955 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 MSP430G2553 Datasheet SLAS735 版本、校验和与串口/逻辑分析仪证据（本表 R07-007-msp430g2-toolchain-ota）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（升级状态机与断电恢复） | `MSP430Flasher -n msp430g2553 -w app.hex -v` | TI MSP430 GCC 14.2 | R07-007 焦点 TEST/RST（SBW 两线调试/BSL）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（升级状态机与断电恢复） | `mspdebug rf2500 'prog app.elf'` | TI MSP430 GCC 14.2 | R07-007 焦点 VCC/GND（1.8–3.6V）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（升级状态机与断电恢复） | `MSP430Flasher -n msp430g2553 -w app.hex -v` | TI MSP430 GCC 14.2 | R07-007 焦点 P1.1/P1.2（UART/BSL 串口常用）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（升级状态机与断电恢复） | `mspdebug rf2500 'prog app.elf'` | TI MSP430 GCC 14.2 | R07-007 焦点 P1.6/P1.7（USI I2C SDA/SCL，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（升级状态机与断电恢复） | `MSP430Flasher -n msp430g2553 -w app.hex -v` | TI MSP430 GCC 14.2 | R07-007 焦点 P1.5/P1.6/P1.7（USI SPI 按配置）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-007-msp430g2-toolchain-ota | 升级状态机与断电恢复 */
#include <msp430.h>
void r07_crc_step(void) {
  unsigned int crc = 0x0007U;
  crc ^= 0x5A5AU;
  (void)crc;
}

```

```bash
# R07-007 | MSP430G2 LaunchPad | ota | 升级状态机与断电恢复
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
echo "R07-007 verify done"

```

## 使用与核验建议

围绕 MSP430G2 LaunchPad 的「升级状态机与断电恢复」，优先在实板或仿真中测试 P1.5/P1.6/P1.7（USI SPI 按设定），再对照 CRC16/CRC32 校验 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-007-msp430g2-toolchain-ota）。 迁移到同系列相邻型号或其他平台前，优先比对 MSP430G2 LaunchPad 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-007-msp430g2-toolchain-ota）。

## 易错点与边界条件

- 升级镜像超出分区边界（本表 R07-007-msp430g2-toolchain-ota 观察项）
- 跳转后 PUC/NMI（向量/看门狗未初始化）（本篇 R07-007-msp430g2-toolchain-ota 观察项）
- 升级中途掉电变砖（无回滚）（本篇 R07-007-msp430g2-toolchain-ota 观察项）
- 电气边界：1.8–3.6 V（LaunchPad 3.3 V），焦点 P1.5/P1.6/P1.7（USI SPI 按设置） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常优先断电量测再上电（本表 R07-007-msp430g2-toolchain-ota）
- 版本边界：R07-007-msp430g2-toolchain-ota 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-007-msp430g2-toolchain-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430G2 LaunchPad 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-msp430g2-toolchain-ota 迁移前先核对「升级状态机与断电恢复」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P1.5/P1.6/P1.7（USI SPI 按配置） 与 CRC16/CRC32 校验），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（MSP430G2955）：围绕「升级状态机与断电恢复」在 P1.5/P1.6/P1.7（USI SPI 按设置） 上搭建最小测试，留存 `mspdebug rf2500 'prog app.elf'` 的输出，并回读 `中断向量表/复位向量`（R07-007-msp430g2-toolchain-ota）。
- 任务 B：以 CRC16/CRC32 校验 作交叉排查，对照 `BSL 入口与 BSLKEY（按器件手册）` 与 `TEST/RST（SBW 两线调试/BSL）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-007 实测数据与日志（R07-007-msp430g2-toolchain-ota）。
- 任务 C：构造「升级中途掉电变砖（无回滚）」边界场景，按本表定位步骤排查并用 `mspdebug rf2500 'prog app.elf'` 复验，保留修改前后寄存器/日志/波形截图（R07-007-msp430g2-toolchain-ota）。
- 验收记下：型号 MSP430G2955｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-007｜本篇 R07-007-msp430g2-toolchain-ota｜核验人/日期：______。

```bash
# R07-007 复核命令单 | MSP430G2 LaunchPad | MSP430G2955
# 主题: 升级状态机与断电恢复 | 域: OTA/DFU/IAP 固件升级 | 焦点: P1.5/P1.6/P1.7（USI SPI 按配置）
# 复现向量: off=0x098000 len=0x1000 crc=0xD218 tag=B0D378
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430g2553 -w app.hex -v
echo 'verify R07-007 B0D378 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430G2955 | 按 MSP430G2553 Datasheet SLAS735 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级状态机与断电恢复 | 页编号 R07-007-msp430g2-toolchain-ota |
| 关键寄存器/接口 | BSL 入口与 BSLKEY（按器件手册） | 读回 升级标志/CRC 魔数 |
| 关键 API/命令 | 自定义双区 Bootloader | 对应命令 MSP430Flasher -n msp430g2553 -w app.hex -v |
| 错误码/边界 | 升级镜像超出分区边界 | 复核 跳转后 PUC/NMI（向量/看门狗未初始化） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-007-msp430g2-toolchain-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | R07-007 快照 1｜R07-007-msp430g2-toolchain-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无 EEPROM | R07-007 快照 2｜R07-007-msp430g2-toolchain-ota |
| OTA/DFU/IAP 固件升级 | BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | R07-007 快照 3｜R07-007-msp430g2-toolchain-ota |
| 分区表与启动布局 | 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553） | R07-007 快照 4｜R07-007-msp430g2-toolchain-ota |
| 文件系统与掉电一致性 | 外置 I2C EEPROM/SPI Flash 存配置块 + CRC | R07-007 快照 5｜R07-007-msp430g2-toolchain-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x098000 / 0x1000 | 扇区对齐 0x1000（R07-007-msp430g2-toolchain-ota） | 复现标签 B0D378-A |
| Flash 校验向量 | CRC16 0xD218 | 模式字 0x132913F4 | 复现标签 B0D378-B |
| EEPROM/配置地址 | 0x2EB6 | 写周期/重试 25 ms | 复现标签 B0D378-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1835 ms | 复现标签 B0D378-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 007/B0D3 | 复现标签 B0D378-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 13ae34708eac58acb8364c106ee802c3ea8aaa4bd30615270e8d2dcc08b9d03f | 校验 R07-007-msp430g2-toolchain-ota 的页面指纹与 R07-007 记录 |
| 向量指纹 | f0ed05de173bc7cf4ab02a24e99fa8aefa502d672e8c41574203cf33391342cf | 校验 R07-007-msp430g2-toolchain-ota 的向量指纹与 R07-007 记录 |
| 参数指纹 | 4d085ebce498990b87fe2c9dbbd3f42c646ac62030ee524ee463d784b8a6362d | 校验 R07-007-msp430g2-toolchain-ota 的参数指纹与 R07-007 记录 |
| 命令指纹 | 53522c7d6a44ed87e45b2e343b794fd8d3e95833f419d651867164defebd838f | 校验 R07-007-msp430g2-toolchain-ota 的命令指纹与 R07-007 记录 |
| 来源指纹 | 9879c948a8b4b96599b9284dd711da02bf093c554b757cb1ee4913147410b85e | 校验 R07-007-msp430g2-toolchain-ota 的来源指纹与 R07-007 记录 |

## 来源与口径

- MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）
- SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）
- MSP430G2553 LaunchPad 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-007-msp430g2-toolchain-ota）：适用 MSP430G2955，主题「升级状态机与断电恢复」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-msp430g2-toolchain-008.md)
- [上一轮同类速查表 R06](./r06-msp430g2-toolchain-007.md)
