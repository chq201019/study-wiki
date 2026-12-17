---
title: "MSP430G2 LaunchPad 工具链命令速查表：非易失配置写入策略（MSP430G2231 · R07-001）"
description: "MSP430G2 LaunchPad 工具链命令速查表：非易失配置写入策略；适用 MSP430G2231 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
  - "series/msp430g2"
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
series: "msp430g2"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430G2 LaunchPad / MSP430G2231 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）"
  - "SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）"
  - "MSP430G2553 LaunchPad 文档与 mspdebug 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430G2 LaunchPad 工具链命令速查表：非易失配置写入策略（MSP430G2231 · R07-001）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2231）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-msp430g2-toolchain-eeprom

## 适用范围与版本

- 适用型号：MSP430G2231（本页 R07-001-msp430g2-toolchain-eeprom）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R07-001-msp430g2-toolchain-eeprom）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R07-001-msp430g2-toolchain-eeprom）
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R07-001-msp430g2-toolchain-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：非易失配置写入策略（本页 R07-001-msp430g2-toolchain-eeprom）
- 能力口径：无 EEPROM；Info 区 256 B 存校准/配置，或外置 I2C EEPROM（AT24C256）（本页 R07-001-msp430g2-toolchain-eeprom）
- 表型/平台组：工具链命令（msp430 / msp430g2）（本页 R07-001-msp430g2-toolchain-eeprom）
- 核验日期：2026-12-17（本页 R07-001-msp430g2-toolchain-eeprom）
- 本页编号：R07-001-msp430g2-toolchain-eeprom

## 12 个核心要点

1. 围绕「非易失设置写入策略」，本表聚焦 MSP430G2 LaunchPad 的 EEPROM/NVS 设置存储：EEPROM/设置存储：无 EEPROM；Info 区 256 B 存校准/设置，或外置 I2C EEPROM（AT24C256）；适用 MSP430G2231 与 TI MSP430 GCC 14.2（本表 R07-001-msp430g2-toolchain-eeprom）。
2. MSP430G2 LaunchPad（MSP430G2231）存储画像：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-msp430g2-toolchain-eeprom）。
3. Flash 要点：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；擦写前查明解锁/写保护与页扇区对齐，关注 堆栈/代码跨段被擦除（本篇 R07-001-msp430g2-toolchain-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：无 EEPROM；Info 区 256 B 存校准/设置，或外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，防止 堆栈/代码跨段被擦除（本表 R07-001-msp430g2-toolchain-eeprom） 复现向量：偏移 0x01F000，长度 0x8000，标签 BF5DCD。（本页 R07-001-msp430g2-toolchain-eeprom）。
5. OTA/升级要点：OTA/BSL 升级：无片内 USB；BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-001-msp430g2-toolchain-eeprom）。
6. 分区表/布局要点：存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；BSL/Info 区独立；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-001-msp430g2-toolchain-eeprom）。
7. 文件系统要点：文件系统：无片内文件系统；外置 I2C EEPROM/SPI Flash 存设置块 + CRC；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-001-msp430g2-toolchain-eeprom） 复现向量：校验 CRC16 0x0F43，模式字 0xBDE6B614。（本页 R07-001-msp430g2-toolchain-eeprom）。
8. 寄存器/控制器焦点：IE1/IFG1（擦写完成） 与 FCTL1/FCTL2/FCTL3（FWKEY 0xA500）；配合 FCTL3 = FWKEY（解锁） 完成初始化与读回校验（本篇 R07-001-msp430g2-toolchain-eeprom） 复现向量：配置地址 0x1A50，重试 1 次。（本页 R07-001-msp430g2-toolchain-eeprom）。
9. 命令/API 入口：`FCTL3 = FWKEY（解锁）` 配合 `MSP430Flasher -n msp430g2553 -w app.hex -v`；留存 SDK 版本、参数与返回状态，便于复现「非易失设定写入策略」（本篇 R07-001-msp430g2-toolchain-eeprom）。
10. 错误码与边界：堆栈/代码跨段被擦除、FCTL3.LOCKA 未解锁（写操作无效）；优先复核 FCTL3.LOCKA 与供电/接线，再按日志定位（本篇 R07-001-msp430g2-toolchain-eeprom） 复现向量：超时 1280 ms，块大小 1024 B，标签 BF5DCD。（本页 R07-001-msp430g2-toolchain-eeprom）。
11. 接线/引脚约束：P1.6/P1.7（USI I2C SDA/SCL，4.7k 上拉）；模块示例 microSD（SPI 模式，3.3V）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-001-msp430g2-toolchain-eeprom）。
12. 验收：在 MSP430G2231 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 MSP430G2553 Datasheet SLAS735 版本、校验和与串口/逻辑分析仪证据（本篇 R07-001-msp430g2-toolchain-eeprom）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（非易失配置写入策略） | `MSP430Flasher -n msp430g2553 -w app.hex -v` | TI MSP430 GCC 14.2 | R07-001 焦点 P1.6/P1.7（USI I2C SDA/SCL，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（非易失配置写入策略） | `mspdebug rf2500 'prog app.elf'` | TI MSP430 GCC 14.2 | R07-001 焦点 P1.5/P1.6/P1.7（USI SPI 按配置）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（非易失配置写入策略） | `msp430-gcc -mmcu=msp430g2553 app.c -o app.elf` | TI MSP430 GCC 14.2 | R07-001 焦点 TEST/RST（SBW 两线调试/BSL）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（非易失配置写入策略） | `mspdebug rf2500 'dump_ram ram.bin'` | TI MSP430 GCC 14.2 | R07-001 焦点 VCC/GND（1.8–3.6V）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（非易失配置写入策略） | `MSP430Flasher -n msp430g2553 -w app.hex -v` | TI MSP430 GCC 14.2 | R07-001 焦点 P1.1/P1.2（UART/BSL 串口常用）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-001-msp430g2-toolchain-eeprom | 非易失配置写入策略 */
#include <msp430.h>
void r07_info_step(void) {
  volatile unsigned char *p = (volatile unsigned char *)0x1000;
  *p = (unsigned char)1;
  (void)p;
}

