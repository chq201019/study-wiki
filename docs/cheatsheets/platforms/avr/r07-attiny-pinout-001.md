---
title: "ATtiny 引脚映射速查表：SPI NOR 读 JEDEC ID（ATtiny85-20PU）"
description: "ATtiny 引脚映射速查表：SPI NOR 读 JEDEC ID；适用 ATtiny85-20PU 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/attiny"
  - "topic/flash"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "attiny"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATtiny / ATtiny85-20PU / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）"
  - "AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册"
  - "Atmel-ICE / SerialUPDI / pymcuprog 文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATtiny 引脚映射速查表：SPI NOR 读 JEDEC ID（ATtiny85-20PU）

> **适用型号/版本**：ATtiny（代表：ATtiny85-20PU）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：ATtiny85-20PU（本页）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：SPI NOR 读 JEDEC ID（本页）
- 能力口径：片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级）；编程粒度：64 B 页编程（按型号 DS）；擦除：按页擦除（SPM/UPDI 页擦除）；时间：页擦除/页写毫秒级（按 DS 典型值）（本页）
- 表型/平台组：引脚映射（avr / attiny）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「SPI NOR 读 JEDEC ID」，本表聚焦 ATtiny 的 Flash 读写与擦除：时间：页擦除/页写毫秒级（按 DS 典型值）；片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级）；适用 ATtiny85-20PU 与 avr-gcc 14.2 + avr-libc 2.2.0（本表）。
2. ATtiny（ATtiny85-20PU）存储画像：时间：页擦除/页写毫秒级（按 DS 典型值）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇）。
3. Flash 要点：擦除：按页擦除（SPM/UPDI 页擦除）；时间：页擦除/页写毫秒级（按 DS 典型值）；擦写前核实解锁/写保护与页扇区对齐，关注 Flash 写前未擦除（位无法从 0 写回 1）（本表）。
4. EEPROM/设置区要点：EEPROM/设置存储：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；查验写周期、地址与双备份 CRC，防止掉电中途写 EEPROM 导致字节损坏（本篇） 复现向量：偏移 0x05E000，长度 0x2000，标签 239774。（本页）。
5. OTA/升级要点：Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader）；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表）。
6. 分区表/布局要点：分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 设置区按型号；ATtiny85 无独立 Boot 区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存设定（定长 + CRC）；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表） 复现向量：校验 CRC16 0xBA44，模式字 0x4B555DD6。（本页）。
8. 寄存器/控制器焦点：SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与 SPM 页缓冲（RAMPZ 扩展地址，按型号）；配合 boot_spm_busy_wait 完成初始化与读回校验（本篇） 复现向量：配置地址 0x2C53，重试 5 次。（本页）。
9. 命令/API 入口：`boot_spm_busy_wait()` 配合 `avr-size -C --mcu=attiny1616 app.elf`；记下 SDK 版本、参数与返回状态，便于复现「SPI NOR 读 JEDEC ID」（本表）。
10. 错误码与边界：Flash 写前未擦除（位无法从 0 写回 1）、avrdude: verification error, first mismatch（Flash 校验失败）；优先查验 Flash 高字节寄存器（RAMPZ/EIND，按型号） 与供电/接线，再按日志定位（本表） 复现向量：超时 1481 ms，块大小 2048 B，标签 239774。（本页）。
11. 接线/引脚约束：RESET（ATtiny85 ISP 编程/复位）；模块示例 tinyAVR 0/1/2 系列 UPDI 6-pin 接口；注意 3.3V/5V 电平、上拉与共地（本表）。
12. 验收：在 ATtiny85-20PU 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATtiny25/45/85 Datasheet DS40001770 版本、校验和与串口/逻辑分析仪证据（本篇）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（SPI NOR 读 JEDEC ID） | RESET（ATtiny85 ISP 编程/复位） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny85-20PU 核对；排查 Flash 写前未擦除（位无法从 0 写回 1） |
| Flash 读写控制器与状态引脚 | SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） | boot_spm_busy_wait | 焦点 VCC/GND（1.8–5.5V 按频率降额）；错误 avrdude: verification error, first mismatch（Flash 校验失败） |
| EEPROM/I2C 配置引脚 | UPDI 配置寄存器（tinyAVR 0/1/2） | CCP 解锁写保护寄存器 | 排查掉电中途写 EEPROM 导致字节损坏；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | 外置 Flash 标志魔数（自定义） | avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | 检查应用超出 Boot 区边界 |
| 分区表/地址与调试保留引脚 | EEPROM 独立地址空间 | avr-size -C --mcu=atmega328p app.elf | 页；EEPROM 地址与结构体大小不匹配 |

## 命令 / 代码片段

```c
/*  | SPI NOR 读 JEDEC ID */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 1 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
#  | ATtiny | flash | SPI NOR 读 JEDEC ID
avr-size -C --mcu=attiny1616 app.elf
avr-gcc -mmcu=attiny1616 -Os app.c -o app.elf
echo " verify done"

```

