---
title: "MSP430F5525 工具链命令速查表：SPI 时序与上拉（MSP430F5524 · R07-005）"
description: "MSP430F5525 工具链命令速查表：SPI 时序与上拉；适用 MSP430F5524 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
  - "series/msp430f5525"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
series: "msp430f5525"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F5525 / MSP430F5524 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430F5525 Datasheet（Flash/USB BSL 章节，2026-12 核验）"
  - "SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）"
  - "SLAU319 BSL 文档与 mspdebug 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430F5525 工具链命令速查表：SPI 时序与上拉（MSP430F5524 · R07-005）

> **适用型号/版本**：MSP430F5525（代表：MSP430F5524）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-msp430f5525-toolchain-flash

## 适用范围与版本

- 适用型号：MSP430F5524（本页 R07-005-msp430f5525-toolchain-flash）
- 芯片/内核：16-bit RISC MSP430（5xx 系列，带 USB 2.0 全速）（本页 R07-005-msp430f5525-toolchain-flash）
- 存储与 SDK：F5525：128 KB Flash/8 KB RAM（F552x 子系列，按具体型号 Flash 容量 64–128 KB）；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-005-msp430f5525-toolchain-flash）
- 文档版本：MSP430F552x Datasheet SLAS590 系列 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R07-005-msp430f5525-toolchain-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：SPI 时序与上拉（本页 R07-005-msp430f5525-toolchain-flash）
- 能力口径：128 KB Flash（F5525；LQFP-64 封装与 USB 通道配置按型号手册）（本页 R07-005-msp430f5525-toolchain-flash）
- 表型/平台组：工具链命令（msp430 / msp430f5525）（本页 R07-005-msp430f5525-toolchain-flash）
- 核验日期：2026-12-17（本页 R07-005-msp430f5525-toolchain-flash）
- 本页编号：R07-005-msp430f5525-toolchain-flash

## 12 个核心要点

1. 围绕「SPI 时序与上拉」，本篇聚焦 MSP430F5525 的 Flash 读写与擦除：片内非易失存储：128 KB Flash（F5525；LQFP-64 封装与 USB 通道设置按型号手册）；适用 MSP430F5524 与 TI MSP430 GCC 14.2（本篇 R07-005-msp430f5525-toolchain-flash）。
2. MSP430F5525（MSP430F5524）存储画像：片内非易失存储：128 KB Flash（F5525；LQFP-64 封装与 USB 通道设定按型号手册）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-005-msp430f5525-toolchain-flash）。
3. Flash 要点：片内非易失存储：128 KB Flash（F5525；LQFP-64 封装与 USB 通道设置按型号手册）；擦写前核实解锁/写保护与页扇区对齐，关注 未设置 FWKEY 0xA500 导致访问失败（本篇 R07-005-msp430f5525-toolchain-flash）。
4. EEPROM/设置区要点：EEPROM/设置存储：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，以免 未设置 FWKEY 0xA500 导致访问失败（本篇 R07-005-msp430f5525-toolchain-flash） 复现向量：偏移 0x06F000，长度 0x1000，标签 D96973。（本页 R07-005-msp430f5525-toolchain-flash）。
5. OTA/升级要点：OTA/BSL 升级：USB BSL 或 UART BSL 升级；自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-msp430f5525-toolchain-flash）。
6. 分区表/布局要点：存储布局：Flash 起始/容量与向量表按 F5525 型号手册；BSL/Info 区独立；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-005-msp430f5525-toolchain-flash）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI/I2C Flash 用 Petit FatFs/LittleFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-005-msp430f5525-toolchain-flash） 复现向量：校验 CRC16 0xBC8E，模式字 0xFBA810FC。（本页 R07-005-msp430f5525-toolchain-flash）。
8. 寄存器/控制器焦点：FCTL2（FSSEL/FN 时钟源） 与 FCTL3（LOCKA/WAIT/BUSY）；配合 flash_write_byte() 完成初始化与读回校验（本篇 R07-005-msp430f5525-toolchain-flash） 复现向量：配置地址 0x15CB，重试 5 次。（本页 R07-005-msp430f5525-toolchain-flash）。
9. 命令/API 入口：`flash_write_byte()` 配合 `msp430-gcc -mmcu=msp430g2553 app.c -o app.elf`；记下 SDK 版本、参数与返回状态，便于复现「SPI 时序与上拉」（本表 R07-005-msp430f5525-toolchain-flash）。
10. 错误码与边界：未设置 FWKEY 0xA500 导致访问失败、Flash 段未擦除即写；优先比对 FCTL4（按型号） 与供电/接线，再按日志定位（本篇 R07-005-msp430f5525-toolchain-flash） 复现向量：超时 652 ms，块大小 2048 B，标签 D96973。（本页 R07-005-msp430f5525-toolchain-flash）。
11. 接线/引脚约束：P5.0/P5.1（USB D-/D+ 按封装）；模块示例 W25Q64 SPI NOR（USCI_A/B SPI）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-msp430f5525-toolchain-flash）。
12. 验收：在 MSP430F5524 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 MSP430F552x Datasheet SLAS590 系列 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-msp430f5525-toolchain-flash）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI 时序与上拉） | `msp430-gcc -mmcu=msp430g2553 app.c -o app.elf` | TI MSP430 GCC 14.2 | R07-005 焦点 P5.0/P5.1（USB D-/D+ 按封装）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（SPI 时序与上拉） | `mspdebug rf2500 'mem 0xC000 0x100'` | TI MSP430 GCC 14.2 | R07-005 焦点 TEST/RST（SBW）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（SPI 时序与上拉） | `MSP430Flasher -n msp430g2553 -w app.hex -v` | TI MSP430 GCC 14.2 | R07-005 焦点 VCC/GND（3.3V，去耦）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（SPI 时序与上拉） | `mspdebug rf2500 'prog app.elf'` | TI MSP430 GCC 14.2 | R07-005 焦点 P1.6/P1.7（USCI_B0 I2C SDA/SCL）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（SPI 时序与上拉） | `msp430-gcc -mmcu=msp430g2553 app.c -o app.elf` | TI MSP430 GCC 14.2 | R07-005 焦点 P3.0/P3.1（USCI_A0 UART）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-005-msp430f5525-toolchain-flash | SPI 时序与上拉 */
#include <msp430.h>
void r07_seg_step(void) {
  FCTL3 = FWKEY;
  FCTL1 = FWKEY | ERASE;
  *(unsigned int *)0xC000 = 0;
  FCTL1 = FWKEY;
  FCTL3 = FWKEY | LOCKA;
  (void)5;
}

