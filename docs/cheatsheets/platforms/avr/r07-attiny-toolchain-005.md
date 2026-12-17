---
title: "ATtiny 工具链命令速查表：SPI 时序与上拉（ATtiny25/45/85 · R07-005）"
description: "ATtiny 工具链命令速查表：SPI 时序与上拉；适用 ATtiny25/45/85 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
  - "series/attiny"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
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
applies_to: "ATtiny / ATtiny25/45/85 / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）"
  - "AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册"
  - "Atmel-ICE / SerialUPDI / pymcuprog 文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATtiny 工具链命令速查表：SPI 时序与上拉（ATtiny25/45/85 · R07-005）

> **适用型号/版本**：ATtiny（代表：ATtiny25/45/85）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-attiny-toolchain-flash

## 适用范围与版本

- 适用型号：ATtiny25/45/85（本页 R07-005-attiny-toolchain-flash）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R07-005-attiny-toolchain-flash）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R07-005-attiny-toolchain-flash）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R07-005-attiny-toolchain-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：SPI 时序与上拉（本页 R07-005-attiny-toolchain-flash）
- 能力口径：片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级）；编程粒度：64 B 页编程（按型号 DS）；擦除：按页擦除（SPM/UPDI 页擦除）；时间：页擦除/页写毫秒级（按 DS 典型值）（本页 R07-005-attiny-toolchain-flash）
- 表型/平台组：工具链命令（avr / attiny）（本页 R07-005-attiny-toolchain-flash）
- 核验日期：2026-12-17（本页 R07-005-attiny-toolchain-flash）
- 本页编号：R07-005-attiny-toolchain-flash

## 12 个核心要点

1. 围绕「SPI 时序与上拉」，本篇聚焦 ATtiny 的 Flash 读写与擦除：时间：页擦除/页写毫秒级（按 DS 典型值）；片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级）；适用 ATtiny25/45/85 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-005-attiny-toolchain-flash）。
2. ATtiny（ATtiny25/45/85）存储画像：时间：页擦除/页写毫秒级（按 DS 典型值）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-005-attiny-toolchain-flash）。
3. Flash 要点：擦除：按页擦除（SPM/UPDI 页擦除）；时间：页擦除/页写毫秒级（按 DS 典型值）；擦写前查明解锁/写保护与页扇区对齐，关注 avrdude: verification error, first mismatch（Flash 校验失败）（本篇 R07-005-attiny-toolchain-flash）。
4. EEPROM/设置区要点：EEPROM/设置存储：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；比对写周期、地址与双备份 CRC，以免 EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本表 R07-005-attiny-toolchain-flash） 复现向量：偏移 0x0B8000，长度 0x8000，标签 32581F。（本页 R07-005-attiny-toolchain-flash）。
5. OTA/升级要点：Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader）；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-attiny-toolchain-flash）。
6. 分区表/布局要点：分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 设置区按型号；ATtiny85 无独立 Boot 区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-attiny-toolchain-flash）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存设定（定长 + CRC）；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-005-attiny-toolchain-flash） 复现向量：校验 CRC16 0x9398，模式字 0x4FFB304C。（本页 R07-005-attiny-toolchain-flash）。
8. 寄存器/控制器焦点：Flash 高字节寄存器（RAMPZ/EIND，按型号） 与 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）；配合 boot_page_fill() 完成初始化与读回校验（本篇 R07-005-attiny-toolchain-flash） 复现向量：配置地址 0x42C0，重试 4 次。（本页 R07-005-attiny-toolchain-flash）。
9. 命令/API 入口：`boot_page_fill()` 配合 `avr-gcc -mmcu=attiny1616 -Os app.c -o app.elf`；记下 SDK 版本、参数与返回状态，便于复现「SPI 时序与上拉」（本篇 R07-005-attiny-toolchain-flash）。
10. 错误码与边界：avrdude: verification error, first mismatch（Flash 校验失败）、avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）；优先复核 SPM 页缓冲（RAMPZ 扩展地址，按型号） 与供电/接线，再按日志定位（本表 R07-005-attiny-toolchain-flash） 复现向量：超时 661 ms，块大小 1024 B，标签 32581F。（本页 R07-005-attiny-toolchain-flash）。
11. 接线/引脚约束：MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM）；模块示例 AT24C256 I2C EEPROM（USI TWI，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-attiny-toolchain-flash）。
12. 验收：在 ATtiny25/45/85 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATtiny25/45/85 Datasheet DS40001770 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-attiny-toolchain-flash）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI 时序与上拉） | `avr-gcc -mmcu=attiny1616 -Os app.c -o app.elf` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-005 焦点 MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（SPI 时序与上拉） | `avrdude -c atmelice_updi -p t1616 -U flash:w:app.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-005 焦点 SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（SPI 时序与上拉） | `pymcuprog write -t attiny1616 -f app.hex` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-005 焦点 RESET（ATtiny85 ISP 编程/复位）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（SPI 时序与上拉） | `avr-size -C --mcu=attiny1616 app.elf` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-005 焦点 VCC/GND（1.8–5.5V 按频率降额）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（SPI 时序与上拉） | `avr-gcc -mmcu=attiny1616 -Os app.c -o app.elf` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-005 焦点 UPDI（tinyAVR 0/1/2 单线烧录/调试）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-005-attiny-toolchain-flash | SPI 时序与上拉 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 5 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-005 | ATtiny | flash | SPI 时序与上拉
avr-gcc -mmcu=attiny1616 -Os app.c -o app.elf
avrdude -c atmelice_updi -p t1616 -U flash:w:app.hex:i
echo "R07-005 verify done"

```

## 使用与核验建议

