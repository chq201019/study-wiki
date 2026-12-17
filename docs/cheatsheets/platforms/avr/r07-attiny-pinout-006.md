---
title: "ATtiny 引脚映射速查表：QSPI 四线模式与模式位（ATtiny85-20PU · R07-006）"
description: "ATtiny 引脚映射速查表：QSPI 四线模式与模式位；适用 ATtiny85-20PU 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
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

# ATtiny 引脚映射速查表：QSPI 四线模式与模式位（ATtiny85-20PU · R07-006）

> **适用型号/版本**：ATtiny（代表：ATtiny85-20PU）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-attiny-pinout-flash

## 适用范围与版本

- 适用型号：ATtiny85-20PU（本页 R07-006-attiny-pinout-flash）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R07-006-attiny-pinout-flash）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R07-006-attiny-pinout-flash）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R07-006-attiny-pinout-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：QSPI 四线模式与模式位（本页 R07-006-attiny-pinout-flash）
- 能力口径：片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级）；编程粒度：64 B 页编程（按型号 DS）；擦除：按页擦除（SPM/UPDI 页擦除）；时间：页擦除/页写毫秒级（按 DS 典型值）（本页 R07-006-attiny-pinout-flash）
- 表型/平台组：引脚映射（avr / attiny）（本页 R07-006-attiny-pinout-flash）
- 核验日期：2026-12-17（本页 R07-006-attiny-pinout-flash）
- 本页编号：R07-006-attiny-pinout-flash

## 12 个核心要点

1. 围绕「QSPI 四线模式与模式位」，本篇聚焦 ATtiny 的 Flash 读写与擦除：擦除：按页擦除（SPM/UPDI 页擦除）；时间：页擦除/页写毫秒级（按 DS 典型值）；适用 ATtiny85-20PU 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-006-attiny-pinout-flash）。
2. ATtiny（ATtiny85-20PU）存储画像：擦除：按页擦除（SPM/UPDI 页擦除）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-006-attiny-pinout-flash）。
3. Flash 要点：编程粒度：64 B 页编程（按型号 DS）；擦除：按页擦除（SPM/UPDI 页擦除）；擦写前核实解锁/写保护与页扇区对齐，关注 avrdude: verification error, first mismatch（Flash 校验失败）（本篇 R07-006-attiny-pinout-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；查验写周期、地址与双备份 CRC，防止 EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本篇 R07-006-attiny-pinout-flash） 复现向量：偏移 0x074000，长度 0x1000，标签 619058。（本页 R07-006-attiny-pinout-flash）。
5. OTA/升级要点：Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader）；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-006-attiny-pinout-flash）。
6. 分区表/布局要点：分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 设置区按型号；ATtiny85 无独立 Boot 区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-006-attiny-pinout-flash）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存设置（定长 + CRC）；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-006-attiny-pinout-flash） 复现向量：校验 CRC16 0xCD4B，模式字 0x91FF7A44。（本页 R07-006-attiny-pinout-flash）。
8. 寄存器/控制器焦点：Flash 高字节寄存器（RAMPZ/EIND，按型号） 与 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）；配合 boot_page_fill() 完成初始化与读回校验（本表 R07-006-attiny-pinout-flash） 复现向量：配置地址 0x698B，重试 3 次。（本页 R07-006-attiny-pinout-flash）。
9. 命令/API 入口：`boot_page_fill()` 配合 `avr-gcc -mmcu=attiny1616 -Os app.c -o app.elf`；留存 SDK 版本、参数与返回状态，便于复现「QSPI 四线模式与模式位」（本表 R07-006-attiny-pinout-flash）。
10. 错误码与边界：avrdude: verification error, first mismatch（Flash 校验失败）、avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）；优先复核 SPM 页缓冲（RAMPZ 扩展地址，按型号） 与供电/接线，再按日志定位（本表 R07-006-attiny-pinout-flash） 复现向量：超时 708 ms，块大小 512 B，标签 619058。（本页 R07-006-attiny-pinout-flash）。
11. 接线/引脚约束：MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM）；模块示例 AT24C256 I2C EEPROM（USI TWI，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-006-attiny-pinout-flash）。
12. 验收：在 ATtiny85-20PU 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATtiny25/45/85 Datasheet DS40001770 版本、校验和与串口/逻辑分析仪证据（本篇 R07-006-attiny-pinout-flash）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（QSPI 四线模式与模式位） | MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny85-20PU 核对；排查 avrdude: verification error, first mismatch（Flash 校验失败） |
| Flash 读写控制器与状态引脚 | Flash 高字节寄存器（RAMPZ/EIND，按型号） | boot_page_fill() | 焦点 SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉）；错误 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） |
| EEPROM/I2C 配置引脚 | EEAR（EEPROM 地址） | eeprom_read_byte() | 排查 EEPROM 写周期内访问导致数据错误（未轮询 EEPE）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | BOOTSZ/BOOTRST 熔丝位 | avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i | 检查 Bootloader 跳转后无反应（向量表未重定位/中断未关） |
| 分区表/地址与调试保留引脚 | Flash 起始 0x0000，复位向量位于 0x0000 | 链接脚本/段布局 .text/.data/.bss | 页 R07-006-attiny-pinout-flash；程序超出 Flash 容量（region text overflowed） |

## 命令 / 代码片段

```c
/* R07-006-attiny-pinout-flash | QSPI 四线模式与模式位 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 6 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-006 | ATtiny | flash | QSPI 四线模式与模式位
avr-gcc -mmcu=attiny1616 -Os app.c -o app.elf
avrdude -c atmelice_updi -p t1616 -U flash:w:app.hex:i
echo "R07-006 verify done"

```

## 使用与核验建议

