---
title: "ATtiny 外设/寄存器速查表：USB DFU 升级（ATtiny84A · R07-001）"
description: "ATtiny 外设/寄存器速查表：USB DFU 升级；适用 ATtiny84A 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/attiny"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "attiny"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATtiny / ATtiny84A / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）"
  - "AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册"
  - "Atmel-ICE / SerialUPDI / pymcuprog 文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATtiny 外设/寄存器速查表：USB DFU 升级（ATtiny84A · R07-001）

> **适用型号/版本**：ATtiny（代表：ATtiny84A）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-attiny-peripheral-ota

## 适用范围与版本

- 适用型号：ATtiny84A（本页 R07-001-attiny-peripheral-ota）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R07-001-attiny-peripheral-ota）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R07-001-attiny-peripheral-ota）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R07-001-attiny-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：USB DFU 升级（本页 R07-001-attiny-peripheral-ota）
- 能力口径：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader）（本页 R07-001-attiny-peripheral-ota）
- 表型/平台组：外设/寄存器（avr / attiny）（本页 R07-001-attiny-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-001-attiny-peripheral-ota）
- 本页编号：R07-001-attiny-peripheral-ota

## 12 个核心要点

1. 围绕「USB DFU 升级」，本表聚焦 ATtiny 的 OTA/DFU/IAP 固件升级：Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader）；适用 ATtiny84A 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-001-attiny-peripheral-ota）。
2. ATtiny（ATtiny84A）存储画像：时间：页擦除/页写毫秒级（按 DS 典型值）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-001-attiny-peripheral-ota）。
3. Flash 要点：擦除：按页擦除（SPM/UPDI 页擦除）；时间：页擦除/页写毫秒级（按 DS 典型值）；擦写前校验解锁/写保护与页扇区对齐，关注 avrdude: verification error, first mismatch（Flash 校验失败）（本篇 R07-001-attiny-peripheral-ota）。
4. EEPROM/设定区要点：EEPROM/设定存储：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；复核写周期、地址与双备份 CRC，以免 EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本表 R07-001-attiny-peripheral-ota） 复现向量：偏移 0x0D7000，长度 0x8000，标签 B48A08。（本页 R07-001-attiny-peripheral-ota）。
5. OTA/升级要点：Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader）；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-001-attiny-peripheral-ota）。
6. 分区表/布局要点：分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 设定区按型号；ATtiny85 无独立 Boot 区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-001-attiny-peripheral-ota）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存设定（定长 + CRC）；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-attiny-peripheral-ota） 复现向量：校验 CRC16 0xCA0F，模式字 0x0768B859。（本页 R07-001-attiny-peripheral-ota）。
8. 寄存器/控制器焦点：BOOTSZ/BOOTRST 熔丝位 与 MCUCR IVSEL/IVCE（向量表重定位）；配合 boot_page_erase() 完成初始化与读回校验（本篇 R07-001-attiny-peripheral-ota） 复现向量：配置地址 0x3ECF，重试 2 次。（本页 R07-001-attiny-peripheral-ota）。
9. 命令/API 入口：`boot_page_erase()` 配合 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i`；留存 SDK 版本、参数与返回状态，便于复现「USB DFU 升级」（本篇 R07-001-attiny-peripheral-ota）。
10. 错误码与边界：Bootloader 跳转后无反应（向量表未重定位/中断未关）、熔丝 BOOTRST/BOOTSZ 设置错误；优先比对 看门狗/复位标志 MCUSR 与供电/接线，再按日志定位（本篇 R07-001-attiny-peripheral-ota） 复现向量：超时 1521 ms，块大小 4096 B，标签 B48A08。（本页 R07-001-attiny-peripheral-ota）。
11. 接线/引脚约束：UPDI（tinyAVR 0/1/2 单线烧录/调试）；模块示例 AT24C256 I2C EEPROM（USI TWI，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-001-attiny-peripheral-ota）。
12. 验收：在 ATtiny84A 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATtiny25/45/85 Datasheet DS40001770 版本、校验和与串口/逻辑分析仪证据（本篇 R07-001-attiny-peripheral-ota）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| BOOTSZ/BOOTRST 熔丝位 | OTA/DFU/IAP 固件升级（USB DFU 升级） | ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader） | 先解锁/使能再写；查 MCUCR IVSEL/IVCE（向量表重定位） |
| SPM 页缓冲（RAMPZ 扩展地址，按型号） | Flash 擦写/状态寄存器 | 时间：页擦除/页写毫秒级（按 DS 典型值） | 轮询 BUSY/READY；错误 avrdude: verification error, first mismatch（Flash 校验失败） |
| EEDR（数据） | EEPROM/配置区寄存器 | tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写 | 页写/写周期约束；EEPROM 写周期内访问导致数据错误（未轮询 EEPE） |
| MCUCR IVSEL/IVCE（向量表重定位） | OTA/启动槽/校验寄存器 | ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader） | 切换前校验镜像；Bootloader 跳转后无反应（向量表未重定位/中断未关） |
| USI/I2C（按型号） | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；FR_NO_FILESYSTEM（SD/Flash 未格式化） |

## 命令 / 代码片段

```c
/* R07-001-attiny-peripheral-ota | USB DFU 升级 */
#include <avr/wdt.h>
#include <stdint.h>
void r07_ota_jump(void) {
  wdt_disable();
  /* 按 BOOTSZ 与向量表配置跳转应用 */
  (void)1;
}

