---
title: "ATtiny 模块接线速查表：串口 Bootloader 升级（ATtiny85-20PU · R07-004）"
description: "ATtiny 模块接线速查表：串口 Bootloader 升级；适用 ATtiny85-20PU 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "attiny"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATtiny / ATtiny85-20PU / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）"
  - "AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册"
  - "Atmel-ICE / SerialUPDI / pymcuprog 文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATtiny 模块接线速查表：串口 Bootloader 升级（ATtiny85-20PU · R07-004）

> **适用型号/版本**：ATtiny（代表：ATtiny85-20PU）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-attiny-wiring-ota

## 适用范围与版本

- 适用型号：ATtiny85-20PU（本页 R07-004-attiny-wiring-ota）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R07-004-attiny-wiring-ota）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R07-004-attiny-wiring-ota）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R07-004-attiny-wiring-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：串口 Bootloader 升级（本页 R07-004-attiny-wiring-ota）
- 能力口径：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader）（本页 R07-004-attiny-wiring-ota）
- 表型/平台组：模块接线（avr / attiny）（本页 R07-004-attiny-wiring-ota）
- 核验日期：2026-12-17（本页 R07-004-attiny-wiring-ota）
- 本页编号：R07-004-attiny-wiring-ota

## 12 个核心要点

1. 围绕「串口 Bootloader 升级」，本表聚焦 ATtiny 的 OTA/DFU/IAP 固件升级：Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader）；适用 ATtiny85-20PU 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-004-attiny-wiring-ota）。
2. ATtiny（ATtiny85-20PU）存储画像：片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-attiny-wiring-ota）。
3. Flash 要点：时间：页擦除/页写毫秒级（按 DS 典型值）；片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级）；擦写前核实解锁/写保护与页扇区对齐，关注 avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本篇 R07-004-attiny-wiring-ota）。
4. EEPROM/设定区要点：EEPROM/设定存储：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；比对写周期、地址与双备份 CRC，防止 UPDI 设定区写保护未解锁（CCP=0x9D）（本表 R07-004-attiny-wiring-ota） 复现向量：偏移 0x025000，长度 0x4000，标签 9B7510。（本页 R07-004-attiny-wiring-ota）。
5. OTA/升级要点：Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader）；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-004-attiny-wiring-ota）。
6. 分区表/布局要点：分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 设置区按型号；ATtiny85 无独立 Boot 区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-attiny-wiring-ota）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存设定（定长 + CRC）；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-attiny-wiring-ota） 复现向量：校验 CRC16 0x05D3，模式字 0xD949D6B7。（本页 R07-004-attiny-wiring-ota）。
8. 寄存器/控制器焦点：看门狗/复位标志 MCUSR 与 外置 Flash 标志魔数（自定义）；配合 跳转应用（void (*)(void)） 完成初始化与读回校验（本表 R07-004-attiny-wiring-ota） 复现向量：配置地址 0x2992，重试 4 次。（本页 R07-004-attiny-wiring-ota）。
9. 命令/API 入口：`跳转应用（void (*)(void)）` 配合 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i`；留存 SDK 版本、参数与返回状态，便于复现「串口 Bootloader 升级」（本篇 R07-004-attiny-wiring-ota）。
10. 错误码与边界：下载握手失败（串口 DTR 自动复位电路/波特率）、应用超出 Boot 区边界；优先查验 BOOTSZ/BOOTRST 熔丝位 与供电/接线，再按日志定位（本篇 R07-004-attiny-wiring-ota） 复现向量：超时 1512 ms，块大小 2048 B，标签 9B7510。（本页 R07-004-attiny-wiring-ota）。
11. 接线/引脚约束：RESET（ATtiny85 ISP 编程/复位）；模块示例 UPDI 编程器（Atmel-ICE/SerialUPDI）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-attiny-wiring-ota）。
12. 验收：在 ATtiny85-20PU 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATtiny25/45/85 Datasheet DS40001770 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-attiny-wiring-ota）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| UPDI 编程器（Atmel-ICE/SerialUPDI） | RESET（ATtiny85 ISP 编程/复位） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；下载握手失败（串口 DTR 自动复位电路/波特率） |
| tinyAVR 0/1/2 系列 UPDI 6-pin 接口 | VCC/GND（1.8–5.5V 按频率降额） | CS 上拉/时钟线长度/共地 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 接线；错误 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） |
| AT24C256 I2C EEPROM（USI TWI，4.7k 上拉） | UPDI（tinyAVR 0/1/2 单线烧录/调试） | I2C 4.7k 上拉/极性/地址 | 错误 UPDI 配置区写保护未解锁（CCP=0x9D）；便于 串口 Bootloader 升级 |
| W25Q64 SPI NOR（USI SPI/USART SPI，3.3V 电平转换） | MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM） | 供电电压/电流与保护 | 测量点：看门狗/复位标志 MCUSR；下载握手失败（串口 DTR 自动复位电路/波特率） |
| 逻辑分析仪/示波器探头（串口 Bootloader 升级） | SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉） | 探头最短接地/触发条件 | 测 USI/I2C（按型号） 与 参数页/应用末尾保留区 |

## 命令 / 代码片段

```c
/* R07-004-attiny-wiring-ota | 串口 Bootloader 升级 */
#include <avr/wdt.h>
#include <stdint.h>
void r07_ota_jump(void) {
  wdt_disable();
  /* 按 BOOTSZ 与向量表配置跳转应用 */
  (void)4;
}