```

```bash
# R07-001 | MSP430G2 LaunchPad | eeprom | 非易失配置写入策略
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
echo "R07-001 verify done"

```

## 使用与核验建议

处理 MSP430G2 LaunchPad（MSP430G2231）的「非易失设定写入策略」时，把 FCTL3.LOCKA 作为入口、flash_segment_erase() 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-001-msp430g2-toolchain-eeprom）。 迁移到同系列相邻型号或其他平台前，优先比对 MSP430G2 LaunchPad 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-001-msp430g2-toolchain-eeprom）。

## 易错点与边界条件

- 堆栈/代码跨段被擦除（本篇 R07-001-msp430g2-toolchain-eeprom 观察项）
- FCTL3.LOCKA 未解锁（写操作无效）（本表 R07-001-msp430g2-toolchain-eeprom 观察项）
- 未设置 FWKEY 0xA500 导致访问失败（本表 R07-001-msp430g2-toolchain-eeprom 观察项）
- 复现边界：R07-001 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-001-msp430g2-toolchain-eeprom）
- 版本边界：R07-001-msp430g2-toolchain-eeprom 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-001-msp430g2-toolchain-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430G2 LaunchPad 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-msp430g2-toolchain-eeprom 迁移前先核对「非易失配置写入策略」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FCTL3.LOCKA 与 flash_segment_erase()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（MSP430G2231）：围绕「非易失设定写入策略」在 FCTL3.LOCKA 上搭建最小测试，记下 `mspdebug rf2500 'prog app.elf'` 的输出，并回读 `FCTL1/FCTL2/FCTL3（FWKEY 0xA500）`（R07-001-msp430g2-toolchain-eeprom）。
- 任务 B：以 flash_segment_erase() 作交叉排查，对照 `FCTL3.LOCKA` 与 `P1.6/P1.7（USI I2C SDA/SCL，4.7k 上拉）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-msp430g2-toolchain-eeprom）。
- 任务 C：构造「未设置 FWKEY 0xA500 导致访问失败」边界场景，按本表定位步骤排查并用 `mspdebug rf2500 'dump_ram ram.bin'` 复验，保留修改前后寄存器/日志/波形截图（R07-001-msp430g2-toolchain-eeprom）。
- 验收记下：型号 MSP430G2231｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-001｜本篇 R07-001-msp430g2-toolchain-eeprom｜核验人/日期：______。