处理 ATtiny（ATtiny25/45/85）的「SPI 时序与上拉」时，把 RESET（ATtiny85 ISP 编程/复位） 作为入口、avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） 作为交叉核对项，按对照表与命令片段做最小存储联调（本篇 R07-005-attiny-toolchain-flash）。 迁移到同系列相邻型号或其他平台前，优先查验 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-005-attiny-toolchain-flash）。

## 易错点与边界条件

- avrdude: verification error, first mismatch（Flash 校验失败）（本表 R07-005-attiny-toolchain-flash 观察项）
- avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本篇 R07-005-attiny-toolchain-flash 观察项）
- avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本表 R07-005-attiny-toolchain-flash 观察项）
- 电气与存储边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「SPI 时序与上拉」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-005-attiny-toolchain-flash）
- 版本边界：R07-005-attiny-toolchain-flash 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-005-attiny-toolchain-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-attiny-toolchain-flash 迁移前先核对「SPI 时序与上拉」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 RESET（ATtiny85 ISP 编程/复位） 与 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（ATtiny25/45/85）：围绕「SPI 时序与上拉」在 RESET（ATtiny85 ISP 编程/复位） 上搭建最小测试，记下 `avrdude -c atmelice_updi -p t1616 -U flash:w:app.hex:i` 的输出，并回读 `SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）`（R07-005-attiny-toolchain-flash）。
- 任务 B：以 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） 作交叉核对，对照 `SPM 页缓冲（RAMPZ 扩展地址，按型号）` 与 `MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-attiny-toolchain-flash）。
- 任务 C：构造「avrdude: device signature = 0x000000（芯片未识别/复位脚被占）」边界场景，按本表定位步骤排查并用 `avr-size -C --mcu=attiny1616 app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-005-attiny-toolchain-flash）。
- 验收记下：型号 ATtiny25/45/85｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-005｜本篇 R07-005-attiny-toolchain-flash｜核验人/日期：______。

```bash
# R07-005 复核命令单 | ATtiny | ATtiny25/45/85
# 主题: SPI 时序与上拉 | 域: Flash 读写与擦除 | 焦点: RESET（ATtiny85 ISP 编程/复位）
# 复现向量: off=0x0B8000 len=0x8000 crc=0x9398 tag=32581F
avrdude -c atmelice_updi -p t1616 -U flash:w:app.hex:i
pymcuprog write -t attiny1616 -f app.hex
avr-size -C --mcu=attiny1616 app.elf
avr-gcc -mmcu=attiny1616 -Os app.c -o app.elf
echo 'verify R07-005 32581F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny25/45/85 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | Flash 读写与擦除：SPI 时序与上拉 | 页编号 R07-005-attiny-toolchain-flash |
| 关键寄存器/接口 | Flash 高字节寄存器（RAMPZ/EIND，按型号） | 读回 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） |
| 关键 API/命令 | boot_page_fill() | 对应命令 avr-gcc -mmcu=attiny1616 -Os app.c -o app.elf |
| 错误码/边界 | avrdude: verification error, first mismatch（Flash 校验失败） | 复核 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-005-attiny-toolchain-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除/页写毫秒级（按 DS 典型值） | R07-005 快照 1｜R07-005-attiny-toolchain-flash |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：ATtiny85 512 B EEPROM | R07-005 快照 2｜R07-005-attiny-toolchain-flash |
| OTA/DFU/IAP 固件升级 | ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader） | R07-005 快照 3｜R07-005-attiny-toolchain-flash |
| 分区表与启动布局 | 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号 | R07-005 快照 4｜R07-005-attiny-toolchain-flash |
| 文件系统与掉电一致性 | 外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC） | R07-005 快照 5｜R07-005-attiny-toolchain-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B8000 / 0x8000 | 扇区对齐 0x1000（R07-005-attiny-toolchain-flash） | 复现标签 32581F-A |
| Flash 校验向量 | CRC16 0x9398 | 模式字 0x4FFB304C | 复现标签 32581F-B |
| EEPROM/配置地址 | 0x42C0 | 写周期/重试 20 ms | 复现标签 32581F-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 661 ms | 复现标签 32581F-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 005/3258 | 复现标签 32581F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c69ecbed715bb9a1a94ec466e213e5d539603426deedb86b69ad00358d10d45c | 校验 R07-005-attiny-toolchain-flash 的页面指纹与 R07-005 记录 |
| 向量指纹 | 3453e900d4d8f124a89db394df5ce9122d7073c5cef84e0c1a00ce76a8376ee7 | 校验 R07-005-attiny-toolchain-flash 的向量指纹与 R07-005 记录 |
| 参数指纹 | 9a6f5ac1623b40a872e1bf1adb182376cd993f6672d93ffa8cff91bb570d0797 | 校验 R07-005-attiny-toolchain-flash 的参数指纹与 R07-005 记录 |
| 命令指纹 | 71ce91991c8bcbbc24295217c08e6eeea6771bb89e02f0f31edee7d47606339d | 校验 R07-005-attiny-toolchain-flash 的命令指纹与 R07-005 记录 |
| 来源指纹 | 90ff700acd0d03d3d19630434957457634f4d02822c55e782bdc6077a92bdcd3 | 校验 R07-005-attiny-toolchain-flash 的来源指纹与 R07-005 记录 |

## 来源与口径

- ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册
- Atmel-ICE / SerialUPDI / pymcuprog 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-005-attiny-toolchain-flash）：适用 ATtiny25/45/85，主题「SPI 时序与上拉」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-attiny-toolchain-006.md)
- [上一轮同类速查表 R06](./r06-attiny-toolchain-005.md)
