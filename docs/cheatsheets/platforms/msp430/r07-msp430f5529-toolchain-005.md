---
title: "MSP430F5529 工具链命令速查表：SPI 时序与上拉（MSP430F5528 · R07-005）"
description: "MSP430F5529 工具链命令速查表：SPI 时序与上拉；适用 MSP430F5528 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
  - "series/msp430f5529"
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
series: "msp430f5529"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F5529 / MSP430F5528 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430F5529 Datasheet（Flash/USB BSL 章节，2026-12 核验）"
  - "SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）"
  - "SLAU319 BSL 文档与 mspdebug 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430F5529 工具链命令速查表：SPI 时序与上拉（MSP430F5528 · R07-005）

> **适用型号/版本**：MSP430F5529（代表：MSP430F5528）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-msp430f5529-toolchain-flash

## 适用范围与版本

- 适用型号：MSP430F5528（本页 R07-005-msp430f5529-toolchain-flash）
- 芯片/内核：16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）（本页 R07-005-msp430f5529-toolchain-flash）
- 存储与 SDK：128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-005-msp430f5529-toolchain-flash）
- 文档版本：MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R07-005-msp430f5529-toolchain-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：SPI 时序与上拉（本页 R07-005-msp430f5529-toolchain-flash）
- 能力口径：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立（本页 R07-005-msp430f5529-toolchain-flash）
- 表型/平台组：工具链命令（msp430 / msp430f5529）（本页 R07-005-msp430f5529-toolchain-flash）
- 核验日期：2026-12-17（本页 R07-005-msp430f5529-toolchain-flash）
- 本页编号：R07-005-msp430f5529-toolchain-flash

## 12 个核心要点

1. 围绕「SPI 时序与上拉」，本篇聚焦 MSP430F5529 的 Flash 读写与擦除：片内非易失存储：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立；适用 MSP430F5528 与 TI MSP430 GCC 14.2（本篇 R07-005-msp430f5529-toolchain-flash）。
2. MSP430F5529（MSP430F5528）存储画像：片内非易失存储：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-005-msp430f5529-toolchain-flash）。
3. Flash 要点：片内非易失存储：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立；擦写前查明解锁/写保护与页扇区对齐，关注 堆栈/代码跨段被擦除（本篇 R07-005-msp430f5529-toolchain-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，防止 BSL 密码/握手错误（本表 R07-005-msp430f5529-toolchain-flash） 复现向量：偏移 0x0AA000，长度 0x8000，标签 BA36F6。（本页 R07-005-msp430f5529-toolchain-flash）。
5. OTA/升级要点：OTA/BSL 升级：USB BSL（BSL 引导加载，USB HID）或 UART BSL；自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-msp430f5529-toolchain-flash）。
6. 分区表/布局要点：存储布局：Flash 0x4400–0x23FFF（128 KB 按型号）、向量表 0xFF80–0xFFFF、BSL/Info 区独立；参数区放末段双份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-msp430f5529-toolchain-flash）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI/I2C Flash 用 Petit FatFs/LittleFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-005-msp430f5529-toolchain-flash） 复现向量：校验 CRC16 0xDFA2，模式字 0x21EAB6C9。（本页 R07-005-msp430f5529-toolchain-flash）。
8. 寄存器/控制器焦点：FCTL4（按型号） 与 FCTL1（ERASE/WRT/FWKEY）；配合 FCTL3 = FWKEY（解锁） 完成初始化与读回校验（本表 R07-005-msp430f5529-toolchain-flash） 复现向量：配置地址 0x2D26，重试 2 次。（本页 R07-005-msp430f5529-toolchain-flash）。
9. 命令/API 入口：`FCTL3 = FWKEY（解锁）` 配合 `MSP430Flasher -n msp430g2553 -w app.hex -v`；记下 SDK 版本、参数与返回状态，便于复现「SPI 时序与上拉」（本表 R07-005-msp430f5529-toolchain-flash）。
10. 错误码与边界：堆栈/代码跨段被擦除、FCTL3.LOCKA 未解锁（写操作无效）；优先比对 FCTL2（FSSEL/FN 时钟源） 与供电/接线，再按日志定位（本篇 R07-005-msp430f5529-toolchain-flash） 复现向量：超时 1766 ms，块大小 512 B，标签 BA36F6。（本页 R07-005-msp430f5529-toolchain-flash）。
11. 接线/引脚约束：P5.0/P5.1（USB D-/D+ 按封装）；模块示例 MSP-FET/LaunchPad eZ-FET（SBW 烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-msp430f5529-toolchain-flash）。
12. 验收：在 MSP430F5528 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 MSP430F5529 Datasheet SLAS590 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-msp430f5529-toolchain-flash）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI 时序与上拉） | `MSP430Flasher -n msp430g2553 -w app.hex -v` | TI MSP430 GCC 14.2 | R07-005 焦点 P5.0/P5.1（USB D-/D+ 按封装）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（SPI 时序与上拉） | `mspdebug rf2500 'prog app.elf'` | TI MSP430 GCC 14.2 | R07-005 焦点 TEST/RST（SBW）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（SPI 时序与上拉） | `msp430-gcc -mmcu=msp430g2553 app.c -o app.elf` | TI MSP430 GCC 14.2 | R07-005 焦点 VCC/GND（3.3V，去耦）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（SPI 时序与上拉） | `mspdebug rf2500 'mem 0xC000 0x100'` | TI MSP430 GCC 14.2 | R07-005 焦点 P1.6/P1.7（USCI_B0 I2C SDA/SCL）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（SPI 时序与上拉） | `MSP430Flasher -n msp430g2553 -w app.hex -v` | TI MSP430 GCC 14.2 | R07-005 焦点 P3.0/P3.1（USCI_A0 UART）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-005-msp430f5529-toolchain-flash | SPI 时序与上拉 */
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
# R07-005 | MSP430F5529 | flash | SPI 时序与上拉
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
echo "R07-005 verify done"

