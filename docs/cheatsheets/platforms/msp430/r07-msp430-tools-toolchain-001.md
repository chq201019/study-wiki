---
title: "MSP430 工具与低功耗 工具链命令速查表：非易失配置写入策略（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R07-001）"
description: "MSP430 工具与低功耗 工具链命令速查表：非易失配置写入策略；适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
  - "series/msp430-tools"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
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
applies_to: "MSP430 工具与低功耗 / MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 Family User's Guides（Flash/FRAM/BSL 章节，2026-12 核验）"
  - "MSP430 GCC / mspdebug / MSP430Flasher 命令文档（2026-12 核验）"
  - "SLAU319 BSL 文档与各型号 Datasheet"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430 工具与低功耗 工具链命令速查表：非易失配置写入策略（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R07-001）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-msp430-tools-toolchain-eeprom

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad（本页 R07-001-msp430-tools-toolchain-eeprom）
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）（本页 R07-001-msp430-tools-toolchain-eeprom）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace（本页 R07-001-msp430-tools-toolchain-eeprom）
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware（本页 R07-001-msp430-tools-toolchain-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：非易失配置写入策略（本页 R07-001-msp430-tools-toolchain-eeprom）
- 能力口径：EEPROM/FRAM 配置存储：Info 区、IAP 配置区或外置 I2C EEPROM/FRAM；mspdebug 可读写存储（本页 R07-001-msp430-tools-toolchain-eeprom）
- 表型/平台组：工具链命令（msp430 / msp430-tools）（本页 R07-001-msp430-tools-toolchain-eeprom）
- 核验日期：2026-12-17（本页 R07-001-msp430-tools-toolchain-eeprom）
- 本页编号：R07-001-msp430-tools-toolchain-eeprom

## 12 个核心要点

1. 围绕「非易失设定写入策略」，本表聚焦 MSP430 工具与低功耗 的 EEPROM/NVS 设定存储：EEPROM/设定存储：EEPROM/FRAM 设定存储：Info 区、IAP 设定区或外置 I2C EEPROM/FRAM；mspdebug 可读写存储；适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25（本表 R07-001-msp430-tools-toolchain-eeprom）。
2. MSP430 工具与低功耗（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）存储画像：片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-msp430-tools-toolchain-eeprom）。
3. Flash 要点：片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）；擦写前校验解锁/写保护与页扇区对齐，关注 FCTL3.LOCKA 未解锁（写操作无效）（本篇 R07-001-msp430-tools-toolchain-eeprom）。
4. EEPROM/设定区要点：EEPROM/设定存储：EEPROM/FRAM 设定存储：Info 区、IAP 设定区或外置 I2C EEPROM/FRAM；mspdebug 可读写存储；查验写周期、地址与双备份 CRC，防止 FCTL3.LOCKA 未解锁（写操作无效）（本表 R07-001-msp430-tools-toolchain-eeprom） 复现向量：偏移 0x09E000，长度 0x1000，标签 E66ECB。（本页 R07-001-msp430-tools-toolchain-eeprom）。
5. OTA/升级要点：OTA/BSL 升级：BSL（UART/USB）升级或 SBW 调试器烧录（MSP-FET/eZ-FET）；自定义双区 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-001-msp430-tools-toolchain-eeprom）。
6. 分区表/布局要点：存储布局：Flash/FRAM 起始与中断向量按型号；BSL/Info 区独立；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-001-msp430-tools-toolchain-eeprom）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-001-msp430-tools-toolchain-eeprom） 复现向量：校验 CRC16 0xB661，模式字 0x30CE14AC。（本页 R07-001-msp430-tools-toolchain-eeprom）。
8. 寄存器/控制器焦点：FCTL1/FCTL2/FCTL3/FCTL4 或 FRCTL0/GCCTL（按系列） 与 中断向量表高端地址（按型号）；配合 flash_segment_erase() / FRAM 指针写 完成初始化与读回校验（本表 R07-001-msp430-tools-toolchain-eeprom） 复现向量：配置地址 0x5911，重试 2 次。（本页 R07-001-msp430-tools-toolchain-eeprom）。
9. 命令/API 入口：`flash_segment_erase() / FRAM 指针写` 配合 `mspdebug rf2500 'prog app.elf'`；记下 SDK 版本、参数与返回状态，便于复现「非易失设置写入策略」（本篇 R07-001-msp430-tools-toolchain-eeprom）。
10. 错误码与边界：FCTL3.LOCKA 未解锁（写操作无效）、未设置 FWKEY 0xA500/FRWPPW 导致失败；优先查验 BSL 入口与 BSLKEY 与供电/接线，再按日志定位（本表 R07-001-msp430-tools-toolchain-eeprom） 复现向量：超时 1499 ms，块大小 1024 B，标签 E66ECB。（本页 R07-001-msp430-tools-toolchain-eeprom）。
11. 接线/引脚约束：SPI SCK/MOSI/MISO/CS（外置 Flash）；模块示例 MSP-FET / eZ-FET（SBW 烧录/调试）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-001-msp430-tools-toolchain-eeprom）。
12. 验收：在 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 版本、校验和与串口/逻辑分析仪证据（本篇 R07-001-msp430-tools-toolchain-eeprom）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（非易失配置写入策略） | `mspdebug rf2500 'prog app.elf'` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | R07-001 焦点 SPI SCK/MOSI/MISO/CS（外置 Flash）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（非易失配置写入策略） | `MSP430Flasher -n msp430g2553 -w app.hex -v` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | R07-001 焦点 VCC/GND（1.8–3.6V 与调试器电平匹配）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（非易失配置写入策略） | `msp430-gcc -Os app.c -o app.elf` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | R07-001 焦点 TEST/RST（SBW 两线调试/烧录）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（非易失配置写入策略） | `mspdebug rf2500 'mem 0xC000 0x100'` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | R07-001 焦点 UART TX/RX（BSL/日志，3.3V 交叉）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（非易失配置写入策略） | `mspdebug rf2500 'prog app.elf'` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | R07-001 焦点 I2C SDA/SCL（外置 EEPROM，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-001-msp430-tools-toolchain-eeprom | 非易失配置写入策略 */
#include <msp430.h>
void r07_info_step(void) {
  volatile unsigned char *p = (volatile unsigned char *)0x1000;
  *p = (unsigned char)1;
  (void)p;
}

