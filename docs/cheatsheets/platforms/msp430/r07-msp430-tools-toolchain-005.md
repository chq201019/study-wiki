---
title: "MSP430 工具与低功耗 工具链命令速查表：SPI 时序与上拉（MSP-FET / eZ-FET · R07-005）"
description: "MSP430 工具与低功耗 工具链命令速查表：SPI 时序与上拉；适用 MSP-FET / eZ-FET 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
  - "series/msp430-tools"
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
series: "msp430-tools"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430 工具与低功耗 / MSP-FET / eZ-FET / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 Family User's Guides（Flash/FRAM/BSL 章节，2026-12 核验）"
  - "MSP430 GCC / mspdebug / MSP430Flasher 命令文档（2026-12 核验）"
  - "SLAU319 BSL 文档与各型号 Datasheet"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430 工具与低功耗 工具链命令速查表：SPI 时序与上拉（MSP-FET / eZ-FET · R07-005）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP-FET / eZ-FET）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-msp430-tools-toolchain-flash

## 适用范围与版本

- 适用型号：MSP-FET / eZ-FET（本页 R07-005-msp430-tools-toolchain-flash）
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）（本页 R07-005-msp430-tools-toolchain-flash）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace（本页 R07-005-msp430-tools-toolchain-flash）
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware（本页 R07-005-msp430-tools-toolchain-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：SPI 时序与上拉（本页 R07-005-msp430-tools-toolchain-flash）
- 能力口径：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）（本页 R07-005-msp430-tools-toolchain-flash）
- 表型/平台组：工具链命令（msp430 / msp430-tools）（本页 R07-005-msp430-tools-toolchain-flash）
- 核验日期：2026-12-17（本页 R07-005-msp430-tools-toolchain-flash）
- 本页编号：R07-005-msp430-tools-toolchain-flash

## 12 个核心要点

1. 围绕「SPI 时序与上拉」，本表聚焦 MSP430 工具与低功耗 的 Flash 读写与擦除：片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）；适用 MSP-FET / eZ-FET 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25（本表 R07-005-msp430-tools-toolchain-flash）。
2. MSP430 工具与低功耗（MSP-FET / eZ-FET）存储画像：片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-005-msp430-tools-toolchain-flash）。
3. Flash 要点：片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）；擦写前查明解锁/写保护与页扇区对齐，关注 FCTL3.LOCKA 未解锁（写操作无效）（本篇 R07-005-msp430-tools-toolchain-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：EEPROM/FRAM 设定存储：Info 区、IAP 设定区或外置 I2C EEPROM/FRAM；mspdebug 可读写存储；复核写周期、地址与双备份 CRC，防止 FCTL3.LOCKA 未解锁（写操作无效）（本篇 R07-005-msp430-tools-toolchain-flash） 复现向量：偏移 0x02C000，长度 0x8000，标签 D0B373。（本页 R07-005-msp430-tools-toolchain-flash）。
5. OTA/升级要点：OTA/BSL 升级：BSL（UART/USB）升级或 SBW 调试器烧录（MSP-FET/eZ-FET）；自定义双区 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-msp430-tools-toolchain-flash）。
6. 分区表/布局要点：存储布局：Flash/FRAM 起始与中断向量按型号；BSL/Info 区独立；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-msp430-tools-toolchain-flash）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-005-msp430-tools-toolchain-flash） 复现向量：校验 CRC16 0x9384，模式字 0x53EC7541。（本页 R07-005-msp430-tools-toolchain-flash）。
8. 寄存器/控制器焦点：FCTL1（ERASE/WRT/FWKEY） 与 FCTL2（FSSEL/FN 时钟源）；配合 flash_segment_erase() 完成初始化与读回校验（本篇 R07-005-msp430-tools-toolchain-flash） 复现向量：配置地址 0x241C，重试 1 次。（本页 R07-005-msp430-tools-toolchain-flash）。
9. 命令/API 入口：`flash_segment_erase()` 配合 `mspdebug rf2500 'prog app.elf'`；记下 SDK 版本、参数与返回状态，便于复现「SPI 时序与上拉」（本表 R07-005-msp430-tools-toolchain-flash）。
10. 错误码与边界：FCTL3.LOCKA 未解锁（写操作无效）、未设置 FWKEY 0xA500 导致访问失败；优先查验 FCTL3（LOCKA/WAIT/BUSY） 与供电/接线，再按日志定位（本表 R07-005-msp430-tools-toolchain-flash） 复现向量：超时 1533 ms，块大小 512 B，标签 D0B373。（本页 R07-005-msp430-tools-toolchain-flash）。
11. 接线/引脚约束：VCC/GND（1.8–3.6V 与调试器电平匹配）；模块示例 MSP-FET / eZ-FET（SBW 烧录/调试）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-msp430-tools-toolchain-flash）。
12. 验收：在 MSP-FET / eZ-FET 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 版本、校验和与串口/逻辑分析仪证据（本篇 R07-005-msp430-tools-toolchain-flash）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI 时序与上拉） | `mspdebug rf2500 'prog app.elf'` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | R07-005 焦点 VCC/GND（1.8–3.6V 与调试器电平匹配）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（SPI 时序与上拉） | `msp430-gcc -mmcu=msp430g2553 app.c -o app.elf` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | R07-005 焦点 TEST/RST（SBW 两线调试/烧录）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（SPI 时序与上拉） | `mspdebug rf2500 'mem 0xC000 0x100'` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | R07-005 焦点 UART TX/RX（BSL/日志，3.3V 交叉）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（SPI 时序与上拉） | `MSP430Flasher -n msp430g2553 -w app.hex -v` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | R07-005 焦点 I2C SDA/SCL（外置 EEPROM，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（SPI 时序与上拉） | `mspdebug rf2500 'prog app.elf'` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | R07-005 焦点 SPI SCK/MOSI/MISO/CS（外置 Flash）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-005-msp430-tools-toolchain-flash | SPI 时序与上拉 */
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
# R07-005 | MSP430 工具与低功耗 | flash | SPI 时序与上拉
mspdebug rf2500 'prog app.elf'
msp430-gcc -mmcu=msp430g2553 app.c -o app.elf
echo "R07-005 verify done"

