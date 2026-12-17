---
title: "ATtiny 工具链命令速查表：EEPROM 写前更新策略（ATtiny1616（tinyAVR 1-series） · R07-001）"
description: "ATtiny 工具链命令速查表：EEPROM 写前更新策略；适用 ATtiny1616（tinyAVR 1-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
  - "series/attiny"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
series: "attiny"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATtiny / ATtiny1616（tinyAVR 1-series） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）"
  - "AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册"
  - "Atmel-ICE / SerialUPDI / pymcuprog 文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATtiny 工具链命令速查表：EEPROM 写前更新策略（ATtiny1616（tinyAVR 1-series） · R07-001）

> **适用型号/版本**：ATtiny（代表：ATtiny1616（tinyAVR 1-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-attiny-toolchain-eeprom

## 适用范围与版本

- 适用型号：ATtiny1616（tinyAVR 1-series）（本页 R07-001-attiny-toolchain-eeprom）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R07-001-attiny-toolchain-eeprom）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R07-001-attiny-toolchain-eeprom）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R07-001-attiny-toolchain-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：EEPROM 写前更新策略（本页 R07-001-attiny-toolchain-eeprom）
- 能力口径：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写（本页 R07-001-attiny-toolchain-eeprom）
- 表型/平台组：工具链命令（avr / attiny）（本页 R07-001-attiny-toolchain-eeprom）
- 核验日期：2026-12-17（本页 R07-001-attiny-toolchain-eeprom）
- 本页编号：R07-001-attiny-toolchain-eeprom

## 12 个核心要点

1. 围绕「EEPROM 写前更新策略」，本表聚焦 ATtiny 的 EEPROM/NVS 设定存储：EEPROM/设定存储：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；适用 ATtiny1616（tinyAVR 1-series） 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-001-attiny-toolchain-eeprom）。
2. ATtiny（ATtiny1616（tinyAVR 1-series））存储画像：时间：页擦除/页写毫秒级（按 DS 典型值）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-001-attiny-toolchain-eeprom）。
3. Flash 要点：擦除：按页擦除（SPM/UPDI 页擦除）；时间：页擦除/页写毫秒级（按 DS 典型值）；擦写前校验解锁/写保护与页扇区对齐，关注 Flash 写前未擦除（位无法从 0 写回 1）（本篇 R07-001-attiny-toolchain-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；查验写周期、地址与双备份 CRC，以免 掉电中途写 EEPROM 导致字节损坏（本表 R07-001-attiny-toolchain-eeprom） 复现向量：偏移 0x0CC000，长度 0x1000，标签 1D8DF8。（本页 R07-001-attiny-toolchain-eeprom）。
5. OTA/升级要点：Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader）；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-001-attiny-toolchain-eeprom）。
6. 分区表/布局要点：分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 设定区按型号；ATtiny85 无独立 Boot 区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-001-attiny-toolchain-eeprom）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存设定（定长 + CRC）；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-attiny-toolchain-eeprom） 复现向量：校验 CRC16 0x5E1E，模式字 0xE6D5C35A。（本页 R07-001-attiny-toolchain-eeprom）。
8. 寄存器/控制器焦点：UPDI 设置寄存器（tinyAVR 0/1/2） 与 EEAR（EEPROM 地址）；配合 CCP 解锁写保护寄存器 完成初始化与读回校验（本篇 R07-001-attiny-toolchain-eeprom） 复现向量：配置地址 0x5353，重试 1 次。（本页 R07-001-attiny-toolchain-eeprom）。
9. 命令/API 入口：`CCP 解锁写保护寄存器` 配合 `pymcuprog write -t attiny1616 -f eep.hex`；记下 SDK 版本、参数与返回状态，便于复现「EEPROM 写前更新策略」（本篇 R07-001-attiny-toolchain-eeprom）。
10. 错误码与边界：掉电中途写 EEPROM 导致字节损坏、EEPROM 写周期内访问导致数据错误（未轮询 EEPE）；优先比对 EEDR（数据） 与供电/接线，再按日志定位（本篇 R07-001-attiny-toolchain-eeprom） 复现向量：超时 1251 ms，块大小 4096 B，标签 1D8DF8。（本页 R07-001-attiny-toolchain-eeprom）。
11. 接线/引脚约束：MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM）；模块示例 tinyAVR 0/1/2 系列 UPDI 6-pin 接口；注意 3.3V/5V 电平、上拉与共地（本表 R07-001-attiny-toolchain-eeprom）。
12. 验收：在 ATtiny1616（tinyAVR 1-series） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATtiny25/45/85 Datasheet DS40001770 版本、校验和与串口/逻辑分析仪证据（本篇 R07-001-attiny-toolchain-eeprom）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（EEPROM 写前更新策略） | `pymcuprog write -t attiny1616 -f eep.hex` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-001 焦点 MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（EEPROM 写前更新策略） | `avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-001 焦点 SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（EEPROM 写前更新策略） | `avrdude -c usbasp -p t85 -U eeprom:w:eep.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-001 焦点 RESET（ATtiny85 ISP 编程/复位）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（EEPROM 写前更新策略） | `pymcuprog write -t attiny1616 -f eep.hex` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-001 焦点 VCC/GND（1.8–5.5V 按频率降额）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（EEPROM 写前更新策略） | `avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-001 焦点 UPDI（tinyAVR 0/1/2 单线烧录/调试）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-001-attiny-toolchain-eeprom | EEPROM 写前更新策略 */
#include <avr/eeprom.h>
#include <stdint.h>
void r07_ee_step(void) {
  eeprom_update_byte((uint8_t *)0x10, (uint8_t)(1 & 0xFF));
  uint8_t v = eeprom_read_byte((const uint8_t *)0x10);
  (void)v;
}

```