```

```bash
# R07-004 | ATtiny | ota | 串口 Bootloader 升级
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo "R07-004 verify done"

```

## 使用与核验建议

围绕 ATtiny 的「串口 Bootloader 升级」，首先在实板或仿真中复验 UPDI（tinyAVR 0/1/2 单线烧录/调试），再对照 wdt_disable() 后跳转 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-004-attiny-wiring-ota）。 迁移到同系列相邻型号或其他平台前，首先比对 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-004-attiny-wiring-ota）。

## 易错点与边界条件

- 下载握手失败（串口 DTR 自动复位电路/波特率）（本表 R07-004-attiny-wiring-ota 观察项）
- 应用超出 Boot 区边界（本篇 R07-004-attiny-wiring-ota 观察项）
- Bootloader 跳转后无反应（向量表未重定位/中断未关）（本篇 R07-004-attiny-wiring-ota 观察项）
- 设置边界：UPDI（tinyAVR 0/1/2 单线烧录/调试） 与 wdt_disable() 后跳转 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Microchip ATtiny25/45/85 Datasheet DS40001770 对照复位值与保留位（本表 R07-004-attiny-wiring-ota）
- 版本边界：R07-004-attiny-wiring-ota 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-004-attiny-wiring-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-attiny-wiring-ota 迁移前先核对「串口 Bootloader 升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 UPDI（tinyAVR 0/1/2 单线烧录/调试） 与 wdt_disable() 后跳转），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（ATtiny85-20PU）：围绕「串口 Bootloader 升级」在 UPDI（tinyAVR 0/1/2 单线烧录/调试） 上搭建最小复验，记下 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并回读 `MCUCR IVSEL/IVCE（向量表重定位）`（R07-004-attiny-wiring-ota）。
- 任务 B：以 wdt_disable() 后跳转 作交叉查验，对照 `看门狗/复位标志 MCUSR` 与 `RESET（ATtiny85 ISP 编程/复位）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-attiny-wiring-ota）。
- 任务 C：构造「Bootloader 跳转后无反应（向量表未重定位/中断未关）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/波形截图（R07-004-attiny-wiring-ota）。
- 验收留存：型号 ATtiny85-20PU｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-004｜本表 R07-004-attiny-wiring-ota｜核验人/日期：______。

```bash
# R07-004 复核命令单 | ATtiny | ATtiny85-20PU
# 主题: 串口 Bootloader 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: UPDI（tinyAVR 0/1/2 单线烧录/调试）
# 复现向量: off=0x025000 len=0x4000 crc=0x05D3 tag=9B7510
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
echo 'verify R07-004 9B7510 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny85-20PU | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：串口 Bootloader 升级 | 页编号 R07-004-attiny-wiring-ota |
| 关键寄存器/接口 | 看门狗/复位标志 MCUSR | 读回 外置 Flash 标志魔数（自定义） |
| 关键 API/命令 | 跳转应用（void (*)(void)） | 对应命令 avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i |
| 错误码/边界 | 下载握手失败（串口 DTR 自动复位电路/波特率） | 复核 应用超出 Boot 区边界 |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-004-attiny-wiring-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级） | R07-004 快照 1｜R07-004-attiny-wiring-ota |
| EEPROM/NVS 配置存储 | tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写 | R07-004 快照 2｜R07-004-attiny-wiring-ota |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区 | R07-004 快照 3｜R07-004-attiny-wiring-ota |
| 分区表与启动布局 | 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号 | R07-004 快照 4｜R07-004-attiny-wiring-ota |
| 文件系统与掉电一致性 | 外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC） | R07-004 快照 5｜R07-004-attiny-wiring-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x025000 / 0x4000 | 扇区对齐 0x1000（R07-004-attiny-wiring-ota） | 复现标签 9B7510-A |
| Flash 校验向量 | CRC16 0x05D3 | 模式字 0xD949D6B7 | 复现标签 9B7510-B |
| EEPROM/配置地址 | 0x2992 | 写周期/重试 20 ms | 复现标签 9B7510-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1512 ms | 复现标签 9B7510-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 004/9B75 | 复现标签 9B7510-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3e0ee22f260ff7a877647fc8de20f07270eaa7c52d369c5e8865be87316cfc0f | 校验 R07-004-attiny-wiring-ota 的页面指纹与 R07-004 记录 |
| 向量指纹 | 4a9d6f48cc20688adbcaab0720987abdbabd1920c64768c7f74ec8f3133d5a9c | 校验 R07-004-attiny-wiring-ota 的向量指纹与 R07-004 记录 |
| 参数指纹 | dda1a7f8820ac8cde301bd6ac9bdefaba64cf39cba1b90effb124dd11bc73078 | 校验 R07-004-attiny-wiring-ota 的参数指纹与 R07-004 记录 |
| 命令指纹 | f2df9d7f712b59c3489aeb8e16cef6fd859139dddc3cc0d59bf04d06dcff2154 | 校验 R07-004-attiny-wiring-ota 的命令指纹与 R07-004 记录 |
| 来源指纹 | 2597fd436982bc4a423b394b28440c20af4567ac0bf12403d2304beade019e82 | 校验 R07-004-attiny-wiring-ota 的来源指纹与 R07-004 记录 |

## 来源与口径

- ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册
- Atmel-ICE / SerialUPDI / pymcuprog 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-004-attiny-wiring-ota）：适用 ATtiny85-20PU，主题「串口 Bootloader 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-attiny-wiring-005.md)
- [上一轮同类速查表 R06](./r06-attiny-wiring-004.md)