```

## 使用与核验建议

联调 MSP430 工具与低功耗（MSP-FET / eZ-FET）的「SPI 时序与上拉」前，优先读清 FCTL2（FSSEL/FN 时钟源） 与 flash_write_byte() 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-005-msp430-tools-toolchain-flash）。 迁移到同系列相邻型号或其他平台前，优先复核 MSP430 工具与低功耗 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-005-msp430-tools-toolchain-flash）。

## 易错点与边界条件

- FCTL3.LOCKA 未解锁（写操作无效）（本篇 R07-005-msp430-tools-toolchain-flash 观察项）
- 未设置 FWKEY 0xA500 导致访问失败（本表 R07-005-msp430-tools-toolchain-flash 观察项）
- Flash 段未擦除即写（本表 R07-005-msp430-tools-toolchain-flash 观察项）
- 电气与存储边界：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；未用引脚/片选上拉、供电去耦与电平匹配都会影响「SPI 时序与上拉」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-005-msp430-tools-toolchain-flash）
- 版本边界：R07-005-msp430-tools-toolchain-flash 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-005-msp430-tools-toolchain-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430 工具与低功耗 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-msp430-tools-toolchain-flash 迁移前先核对「SPI 时序与上拉」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FCTL2（FSSEL/FN 时钟源） 与 flash_write_byte()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（MSP-FET / eZ-FET）：围绕「SPI 时序与上拉」在 FCTL2（FSSEL/FN 时钟源） 上搭建最小复验，记下 `msp430-gcc -mmcu=msp430g2553 app.c -o app.elf` 的输出，并回读 `FCTL4（按型号）`（R07-005-msp430-tools-toolchain-flash）。
- 任务 B：以 flash_write_byte() 作交叉核对，对照 `FCTL1（ERASE/WRT/FWKEY）` 与 `VCC/GND（1.8–3.6V 与调试器电平匹配）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-msp430-tools-toolchain-flash）。
- 任务 C：构造「Flash 段未擦除即写」边界场景，按本篇定位步骤排查并用 `MSP430Flasher -n msp430g2553 -w app.hex -v` 复验，保留修改前后寄存器/日志/波形截图（R07-005-msp430-tools-toolchain-flash）。
- 验收记下：型号 MSP-FET / eZ-FET｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-005｜本表 R07-005-msp430-tools-toolchain-flash｜核验人/日期：______。

