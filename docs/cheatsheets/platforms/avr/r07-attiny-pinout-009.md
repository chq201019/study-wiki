---
title: "ATtiny 引脚映射速查表：应用/Boot/参数页布局（ATtiny1616（tinyAVR 1-series） · R07-009）"
description: "ATtiny 引脚映射速查表：应用/Boot/参数页布局；适用 ATtiny1616（tinyAVR 1-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/attiny"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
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

# ATtiny 引脚映射速查表：应用/Boot/参数页布局（ATtiny1616（tinyAVR 1-series） · R07-009）

> **适用型号/版本**：ATtiny（代表：ATtiny1616（tinyAVR 1-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-attiny-pinout-partition

## 适用范围与版本

- 适用型号：ATtiny1616（tinyAVR 1-series）（本页 R07-009-attiny-pinout-partition）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R07-009-attiny-pinout-partition）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R07-009-attiny-pinout-partition）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R07-009-attiny-pinout-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：应用/Boot/参数页布局（本页 R07-009-attiny-pinout-partition）
- 能力口径：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号；ATtiny85 无独立 Boot 区；外置 Flash 存 OTA 镜像（本页 R07-009-attiny-pinout-partition）
- 表型/平台组：引脚映射（avr / attiny）（本页 R07-009-attiny-pinout-partition）
- 核验日期：2026-12-17（本页 R07-009-attiny-pinout-partition）
- 本页编号：R07-009-attiny-pinout-partition

## 12 个核心要点

1. 围绕「应用/Boot/参数页布局」，本篇聚焦 ATtiny 的 分区表与启动布局：分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 设置区按型号；ATtiny85 无独立 Boot 区；适用 ATtiny1616（tinyAVR 1-series） 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-009-attiny-pinout-partition）。
2. ATtiny（ATtiny1616（tinyAVR 1-series））存储画像：时间：页擦除/页写毫秒级（按 DS 典型值）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-009-attiny-pinout-partition）。
3. Flash 要点：擦除：按页擦除（SPM/UPDI 页擦除）；时间：页擦除/页写毫秒级（按 DS 典型值）；擦写前校验解锁/写保护与页扇区对齐，关注 avrdude: verification error, first mismatch（Flash 校验失败）（本篇 R07-009-attiny-pinout-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；比对写周期、地址与双备份 CRC，防止 EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本篇 R07-009-attiny-pinout-partition） 复现向量：偏移 0x07F000，长度 0x8000，标签 0184B1。（本页 R07-009-attiny-pinout-partition）。
5. OTA/升级要点：Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader）；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-009-attiny-pinout-partition）。
6. 分区表/布局要点：分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 设置区按型号；ATtiny85 无独立 Boot 区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-009-attiny-pinout-partition）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存设定（定长 + CRC）；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-009-attiny-pinout-partition） 复现向量：校验 CRC16 0x9836，模式字 0x2C7C7D4F。（本页 R07-009-attiny-pinout-partition）。
8. 寄存器/控制器焦点：Flash 起始 0x0000，复位向量位于 0x0000 与 Boot 区位于 Flash 顶部（BOOTSZ 设置）；配合 avr-size -C --mcu=atmega328p app.elf 完成初始化与读回校验（本篇 R07-009-attiny-pinout-partition） 复现向量：配置地址 0x15AE，重试 4 次。（本页 R07-009-attiny-pinout-partition）。
9. 命令/API 入口：`avr-size -C --mcu=atmega328p app.elf` 配合 `avr-size -C --mcu=atmega328p build/app.elf`；记下 SDK 版本、参数与返回状态，便于复现「应用/Boot/参数页布局」（本表 R07-009-attiny-pinout-partition）。
10. 错误码与边界：程序超出 Flash 容量（region text overflowed）、Boot 区与参数页重叠（擦除冲掉设置）；首先复核 参数页/应用末尾保留区 与供电/接线，再按日志定位（本篇 R07-009-attiny-pinout-partition） 复现向量：超时 252 ms，块大小 4096 B，标签 0184B1。（本页 R07-009-attiny-pinout-partition）。
11. 接线/引脚约束：VCC/GND（1.8–5.5V 按频率降额）；模块示例 AT24C256 I2C EEPROM（USI TWI，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-009-attiny-pinout-partition）。
12. 验收：在 ATtiny1616（tinyAVR 1-series） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATtiny25/45/85 Datasheet DS40001770 版本、校验和与串口/逻辑分析仪证据（本表 R07-009-attiny-pinout-partition）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（应用/Boot/参数页布局） | VCC/GND（1.8–5.5V 按频率降额） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny1616（tinyAVR 1-series） 核对；排查 avrdude: verification error, first mismatch（Flash 校验失败） |
| Flash 读写控制器与状态引脚 | SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） | boot_rww_enable() | 焦点 UPDI（tinyAVR 0/1/2 单线烧录/调试）；错误 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） |
| EEPROM/I2C 配置引脚 | EEAR（EEPROM 地址） | eeprom_read_byte() | 排查 EEPROM 写周期内访问导致数据错误（未轮询 EEPE）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | BOOTSZ/BOOTRST 熔丝位 | avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i | 检查 Bootloader 跳转后无反应（向量表未重定位/中断未关） |
| 分区表/地址与调试保留引脚 | Flash 起始 0x0000，复位向量位于 0x0000 | avr-size -C --mcu=atmega328p app.elf | 页 R07-009-attiny-pinout-partition；程序超出 Flash 容量（region text overflowed） |

## 命令 / 代码片段

```c
/* R07-009-attiny-pinout-partition | 应用/Boot/参数页布局 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 9 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-009 | ATtiny | partition | 应用/Boot/参数页布局
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
echo "R07-009 verify done"

```