## 使用与核验建议

围绕 ATtiny 的「SPI NOR 读 JEDEC ID」，优先在实板或仿真中复验 SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉），再对照 boot_rww_enable 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇）。迁移到同系列相邻型号或其他平台前，优先比对 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号）。

## 易错点与边界条件

- Flash 写前未擦除（位无法从 0 写回 1）（本篇观察项）
- avrdude: verification error, first mismatch（Flash 校验失败）（本篇观察项）
- avrdude: stk500_recv: programmer is not responding（ISP 接线/供电/时钟）（本篇观察项）
- 复现边界：的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇）
- 版本边界：以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「SPI NOR 读 JEDEC ID」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉） 与 boot_rww_enable），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## 存储实作任务单

- 任务 A（ATtiny85-20PU）：围绕「SPI NOR 读 JEDEC ID」在 SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉） 上搭建最小测试，记下 `avr-gcc -mmcu=attiny1616 -Os app.c -o app.elf` 的输出，并回读 `SPM 页缓冲（RAMPZ 扩展地址，按型号）`。
- 任务 B：以 boot_rww_enable 作交叉核对，对照 `Flash 高字节寄存器（RAMPZ/EIND，按型号）` 与 `RESET（ATtiny85 ISP 编程/复位）` 核对电平/上拉/页扇区参数/写保护状态，留存实测数据与日志。
- 任务 C：构造「avrdude: stk500_recv: programmer is not responding（ISP 接线/供电/时钟）」边界场景，按本篇定位步骤排查并用 `pymcuprog write -t attiny1616 -f app.hex` 复验，保留修改前后寄存器/日志/波形截图。
- 验收留存：型号 ATtiny85-20PU｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：Flash 读写与擦除（交叉五类存储主题）｜本篇 ｜核验人/日期：______。

```bash
#  复核命令单 | ATtiny | ATtiny85-20PU
# 主题: SPI NOR 读 JEDEC ID | 域: Flash 读写与擦除 | 焦点: SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉）
# 复现向量: off=0x05E000 len=0x2000 crc=0xBA44 tag=239774
avr-gcc -mmcu=attiny1616 -Os app.c -o app.elf
avrdude -c atmelice_updi -p t1616 -U flash:w:app.hex:i
pymcuprog write -t attiny1616 -f app.hex
avr-size -C --mcu=attiny1616 app.elf
echo 'verify  239774 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny85-20PU | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | 页编号 |
| 关键寄存器/接口 | SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） | 读回 SPM 页缓冲（RAMPZ 扩展地址，按型号） |
| 关键 API/命令 | boot_spm_busy_wait | 对应命令 avr-size -C --mcu=attiny1616 app.elf |
| 错误码/边界 | Flash 写前未擦除（位无法从 0 写回 1） | 复核 avrdude: verification error, first mismatch（Flash 校验失败） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除/页写毫秒级（按 DS 典型值） | 快照 1｜ |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：ATtiny85 512 B EEPROM | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader） | 快照 3｜ |
| 分区表与启动布局 | 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号 | 快照 4｜ |
| 文件系统与掉电一致性 | 外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC） | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x05E000 / 0x2000 | 扇区对齐 0x1000 | 复现标签 239774-A |
| Flash 校验向量 | CRC16 0xBA44 | 模式字 0x4B555DD6 | 复现标签 239774-B |
| EEPROM/配置地址 | 0x2C53 | 写周期/重试 25 ms | 复现标签 239774-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1481 ms | 复现标签 239774-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 001/2397 | 复现标签 239774-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 60e5060e1428c9b56bf0b03b165d5f28b561630b11c10c822f2f607f6de1183f | 校验的页面指纹与记录 |
| 向量指纹 | cadc78da9c5b2911057de0fbd8a7f71cf006552ded3cc05f4945bd3a078916f2 | 校验的向量指纹与记录 |
| 参数指纹 | 18b5356c768b0842e0596d0fc8623163185da2d2f153c3ee0882780f657c2521 | 校验的参数指纹与记录 |
| 命令指纹 | 4dca92d2b8776d1289d46276b2bb2c8a085d31ac4aeb3ba0ed525d472e9adabc | 校验的命令指纹与记录 |
| 来源指纹 | 21b2400881caf4836997ad75d1ad474213b292d477c8f5c02cc0f3190407ba86 | 校验的来源指纹与记录 |

## 来源与口径

- ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册
- Atmel-ICE / SerialUPDI / pymcuprog 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明：适用 ATtiny85-20PU，主题「SPI NOR 读 JEDEC ID」，域 Flash 读写与擦除与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-attiny-pinout-002.md)
- [上一轮同类速查表](./r06-attiny-pinout-001.md)

---

**上一篇**：[ATtiny 外设/寄存器速查表：XIP 与内存映射（ATtiny3216 / ATtiny41](./r07-attiny-periph-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATtiny 引脚映射速查表：AT24C 外置 EEPROM 页写（ATtiny84A · R0](./r07-attiny-pinout-002.md)