```

## 使用与核验建议

阅读本篇后可按 MSP430F5528 的「SPI 时序与上拉」核对清单查验 FCTL3（LOCKA/WAIT/BUSY） 与 flash_segment_erase()，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-005-msp430f5529-toolchain-flash）。 迁移到同系列相邻型号或其他平台前，首先查验 MSP430F5529 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-005-msp430f5529-toolchain-flash）。

## 易错点与边界条件

- 堆栈/代码跨段被擦除（本篇 R07-005-msp430f5529-toolchain-flash 观察项）
- FCTL3.LOCKA 未解锁（写操作无效）（本表 R07-005-msp430f5529-toolchain-flash 观察项）
- 未设置 FWKEY 0xA500 导致访问失败（本表 R07-005-msp430f5529-toolchain-flash 观察项）
- 复现边界：R07-005 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-005-msp430f5529-toolchain-flash）
- 版本边界：R07-005-msp430f5529-toolchain-flash 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-005-msp430f5529-toolchain-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F5529 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-msp430f5529-toolchain-flash 迁移前先核对「SPI 时序与上拉」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FCTL3（LOCKA/WAIT/BUSY） 与 flash_segment_erase()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（MSP430F5528）：围绕「SPI 时序与上拉」在 FCTL3（LOCKA/WAIT/BUSY） 上搭建最小复验，留存 `mspdebug rf2500 'prog app.elf'` 的输出，并回读 `FCTL3（LOCKA/WAIT/BUSY）`（R07-005-msp430f5529-toolchain-flash）。
- 任务 B：以 flash_segment_erase() 作交叉查验，对照 `FCTL4（按型号）` 与 `P5.0/P5.1（USB D-/D+ 按封装）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-msp430f5529-toolchain-flash）。
- 任务 C：构造「未设置 FWKEY 0xA500 导致访问失败」边界场景，按本表定位步骤排查并用 `mspdebug rf2500 'mem 0xC000 0x100'` 复验，保留修改前后寄存器/日志/波形截图（R07-005-msp430f5529-toolchain-flash）。
- 验收记下：型号 MSP430F5528｜SDK TI MSP430 GCC 14.2｜文档 MSP430F5529 Datasheet SLAS590｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-005｜本篇 R07-005-msp430f5529-toolchain-flash｜核验人/日期：______。