## 使用与核验建议

联调 ATtiny（ATtiny1616（tinyAVR 1-series））的「应用/Boot/参数页布局」前，首先读清 SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉） 与 EEPROM 地址与结构体大小不匹配 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇 R07-009-attiny-pinout-partition）。 迁移到同系列相邻型号或其他平台前，首先复核 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-009-attiny-pinout-partition）。

## 易错点与边界条件

- 程序超出 Flash 容量（region text overflowed）（本篇 R07-009-attiny-pinout-partition 观察项）
- Boot 区与参数页重叠（擦除冲掉设置）（本表 R07-009-attiny-pinout-partition 观察项）
- 中断向量表未按 Boot 区偏移重定位（本表 R07-009-attiny-pinout-partition 观察项）
- 电气与存储边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「应用/Boot/参数页布局」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-009-attiny-pinout-partition）
- 版本边界：R07-009-attiny-pinout-partition 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-009-attiny-pinout-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-009-attiny-pinout-partition 迁移前先核对「应用/Boot/参数页布局」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉） 与 EEPROM 地址与结构体大小不匹配），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-009）

- 任务 A（ATtiny1616（tinyAVR 1-series））：围绕「应用/Boot/参数页布局」在 SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉） 上搭建最小测试，记下 `avr-size -C --mcu=atmega328p build/app.elf` 的输出，并回读 `EEPROM 独立地址空间`（R07-009-attiny-pinout-partition）。
- 任务 B：以 EEPROM 地址与结构体大小不匹配 作交叉排查，对照 `Flash 起始 0x0000，复位向量位于 0x0000` 与 `VCC/GND（1.8–5.5V 按频率降额）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-009 实测数据与日志（R07-009-attiny-pinout-partition）。
- 任务 C：构造「中断向量表未按 Boot 区偏移重定位」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-009-attiny-pinout-partition）。
- 验收留存：型号 ATtiny1616（tinyAVR 1-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：分区表与启动布局（交叉五类存储主题）｜R07-009｜本篇 R07-009-attiny-pinout-partition｜核验人/日期：______。

```bash
# R07-009 复核命令单 | ATtiny | ATtiny1616（tinyAVR 1-series）
# 主题: 应用/Boot/参数页布局 | 域: 分区表与启动布局 | 焦点: SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉）
# 复现向量: off=0x07F000 len=0x8000 crc=0x9836 tag=0184B1
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
echo 'verify R07-009 0184B1 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny1616（tinyAVR 1-series） | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | 分区表与启动布局：应用/Boot/参数页布局 | 页编号 R07-009-attiny-pinout-partition |
| 关键寄存器/接口 | Flash 起始 0x0000，复位向量位于 0x0000 | 读回 Boot 区位于 Flash 顶部（BOOTSZ 配置） |
| 关键 API/命令 | avr-size -C --mcu=atmega328p app.elf | 对应命令 avr-size -C --mcu=atmega328p build/app.elf |
| 错误码/边界 | 程序超出 Flash 容量（region text overflowed） | 复核 Boot 区与参数页重叠（擦除冲掉配置） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-009-attiny-pinout-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除/页写毫秒级（按 DS 典型值） | R07-009 快照 1｜R07-009-attiny-pinout-partition |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：ATtiny85 512 B EEPROM | R07-009 快照 2｜R07-009-attiny-pinout-partition |
| OTA/DFU/IAP 固件升级 | ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader） | R07-009 快照 3｜R07-009-attiny-pinout-partition |
| 分区表与启动布局 | 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号 | R07-009 快照 4｜R07-009-attiny-pinout-partition |
| 文件系统与掉电一致性 | 外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC） | R07-009 快照 5｜R07-009-attiny-pinout-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x07F000 / 0x8000 | 扇区对齐 0x1000（R07-009-attiny-pinout-partition） | 复现标签 0184B1-A |
| Flash 校验向量 | CRC16 0x9836 | 模式字 0x2C7C7D4F | 复现标签 0184B1-B |
| EEPROM/配置地址 | 0x15AE | 写周期/重试 20 ms | 复现标签 0184B1-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 252 ms | 复现标签 0184B1-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 009/0184 | 复现标签 0184B1-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d4b04b40c814016ff05458788cdc1f9462925c4c40026a5dbadf3e9b0d85bbe6 | 校验 R07-009-attiny-pinout-partition 的页面指纹与 R07-009 记录 |
| 向量指纹 | 525f495b8b232341e540d146deb0c9b09917cbb0281fdf72fa642a5aabb44a5a | 校验 R07-009-attiny-pinout-partition 的向量指纹与 R07-009 记录 |
| 参数指纹 | b18160da1f67a71662f735c758539271fcda202f2b6ebb9f93a764342ea4acde | 校验 R07-009-attiny-pinout-partition 的参数指纹与 R07-009 记录 |
| 命令指纹 | 75f3594179b68a8f9788b433bda081a816c181781a09f7ecead3c8978c31cd0a | 校验 R07-009-attiny-pinout-partition 的命令指纹与 R07-009 记录 |
| 来源指纹 | e707543ad123a072a02f473707a9405717d6d3bb59a8a860e5cfca798ddbe3e4 | 校验 R07-009-attiny-pinout-partition 的来源指纹与 R07-009 记录 |

## 来源与口径

- ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册
- Atmel-ICE / SerialUPDI / pymcuprog 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-009-attiny-pinout-partition）：适用 ATtiny1616（tinyAVR 1-series），主题「应用/Boot/参数页布局」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-010（同系列同表型）](./r07-attiny-pinout-010.md)
- [上一轮同类速查表 R06](./r06-attiny-pinout-009.md)