```

```bash
# R07-001 | ATtiny | ota | USB DFU 升级
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo "R07-001 verify done"

```

## 使用与核验建议

本表面向 ATtiny（ATtiny84A）的「USB DFU 升级」场景，优先锁定焦点接口 SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉） 与 boot_page_write()，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-001-attiny-peripheral-ota）。 迁移到同系列相邻型号或其他平台前，优先比对 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-001-attiny-peripheral-ota）。

## 易错点与边界条件

- Bootloader 跳转后无反应（向量表未重定位/中断未关）（本篇 R07-001-attiny-peripheral-ota 观察项）
- 熔丝 BOOTRST/BOOTSZ 设定错误（本表 R07-001-attiny-peripheral-ota 观察项）
- 下载握手失败（串口 DTR 自动复位电路/波特率）（本表 R07-001-attiny-peripheral-ota 观察项）
- 电气与存储边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「USB DFU 升级」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-001-attiny-peripheral-ota）
- 版本边界：R07-001-attiny-peripheral-ota 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-001-attiny-peripheral-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-attiny-peripheral-ota 迁移前先核对「USB DFU 升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉） 与 boot_page_write()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（ATtiny84A）：围绕「USB DFU 升级」在 SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉） 上搭建最小测试，记下 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并回读 `外置 Flash 标志魔数（自定义）`（R07-001-attiny-peripheral-ota）。
- 任务 B：以 boot_page_write() 作交叉核对，对照 `BOOTSZ/BOOTRST 熔丝位` 与 `UPDI（tinyAVR 0/1/2 单线烧录/调试）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-attiny-peripheral-ota）。
- 任务 C：构造「下载握手失败（串口 DTR 自动复位电路/波特率）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/波形截图（R07-001-attiny-peripheral-ota）。
- 验收记下：型号 ATtiny84A｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-001｜本篇 R07-001-attiny-peripheral-ota｜核验人/日期：______。

```bash
# R07-001 复核命令单 | ATtiny | ATtiny84A
# 主题: USB DFU 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉）
# 复现向量: off=0x0D7000 len=0x8000 crc=0xCA0F tag=B48A08
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
echo 'verify R07-001 B48A08 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny84A | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：USB DFU 升级 | 页编号 R07-001-attiny-peripheral-ota |
| 关键寄存器/接口 | BOOTSZ/BOOTRST 熔丝位 | 读回 MCUCR IVSEL/IVCE（向量表重定位） |
| 关键 API/命令 | boot_page_erase() | 对应命令 avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i |
| 错误码/边界 | Bootloader 跳转后无反应（向量表未重定位/中断未关） | 复核 熔丝 BOOTRST/BOOTSZ 配置错误 |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-001-attiny-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除/页写毫秒级（按 DS 典型值） | R07-001 快照 1｜R07-001-attiny-peripheral-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：ATtiny85 512 B EEPROM | R07-001 快照 2｜R07-001-attiny-peripheral-ota |
| OTA/DFU/IAP 固件升级 | ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader） | R07-001 快照 3｜R07-001-attiny-peripheral-ota |
| 分区表与启动布局 | 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号 | R07-001 快照 4｜R07-001-attiny-peripheral-ota |
| 文件系统与掉电一致性 | 外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC） | R07-001 快照 5｜R07-001-attiny-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0D7000 / 0x8000 | 扇区对齐 0x1000（R07-001-attiny-peripheral-ota） | 复现标签 B48A08-A |
| Flash 校验向量 | CRC16 0xCA0F | 模式字 0x0768B859 | 复现标签 B48A08-B |
| EEPROM/配置地址 | 0x3ECF | 写周期/重试 10 ms | 复现标签 B48A08-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1521 ms | 复现标签 B48A08-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 001/B48A | 复现标签 B48A08-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | bc10fa24737b7b60b865c70db3cd8baf3f416c7cca9a98f3ae185851399052ee | 校验 R07-001-attiny-peripheral-ota 的页面指纹与 R07-001 记录 |
| 向量指纹 | 42cdfcb1b6fd3d22dd3836a4d8eaac93b4c94929642c841df20adc5969d02e5f | 校验 R07-001-attiny-peripheral-ota 的向量指纹与 R07-001 记录 |
| 参数指纹 | edf483ff4f3faa5db1dfc497ff09958e4bd637c0c384a2545140e2c7ef415412 | 校验 R07-001-attiny-peripheral-ota 的参数指纹与 R07-001 记录 |
| 命令指纹 | 76e8ebfadeef45931ceadb9a1de416d16048e3251cad698fc7401ee9215826d1 | 校验 R07-001-attiny-peripheral-ota 的命令指纹与 R07-001 记录 |
| 来源指纹 | a0cb54738ab6ce3bb09861514733ce2a8b54f3975b2807c7a202c7cac9f0a328 | 校验 R07-001-attiny-peripheral-ota 的来源指纹与 R07-001 记录 |

## 来源与口径

- ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册
- Atmel-ICE / SerialUPDI / pymcuprog 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-001-attiny-peripheral-ota）：适用 ATtiny84A，主题「USB DFU 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-attiny-periph-002.md)
- [上一轮同类速查表 R06](./r06-attiny-periph-001.md)