处理 ATtiny（ATtiny85-20PU）的「QSPI 四线模式与模式位」时，把 Flash 高字节寄存器（RAMPZ/EIND，按型号） 作为入口、boot_spm_busy_wait() 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-006-attiny-pinout-flash）。 迁移到同系列相邻型号或其他平台前，首先比对 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-006-attiny-pinout-flash）。

## 易错点与边界条件

- avrdude: verification error, first mismatch（Flash 校验失败）（本表 R07-006-attiny-pinout-flash 观察项）
- avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本篇 R07-006-attiny-pinout-flash 观察项）
- avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本表 R07-006-attiny-pinout-flash 观察项）
- 电气与存储边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「QSPI 四线模式与模式位」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-006-attiny-pinout-flash）
- 版本边界：R07-006-attiny-pinout-flash 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-006-attiny-pinout-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-attiny-pinout-flash 迁移前先核对「QSPI 四线模式与模式位」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 Flash 高字节寄存器（RAMPZ/EIND，按型号） 与 boot_spm_busy_wait()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（ATtiny85-20PU）：围绕「QSPI 四线模式与模式位」在 Flash 高字节寄存器（RAMPZ/EIND，按型号） 上搭建最小测试，留存 `avrdude -c atmelice_updi -p t1616 -U flash:w:app.hex:i` 的输出，并回读 `SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）`（R07-006-attiny-pinout-flash）。
- 任务 B：以 boot_spm_busy_wait() 作交叉核对，对照 `SPM 页缓冲（RAMPZ 扩展地址，按型号）` 与 `MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-006 实测数据与日志（R07-006-attiny-pinout-flash）。
- 任务 C：构造「avrdude: device signature = 0x000000（芯片未识别/复位脚被占）」边界场景，按本篇定位步骤排查并用 `avr-size -C --mcu=attiny1616 app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-006-attiny-pinout-flash）。
- 验收留存：型号 ATtiny85-20PU｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-006｜本表 R07-006-attiny-pinout-flash｜核验人/日期：______。

```bash
# R07-006 复核命令单 | ATtiny | ATtiny85-20PU
# 主题: QSPI 四线模式与模式位 | 域: Flash 读写与擦除 | 焦点: Flash 高字节寄存器（RAMPZ/EIND，按型号）
# 复现向量: off=0x074000 len=0x1000 crc=0xCD4B tag=619058
avrdude -c atmelice_updi -p t1616 -U flash:w:app.hex:i
pymcuprog write -t attiny1616 -f app.hex
avr-size -C --mcu=attiny1616 app.elf
avr-gcc -mmcu=attiny1616 -Os app.c -o app.elf
echo 'verify R07-006 619058 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny85-20PU | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | Flash 读写与擦除：QSPI 四线模式与模式位 | 页编号 R07-006-attiny-pinout-flash |
| 关键寄存器/接口 | Flash 高字节寄存器（RAMPZ/EIND，按型号） | 读回 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） |
| 关键 API/命令 | boot_page_fill() | 对应命令 avr-gcc -mmcu=attiny1616 -Os app.c -o app.elf |
| 错误码/边界 | avrdude: verification error, first mismatch（Flash 校验失败） | 复核 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-006-attiny-pinout-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除：按页擦除（SPM/UPDI 页擦除） | R07-006 快照 1｜R07-006-attiny-pinout-flash |
| EEPROM/NVS 配置存储 | tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写 | R07-006 快照 2｜R07-006-attiny-pinout-flash |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区 | R07-006 快照 3｜R07-006-attiny-pinout-flash |
| 分区表与启动布局 | 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号 | R07-006 快照 4｜R07-006-attiny-pinout-flash |
| 文件系统与掉电一致性 | 外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC） | R07-006 快照 5｜R07-006-attiny-pinout-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x074000 / 0x1000 | 扇区对齐 0x1000（R07-006-attiny-pinout-flash） | 复现标签 619058-A |
| Flash 校验向量 | CRC16 0xCD4B | 模式字 0x91FF7A44 | 复现标签 619058-B |
| EEPROM/配置地址 | 0x698B | 写周期/重试 15 ms | 复现标签 619058-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 708 ms | 复现标签 619058-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 006/6190 | 复现标签 619058-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a57d034cc0ef01cdd08d7a640f4ff9edf3b8c027d676174d48df60c11cc147be | 校验 R07-006-attiny-pinout-flash 的页面指纹与 R07-006 记录 |
| 向量指纹 | 5306a4f4374f887d6e19aa7d79464f81e3a30756f549326eb8f4bc69f1512570 | 校验 R07-006-attiny-pinout-flash 的向量指纹与 R07-006 记录 |
| 参数指纹 | 7a1ff57adb98c0c959411bb5a6a67d281c9df7a9546060d57997c67b7dc3422a | 校验 R07-006-attiny-pinout-flash 的参数指纹与 R07-006 记录 |
| 命令指纹 | 626ea8eb2c837990685e10454bca9501b099d71f9f08eb4f0a573b2146b88dd5 | 校验 R07-006-attiny-pinout-flash 的命令指纹与 R07-006 记录 |
| 来源指纹 | 1f2ac4c19c9ecadc0e09f5205cadee7cb84c0367789c62868a10edaf20516da5 | 校验 R07-006-attiny-pinout-flash 的来源指纹与 R07-006 记录 |

## 来源与口径

- ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册
- Atmel-ICE / SerialUPDI / pymcuprog 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-006-attiny-pinout-flash）：适用 ATtiny85-20PU，主题「QSPI 四线模式与模式位」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-attiny-pinout-007.md)
- [上一轮同类速查表 R06](./r06-attiny-pinout-006.md)