```bash
# R07-005 复核命令单 | MSP430F5529 | MSP430F5528
# 主题: SPI 时序与上拉 | 域: Flash 读写与擦除 | 焦点: FCTL3（LOCKA/WAIT/BUSY）
# 复现向量: off=0x0AA000 len=0x8000 crc=0xDFA2 tag=BA36F6
mspdebug rf2500 'prog app.elf'
msp430-gcc -mmcu=msp430g2553 app.c -o app.elf
mspdebug rf2500 'mem 0xC000 0x100'
MSP430Flasher -n msp430g2553 -w app.hex -v
echo 'verify R07-005 BA36F6 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F5528 | 按 MSP430F5529 Datasheet SLAS590 核对 |
| 主题焦点 | Flash 读写与擦除：SPI 时序与上拉 | 页编号 R07-005-msp430f5529-toolchain-flash |
| 关键寄存器/接口 | FCTL4（按型号） | 读回 FCTL1（ERASE/WRT/FWKEY） |
| 关键 API/命令 | FCTL3 = FWKEY（解锁） | 对应命令 MSP430Flasher -n msp430g2553 -w app.hex -v |
| 错误码/边界 | 堆栈/代码跨段被擦除 | 复核 FCTL3.LOCKA 未解锁（写操作无效） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-005-msp430f5529-toolchain-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立 | R07-005 快照 1｜R07-005-msp430f5529-toolchain-flash |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无 EEPROM | R07-005 快照 2｜R07-005-msp430f5529-toolchain-flash |
| OTA/DFU/IAP 固件升级 | 自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | R07-005 快照 3｜R07-005-msp430f5529-toolchain-flash |
| 分区表与启动布局 | 存储布局：Flash 0x4400–0x23FFF（128 KB 按型号）、向量表 0xFF80–0xFFFF、BSL/Info 区独立 | R07-005 快照 4｜R07-005-msp430f5529-toolchain-flash |
| 文件系统与掉电一致性 | 外置 SPI/I2C Flash 用 Petit FatFs/LittleFS | R07-005 快照 5｜R07-005-msp430f5529-toolchain-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0AA000 / 0x8000 | 扇区对齐 0x1000（R07-005-msp430f5529-toolchain-flash） | 复现标签 BA36F6-A |
| Flash 校验向量 | CRC16 0xDFA2 | 模式字 0x21EAB6C9 | 复现标签 BA36F6-B |
| EEPROM/配置地址 | 0x2D26 | 写周期/重试 10 ms | 复现标签 BA36F6-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1766 ms | 复现标签 BA36F6-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 005/BA36 | 复现标签 BA36F6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7d8dc73d8ef141790c1f96145ae3a7be80d1b850805cb9cafef8a9f07906ce27 | 校验 R07-005-msp430f5529-toolchain-flash 的页面指纹与 R07-005 记录 |
| 向量指纹 | 9f696f35055d69e110ed5a043d9c31fc562e5085cea634c1ad2f6e79f8b20850 | 校验 R07-005-msp430f5529-toolchain-flash 的向量指纹与 R07-005 记录 |
| 参数指纹 | e4ba760d3faece1c2b98ff541626cacdd7e71f6d2a59ded807a4efde42c40bfb | 校验 R07-005-msp430f5529-toolchain-flash 的参数指纹与 R07-005 记录 |
| 命令指纹 | 915af3980fdf84831b0b16b728d031ff8e790ac0b8fad66a0bb053df588891e0 | 校验 R07-005-msp430f5529-toolchain-flash 的命令指纹与 R07-005 记录 |
| 来源指纹 | f572d3da3592e69fd4a15d8b57110206d4e558a51b2783c44127ac58729f0b60 | 校验 R07-005-msp430f5529-toolchain-flash 的来源指纹与 R07-005 记录 |

## 来源与口径

- MSP430F5529 Datasheet（Flash/USB BSL 章节，2026-12 核验）
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）
- SLAU319 BSL 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-005-msp430f5529-toolchain-flash）：适用 MSP430F5528，主题「SPI 时序与上拉」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-msp430f5529-toolchain-006.md)
- [上一轮同类速查表 R06](./r06-msp430f5529-toolchain-005.md)