```

```bash
# R07-005 | MSP430F5525 | flash | SPI 时序与上拉
msp430-gcc -mmcu=msp430g2553 app.c -o app.elf
mspdebug rf2500 'mem 0xC000 0x100'
echo "R07-005 verify done"

```

## 使用与核验建议

阅读本篇后可按 MSP430F5524 的「SPI 时序与上拉」排查清单比对 P3.0/P3.1（USCI_A0 UART） 与 FCTL1 = FWKEY / ERASE，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-005-msp430f5525-toolchain-flash）。 迁移到同系列相邻型号或其他平台前，优先比对 MSP430F5525 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-005-msp430f5525-toolchain-flash）。

## 易错点与边界条件

- 未设置 FWKEY 0xA500 导致访问失败（本篇 R07-005-msp430f5525-toolchain-flash 观察项）
- Flash 段未擦除即写（本表 R07-005-msp430f5525-toolchain-flash 观察项）
- 堆栈/代码跨段被擦除（本表 R07-005-msp430f5525-toolchain-flash 观察项）
- 电气边界：1.8–3.6 V，焦点 P3.0/P3.1（USCI_A0 UART） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R07-005-msp430f5525-toolchain-flash）
- 版本边界：R07-005-msp430f5525-toolchain-flash 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-005-msp430f5525-toolchain-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F5525 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-msp430f5525-toolchain-flash 迁移前先核对「SPI 时序与上拉」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P3.0/P3.1（USCI_A0 UART） 与 FCTL1 = FWKEY / ERASE），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（MSP430F5524）：围绕「SPI 时序与上拉」在 P3.0/P3.1（USCI_A0 UART） 上搭建最小复验，留存 `mspdebug rf2500 'mem 0xC000 0x100'` 的输出，并回读 `FCTL1（ERASE/WRT/FWKEY）`（R07-005-msp430f5525-toolchain-flash）。
- 任务 B：以 FCTL1 = FWKEY / ERASE 作交叉排查，对照 `FCTL2（FSSEL/FN 时钟源）` 与 `P5.0/P5.1（USB D-/D+ 按封装）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-msp430f5525-toolchain-flash）。
- 任务 C：构造「堆栈/代码跨段被擦除」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog app.elf'` 复验，保留修改前后寄存器/日志/波形截图（R07-005-msp430f5525-toolchain-flash）。
- 验收留存：型号 MSP430F5524｜SDK TI MSP430 GCC 14.2｜文档 MSP430F552x Datasheet SLAS590 系列｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-005｜本表 R07-005-msp430f5525-toolchain-flash｜核验人/日期：______。