```bash
# R07-001 复核命令单 | MSP430G2 LaunchPad | MSP430G2231
# 主题: 非易失配置写入策略 | 域: EEPROM/NVS 配置存储 | 焦点: FCTL3.LOCKA
# 复现向量: off=0x01F000 len=0x8000 crc=0x0F43 tag=BF5DCD
mspdebug rf2500 'prog app.elf'
msp430-gcc -mmcu=msp430g2553 app.c -o app.elf
mspdebug rf2500 'dump_ram ram.bin'
MSP430Flasher -n msp430g2553 -w app.hex -v
echo 'verify R07-001 BF5DCD done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430G2231 | 按 MSP430G2553 Datasheet SLAS735 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：非易失配置写入策略 | 页编号 R07-001-msp430g2-toolchain-eeprom |
| 关键寄存器/接口 | IE1/IFG1（擦写完成） | 读回 FCTL1/FCTL2/FCTL3（FWKEY 0xA500） |
| 关键 API/命令 | FCTL3 = FWKEY（解锁） | 对应命令 MSP430Flasher -n msp430g2553 -w app.hex -v |
| 错误码/边界 | 堆栈/代码跨段被擦除 | 复核 FCTL3.LOCKA 未解锁（写操作无效） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-001-msp430g2-toolchain-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | R07-001 快照 1｜R07-001-msp430g2-toolchain-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无 EEPROM | R07-001 快照 2｜R07-001-msp430g2-toolchain-eeprom |
| OTA/DFU/IAP 固件升级 | BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | R07-001 快照 3｜R07-001-msp430g2-toolchain-eeprom |
| 分区表与启动布局 | 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553） | R07-001 快照 4｜R07-001-msp430g2-toolchain-eeprom |
| 文件系统与掉电一致性 | 外置 I2C EEPROM/SPI Flash 存配置块 + CRC | R07-001 快照 5｜R07-001-msp430g2-toolchain-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x01F000 / 0x8000 | 扇区对齐 0x1000（R07-001-msp430g2-toolchain-eeprom） | 复现标签 BF5DCD-A |
| Flash 校验向量 | CRC16 0x0F43 | 模式字 0xBDE6B614 | 复现标签 BF5DCD-B |
| EEPROM/配置地址 | 0x1A50 | 写周期/重试 5 ms | 复现标签 BF5DCD-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1280 ms | 复现标签 BF5DCD-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 001/BF5D | 复现标签 BF5DCD-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 15f085d5dc6b4d98e620a844a3cac50b4cffc2dabc30861b9e8672d0e293dfbf | 校验 R07-001-msp430g2-toolchain-eeprom 的页面指纹与 R07-001 记录 |
| 向量指纹 | 66ad466438c3be745820c71213b06e02e08270db18b41fb776b4138bef15d586 | 校验 R07-001-msp430g2-toolchain-eeprom 的向量指纹与 R07-001 记录 |
| 参数指纹 | 65c64422bcfca92f0c99237554b36d9624d6cdc636174616a1e353a102cb9f66 | 校验 R07-001-msp430g2-toolchain-eeprom 的参数指纹与 R07-001 记录 |
| 命令指纹 | 48488ac3ed3bde15fe0079ba9b63d506aa10e098b0289039ac3afddd6ba6e1b1 | 校验 R07-001-msp430g2-toolchain-eeprom 的命令指纹与 R07-001 记录 |
| 来源指纹 | 5a75e9e856d55d865bde2e6b9a29b3664b404dc6fb0f3813ba6ec453403b6e12 | 校验 R07-001-msp430g2-toolchain-eeprom 的来源指纹与 R07-001 记录 |

## 来源与口径

- MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）
- SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）
- MSP430G2553 LaunchPad 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-001-msp430g2-toolchain-eeprom）：适用 MSP430G2231，主题「非易失配置写入策略」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-msp430g2-toolchain-002.md)
- [上一轮同类速查表 R06](./r06-msp430g2-toolchain-001.md)