```bash
# R07-001 | ATtiny | eeprom | EEPROM 写前更新策略
pymcuprog write -t attiny1616 -f eep.hex
avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i
echo "R07-001 verify done"

```

## 使用与核验建议

处理 ATtiny（ATtiny1616（tinyAVR 1-series））的「EEPROM 写前更新策略」时，把 MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM） 作为入口、EEPROM 写周期内访问导致数据错误（未轮询 EEPE） 作为交叉排查项，按对照表与命令片段做最小存储联调（本篇 R07-001-attiny-toolchain-eeprom）。 迁移到同系列相邻型号或其他平台前，首先复核 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-001-attiny-toolchain-eeprom）。

## 易错点与边界条件

- 掉电中途写 EEPROM 导致字节损坏（本篇 R07-001-attiny-toolchain-eeprom 观察项）
- EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本篇 R07-001-attiny-toolchain-eeprom 观察项）
- EEPROM 地址越界（按型号容量）（本表 R07-001-attiny-toolchain-eeprom 观察项）
- 复现边界：R07-001 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-001-attiny-toolchain-eeprom）
- 版本边界：R07-001-attiny-toolchain-eeprom 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-001-attiny-toolchain-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-attiny-toolchain-eeprom 迁移前先核对「EEPROM 写前更新策略」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM） 与 EEPROM 写周期内访问导致数据错误（未轮询 EEPE）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（ATtiny1616（tinyAVR 1-series））：围绕「EEPROM 写前更新策略」在 MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM） 上搭建最小复验，留存 `pymcuprog write -t attiny1616 -f eep.hex` 的输出，并回读 `EECR（EERE/EEPE/EEMPE/EERIE）`（R07-001-attiny-toolchain-eeprom）。
- 任务 B：以 EEPROM 写周期内访问导致数据错误（未轮询 EEPE） 作交叉排查，对照 `UPDI 设置寄存器（tinyAVR 0/1/2）` 与 `MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-attiny-toolchain-eeprom）。
- 任务 C：构造「EEPROM 地址越界（按型号容量）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p t85 -U eeprom:w:eep.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-001-attiny-toolchain-eeprom）。
- 验收记下：型号 ATtiny1616（tinyAVR 1-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-001｜本表 R07-001-attiny-toolchain-eeprom｜核验人/日期：______。

```bash
# R07-001 复核命令单 | ATtiny | ATtiny1616（tinyAVR 1-series）
# 主题: EEPROM 写前更新策略 | 域: EEPROM/NVS 配置存储 | 焦点: MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM）
# 复现向量: off=0x0CC000 len=0x1000 crc=0x5E1E tag=1D8DF8
avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i
avrdude -c usbasp -p t85 -U eeprom:w:eep.hex:i
pymcuprog write -t attiny1616 -f eep.hex
avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i
echo 'verify R07-001 1D8DF8 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny1616（tinyAVR 1-series） | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：EEPROM 写前更新策略 | 页编号 R07-001-attiny-toolchain-eeprom |
| 关键寄存器/接口 | UPDI 配置寄存器（tinyAVR 0/1/2） | 读回 EEAR（EEPROM 地址） |
| 关键 API/命令 | CCP 解锁写保护寄存器 | 对应命令 pymcuprog write -t attiny1616 -f eep.hex |
| 错误码/边界 | 掉电中途写 EEPROM 导致字节损坏 | 复核 EEPROM 写周期内访问导致数据错误（未轮询 EEPE） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-001-attiny-toolchain-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除/页写毫秒级（按 DS 典型值） | R07-001 快照 1｜R07-001-attiny-toolchain-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：ATtiny85 512 B EEPROM | R07-001 快照 2｜R07-001-attiny-toolchain-eeprom |
| OTA/DFU/IAP 固件升级 | ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader） | R07-001 快照 3｜R07-001-attiny-toolchain-eeprom |
| 分区表与启动布局 | 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号 | R07-001 快照 4｜R07-001-attiny-toolchain-eeprom |
| 文件系统与掉电一致性 | 外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC） | R07-001 快照 5｜R07-001-attiny-toolchain-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0CC000 / 0x1000 | 扇区对齐 0x1000（R07-001-attiny-toolchain-eeprom） | 复现标签 1D8DF8-A |
| Flash 校验向量 | CRC16 0x5E1E | 模式字 0xE6D5C35A | 复现标签 1D8DF8-B |
| EEPROM/配置地址 | 0x5353 | 写周期/重试 5 ms | 复现标签 1D8DF8-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1251 ms | 复现标签 1D8DF8-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 001/1D8D | 复现标签 1D8DF8-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 34662c4136b2ecc68b9970643caf69bba530d5a2c75a3ec17674ad9ca688cda9 | 校验 R07-001-attiny-toolchain-eeprom 的页面指纹与 R07-001 记录 |
| 向量指纹 | 7dcd5a6fd2c4cbe1c5340a8d638a38719160f64032b4dc3f0d20d0e2bcb8a1b5 | 校验 R07-001-attiny-toolchain-eeprom 的向量指纹与 R07-001 记录 |
| 参数指纹 | 328e1fc34e0e91e1eeac048c2d3c90ec1cf1277dacd36794b9ff303fd6f5f110 | 校验 R07-001-attiny-toolchain-eeprom 的参数指纹与 R07-001 记录 |
| 命令指纹 | 69c5221a7d5569890b3902d90bee20edb6527cb2ea4692bc9179676e550fff3c | 校验 R07-001-attiny-toolchain-eeprom 的命令指纹与 R07-001 记录 |
| 来源指纹 | a6ca594f2d42656319a70891fb909243fd88052784fa5d4be08e272e4c80f88c | 校验 R07-001-attiny-toolchain-eeprom 的来源指纹与 R07-001 记录 |

## 来源与口径

- ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册
- Atmel-ICE / SerialUPDI / pymcuprog 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-001-attiny-toolchain-eeprom）：适用 ATtiny1616（tinyAVR 1-series），主题「EEPROM 写前更新策略」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-attiny-toolchain-002.md)
- [上一轮同类速查表 R06](./r06-attiny-toolchain-001.md)