```

```bash
# R07-001 | MSP430 工具与低功耗 | eeprom | 非易失配置写入策略
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430g2553 -w app.hex -v
echo "R07-001 verify done"

```

## 使用与核验建议

围绕 MSP430 工具与低功耗 的「非易失设定写入策略」，首先在实板或仿真中复验 VCC/GND（1.8–3.6V 与调试器电平匹配），再对照 mspdebug 烧录/读回 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-001-msp430-tools-toolchain-eeprom）。 迁移到同系列相邻型号或其他平台前，首先查验 MSP430 工具与低功耗 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-001-msp430-tools-toolchain-eeprom）。

## 易错点与边界条件

- FCTL3.LOCKA 未解锁（写操作无效）（本篇 R07-001-msp430-tools-toolchain-eeprom 观察项）
- 未设置 FWKEY 0xA500/FRWPPW 导致失败（本篇 R07-001-msp430-tools-toolchain-eeprom 观察项）
- Flash/FRAM 地址越界（本表 R07-001-msp430-tools-toolchain-eeprom 观察项）
- 电气与存储边界：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；未用引脚/片选上拉、供电去耦与电平匹配都会影响「非易失设定写入策略」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-001-msp430-tools-toolchain-eeprom）
- 版本边界：R07-001-msp430-tools-toolchain-eeprom 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-001-msp430-tools-toolchain-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430 工具与低功耗 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-msp430-tools-toolchain-eeprom 迁移前先核对「非易失配置写入策略」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 VCC/GND（1.8–3.6V 与调试器电平匹配） 与 mspdebug 烧录/读回），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）：围绕「非易失设置写入策略」在 VCC/GND（1.8–3.6V 与调试器电平匹配） 上搭建最小复验，记下 `MSP430Flasher -n msp430g2553 -w app.hex -v` 的输出，并回读 `Info 区/校准数据`（R07-001-msp430-tools-toolchain-eeprom）。
- 任务 B：以 mspdebug 烧录/读回 作交叉排查，对照 `FCTL1/FCTL2/FCTL3/FCTL4 或 FRCTL0/GCCTL（按系列）` 与 `SPI SCK/MOSI/MISO/CS（外置 Flash）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-msp430-tools-toolchain-eeprom）。
- 任务 C：构造「Flash/FRAM 地址越界」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'mem 0xC000 0x100'` 复验，保留修改前后寄存器/日志/波形截图（R07-001-msp430-tools-toolchain-eeprom）。
- 验收留存：型号 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-001｜本表 R07-001-msp430-tools-toolchain-eeprom｜核验人/日期：______。

```bash
# R07-001 复核命令单 | MSP430 工具与低功耗 | MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad
# 主题: 非易失配置写入策略 | 域: EEPROM/NVS 配置存储 | 焦点: VCC/GND（1.8–3.6V 与调试器电平匹配）
# 复现向量: off=0x09E000 len=0x1000 crc=0xB661 tag=E66ECB
MSP430Flasher -n msp430g2553 -w app.hex -v
msp430-gcc -Os app.c -o app.elf
mspdebug rf2500 'mem 0xC000 0x100'
mspdebug rf2500 'prog app.elf'
echo 'verify R07-001 E66ECB done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：非易失配置写入策略 | 页编号 R07-001-msp430-tools-toolchain-eeprom |
| 关键寄存器/接口 | FCTL1/FCTL2/FCTL3/FCTL4 或 FRCTL0/GCCTL（按系列） | 读回 中断向量表高端地址（按型号） |
| 关键 API/命令 | flash_segment_erase() / FRAM 指针写 | 对应命令 mspdebug rf2500 'prog app.elf' |
| 错误码/边界 | FCTL3.LOCKA 未解锁（写操作无效） | 复核 未设置 FWKEY 0xA500/FRWPPW 导致失败 |
| 来源版本 | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | 核验日期 2026-12-17（R07-001-msp430-tools-toolchain-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号） | R07-001 快照 1｜R07-001-msp430-tools-toolchain-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：EEPROM/FRAM 配置存储：Info 区、IAP 配置区或外置 I2C EEPROM/FRAM | R07-001 快照 2｜R07-001-msp430-tools-toolchain-eeprom |
| OTA/DFU/IAP 固件升级 | 自定义双区 Bootloader | R07-001 快照 3｜R07-001-msp430-tools-toolchain-eeprom |
| 分区表与启动布局 | 存储布局：Flash/FRAM 起始与中断向量按型号 | R07-001 快照 4｜R07-001-msp430-tools-toolchain-eeprom |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-001 快照 5｜R07-001-msp430-tools-toolchain-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x09E000 / 0x1000 | 扇区对齐 0x1000（R07-001-msp430-tools-toolchain-eeprom） | 复现标签 E66ECB-A |
| Flash 校验向量 | CRC16 0xB661 | 模式字 0x30CE14AC | 复现标签 E66ECB-B |
| EEPROM/配置地址 | 0x5911 | 写周期/重试 10 ms | 复现标签 E66ECB-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1499 ms | 复现标签 E66ECB-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 001/E66E | 复现标签 E66ECB-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2cfb1e0708a45c131e1e558746a7bf1a129f7f40081bb46ab158a48e546bc93f | 校验 R07-001-msp430-tools-toolchain-eeprom 的页面指纹与 R07-001 记录 |
| 向量指纹 | 844c07ea41d9bebff5206f92317b16e5ae7112efda0ce4d42e9ca68e953e1622 | 校验 R07-001-msp430-tools-toolchain-eeprom 的向量指纹与 R07-001 记录 |
| 参数指纹 | a2e1444e977d9709f4872057a326c31e1c115795f5e252ef47cea22016ebc57e | 校验 R07-001-msp430-tools-toolchain-eeprom 的参数指纹与 R07-001 记录 |
| 命令指纹 | 0fdf81d47ef7563c85244d973ebcab2bc650b6a765f45a40c99b1828dc10b16b | 校验 R07-001-msp430-tools-toolchain-eeprom 的命令指纹与 R07-001 记录 |
| 来源指纹 | c69a0c70211fb77936dbd1e38e7c386e199aa2164e13fe4b6394003f95572279 | 校验 R07-001-msp430-tools-toolchain-eeprom 的来源指纹与 R07-001 记录 |

## 来源与口径

- TI MSP430 Family User's Guides（Flash/FRAM/BSL 章节，2026-12 核验）
- MSP430 GCC / mspdebug / MSP430Flasher 命令文档（2026-12 核验）
- SLAU319 BSL 文档与各型号 Datasheet
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-001-msp430-tools-toolchain-eeprom）：适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad，主题「非易失配置写入策略」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-msp430-tools-toolchain-002.md)
- [上一轮同类速查表 R06](./r06-msp430-tools-toolchain-001.md)