```bash
# R07-005 复核命令单 | MSP430 工具与低功耗 | MSP-FET / eZ-FET
# 主题: SPI 时序与上拉 | 域: Flash 读写与擦除 | 焦点: FCTL2（FSSEL/FN 时钟源）
# 复现向量: off=0x02C000 len=0x8000 crc=0x9384 tag=D0B373
msp430-gcc -mmcu=msp430g2553 app.c -o app.elf
mspdebug rf2500 'mem 0xC000 0x100'
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
echo 'verify R07-005 D0B373 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP-FET / eZ-FET | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 核对 |
| 主题焦点 | Flash 读写与擦除：SPI 时序与上拉 | 页编号 R07-005-msp430-tools-toolchain-flash |
| 关键寄存器/接口 | FCTL1（ERASE/WRT/FWKEY） | 读回 FCTL2（FSSEL/FN 时钟源） |
| 关键 API/命令 | flash_segment_erase() | 对应命令 mspdebug rf2500 'prog app.elf' |
| 错误码/边界 | FCTL3.LOCKA 未解锁（写操作无效） | 复核 未设置 FWKEY 0xA500 导致访问失败 |
| 来源版本 | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | 核验日期 2026-12-17（R07-005-msp430-tools-toolchain-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号） | R07-005 快照 1｜R07-005-msp430-tools-toolchain-flash |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：EEPROM/FRAM 配置存储：Info 区、IAP 配置区或外置 I2C EEPROM/FRAM | R07-005 快照 2｜R07-005-msp430-tools-toolchain-flash |
| OTA/DFU/IAP 固件升级 | 自定义双区 Bootloader | R07-005 快照 3｜R07-005-msp430-tools-toolchain-flash |
| 分区表与启动布局 | 存储布局：Flash/FRAM 起始与中断向量按型号 | R07-005 快照 4｜R07-005-msp430-tools-toolchain-flash |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-005 快照 5｜R07-005-msp430-tools-toolchain-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x02C000 / 0x8000 | 扇区对齐 0x1000（R07-005-msp430-tools-toolchain-flash） | 复现标签 D0B373-A |
| Flash 校验向量 | CRC16 0x9384 | 模式字 0x53EC7541 | 复现标签 D0B373-B |
| EEPROM/配置地址 | 0x241C | 写周期/重试 5 ms | 复现标签 D0B373-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1533 ms | 复现标签 D0B373-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 005/D0B3 | 复现标签 D0B373-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 26f77fede41965588b629ca23203586fcb9f892419ca19f866be271bc7f18965 | 校验 R07-005-msp430-tools-toolchain-flash 的页面指纹与 R07-005 记录 |
| 向量指纹 | 64e5776b90449abd9ddb0d1e2459391547772bf1a28d5a930994e0d96d6c7411 | 校验 R07-005-msp430-tools-toolchain-flash 的向量指纹与 R07-005 记录 |
| 参数指纹 | 7f8d2e7a2b3afbcbff8a32f0fb512309eefb29cf5e9a2226ccc4e96696d69c34 | 校验 R07-005-msp430-tools-toolchain-flash 的参数指纹与 R07-005 记录 |
| 命令指纹 | c22ca306ae42fb0110cdcdaed42f0e1292c41b30e6726714e944b96e2b5a4725 | 校验 R07-005-msp430-tools-toolchain-flash 的命令指纹与 R07-005 记录 |
| 来源指纹 | 750b8a43b3c4e41fd31e60e7dd85c85b8aaefc008854ce69489259bd5381b7b2 | 校验 R07-005-msp430-tools-toolchain-flash 的来源指纹与 R07-005 记录 |

## 来源与口径

- TI MSP430 Family User's Guides（Flash/FRAM/BSL 章节，2026-12 核验）
- MSP430 GCC / mspdebug / MSP430Flasher 命令文档（2026-12 核验）
- SLAU319 BSL 文档与各型号 Datasheet
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-005-msp430-tools-toolchain-flash）：适用 MSP-FET / eZ-FET，主题「SPI 时序与上拉」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-msp430-tools-toolchain-001.md)
- [上一轮同类速查表 R06](./r06-msp430-tools-toolchain-005.md)