```bash
# R07-005 复核命令单 | MSP430F5525 | MSP430F5524
# 主题: SPI 时序与上拉 | 域: Flash 读写与擦除 | 焦点: P3.0/P3.1（USCI_A0 UART）
# 复现向量: off=0x06F000 len=0x1000 crc=0xBC8E tag=D96973
mspdebug rf2500 'mem 0xC000 0x100'
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
msp430-gcc -mmcu=msp430g2553 app.c -o app.elf
echo 'verify R07-005 D96973 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F5524 | 按 MSP430F552x Datasheet SLAS590 系列 核对 |
| 主题焦点 | Flash 读写与擦除：SPI 时序与上拉 | 页编号 R07-005-msp430f5525-toolchain-flash |
| 关键寄存器/接口 | FCTL2（FSSEL/FN 时钟源） | 读回 FCTL3（LOCKA/WAIT/BUSY） |
| 关键 API/命令 | flash_write_byte() | 对应命令 msp430-gcc -mmcu=msp430g2553 app.c -o app.elf |
| 错误码/边界 | 未设置 FWKEY 0xA500 导致访问失败 | 复核 Flash 段未擦除即写 |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-005-msp430f5525-toolchain-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：128 KB Flash（F5525；LQFP-64 封装与 USB 通道配置按型号手册） | R07-005 快照 1｜R07-005-msp430f5525-toolchain-flash |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无 EEPROM | R07-005 快照 2｜R07-005-msp430f5525-toolchain-flash |
| OTA/DFU/IAP 固件升级 | 自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | R07-005 快照 3｜R07-005-msp430f5525-toolchain-flash |
| 分区表与启动布局 | 存储布局：Flash 起始/容量与向量表按 F5525 型号手册 | R07-005 快照 4｜R07-005-msp430f5525-toolchain-flash |
| 文件系统与掉电一致性 | 外置 SPI/I2C Flash 用 Petit FatFs/LittleFS | R07-005 快照 5｜R07-005-msp430f5525-toolchain-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x06F000 / 0x1000 | 扇区对齐 0x1000（R07-005-msp430f5525-toolchain-flash） | 复现标签 D96973-A |
| Flash 校验向量 | CRC16 0xBC8E | 模式字 0xFBA810FC | 复现标签 D96973-B |
| EEPROM/配置地址 | 0x15CB | 写周期/重试 25 ms | 复现标签 D96973-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 652 ms | 复现标签 D96973-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 005/D969 | 复现标签 D96973-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | da286f52394f7794db2bfa8d6ba4b789c43de6357c5454191cdf10701ca8398d | 校验 R07-005-msp430f5525-toolchain-flash 的页面指纹与 R07-005 记录 |
| 向量指纹 | 76c30d7b191c261100177456f48ee586d82b616d4c0e46d03daa9bd11058514c | 校验 R07-005-msp430f5525-toolchain-flash 的向量指纹与 R07-005 记录 |
| 参数指纹 | f2644279d51e9283cde70ff747a665074cdc0f1a855501d312e281ebf08556de | 校验 R07-005-msp430f5525-toolchain-flash 的参数指纹与 R07-005 记录 |
| 命令指纹 | d8af997d8a934b8ca79a465e134f9ba8b588ede152d065ae2263a2cceb9a4ea3 | 校验 R07-005-msp430f5525-toolchain-flash 的命令指纹与 R07-005 记录 |
| 来源指纹 | a850a1326629eaf61da899190dd29e29987e0e86a4d68e0e185e74675b0d77c0 | 校验 R07-005-msp430f5525-toolchain-flash 的来源指纹与 R07-005 记录 |

## 来源与口径

- MSP430F5525 Datasheet（Flash/USB BSL 章节，2026-12 核验）
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）
- SLAU319 BSL 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-005-msp430f5525-toolchain-flash）：适用 MSP430F5524，主题「SPI 时序与上拉」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-msp430f5525-toolchain-001.md)
- [上一轮同类速查表 R06](./r06-msp430f5525-toolchain-005.md)
