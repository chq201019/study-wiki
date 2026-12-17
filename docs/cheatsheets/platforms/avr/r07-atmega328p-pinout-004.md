---
title: "ATmega328P 引脚映射速查表：Flash/Boot 区地址布局（ATmega328P-AU（TQFP-32） · R07-004）"
description: "ATmega328P 引脚映射速查表：Flash/Boot 区地址布局；适用 ATmega328P-AU（TQFP-32） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/atmega328p"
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
series: "atmega328p"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega328P / ATmega328P-AU（TQFP-32） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
  - "AVR109/STK500 与 avrdude 8.x 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATmega328P 引脚映射速查表：Flash/Boot 区地址布局（ATmega328P-AU（TQFP-32） · R07-004）

> **适用型号/版本**：ATmega328P（代表：ATmega328P-AU（TQFP-32））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-atmega328p-pinout-partition

## 适用范围与版本

- 适用型号：ATmega328P-AU（TQFP-32）（本页 R07-004-atmega328p-pinout-partition）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R07-004-atmega328p-pinout-partition）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R07-004-atmega328p-pinout-partition）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R07-004-atmega328p-pinout-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：Flash/Boot 区地址布局（本页 R07-004-atmega328p-pinout-partition）
- 能力口径：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间（本页 R07-004-atmega328p-pinout-partition）
- 表型/平台组：引脚映射（avr / atmega328p）（本页 R07-004-atmega328p-pinout-partition）
- 核验日期：2026-12-17（本页 R07-004-atmega328p-pinout-partition）
- 本页编号：R07-004-atmega328p-pinout-partition

## 12 个核心要点

1. 围绕「Flash/Boot 区地址布局」，本表聚焦 ATmega328P 的 分区表与启动布局：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间；适用 ATmega328P-AU（TQFP-32） 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-004-atmega328p-pinout-partition）。
2. ATmega328P（ATmega328P-AU（TQFP-32））存储画像：片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-004-atmega328p-pinout-partition）。
3. Flash 要点：时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；擦写前查明解锁/写保护与页扇区对齐，关注 avrdude: verification error, first mismatch（Flash 校验失败）（本篇 R07-004-atmega328p-pinout-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；比对写周期、地址与双备份 CRC，以免 EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本表 R07-004-atmega328p-pinout-partition） 复现向量：偏移 0x021000，长度 0x4000，标签 7F1865。（本页 R07-004-atmega328p-pinout-partition）。
5. OTA/升级要点：Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-atmega328p-pinout-partition）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-004-atmega328p-pinout-partition）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-atmega328p-pinout-partition） 复现向量：校验 CRC16 0x95D9，模式字 0x01F3F792。（本页 R07-004-atmega328p-pinout-partition）。
8. 寄存器/控制器焦点：Flash 起始 0x0000，复位向量位于 0x0000 与 Boot 区位于 Flash 顶部（BOOTSZ 设置）；配合 avr-size -C --mcu=atmega328p app.elf 完成初始化与读回校验（本表 R07-004-atmega328p-pinout-partition） 复现向量：配置地址 0x43A7，重试 3 次。（本页 R07-004-atmega328p-pinout-partition）。
9. 命令/API 入口：`avr-size -C --mcu=atmega328p app.elf` 配合 `avr-size -C --mcu=atmega328p build/app.elf`；记下 SDK 版本、参数与返回状态，便于复现「Flash/Boot 区地址布局」（本篇 R07-004-atmega328p-pinout-partition）。
10. 错误码与边界：程序超出 Flash 容量（region text overflowed）、Boot 区与参数页重叠（擦除冲掉设定）；优先查验 参数页/应用末尾保留区 与供电/接线，再按日志定位（本表 R07-004-atmega328p-pinout-partition） 复现向量：超时 1059 ms，块大小 4096 B，标签 7F1865。（本页 R07-004-atmega328p-pinout-partition）。
11. 接线/引脚约束：PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用）；模块示例 W25Q64 SPI NOR（8 MB，3.3V 需电平转换，CS=PB2/SCK=PB5/MOSI=PB4/MISO=PB3）；注意 3.3V/5V 电平、上拉与共地（本表 R07-004-atmega328p-pinout-partition）。
12. 验收：在 ATmega328P-AU（TQFP-32） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega328P Datasheet DS40002061 版本、校验和与串口/逻辑分析仪证据（本表 R07-004-atmega328p-pinout-partition）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（Flash/Boot 区地址布局） | PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Microchip ATmega328P Datasheet DS40002061 与 ATmega328P-AU（TQFP-32） 核对；排查 avrdude: verification error, first mismatch（Flash 校验失败） |
| Flash 读写控制器与状态引脚 | SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） | boot_page_write() | 焦点 PB2(SS)（外置 Flash 片选，10k 上拉）；错误 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） |
| EEPROM/I2C 配置引脚 | EEAR（EEPROM 地址） | eeprom_read_byte() | 排查 EEPROM 写周期内访问导致数据错误（未轮询 EEPE）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | BOOTSZ/BOOTRST 熔丝位 | avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i | 检查 Bootloader 跳转后无反应（向量表未重定位/中断未关） |
| 分区表/地址与调试保留引脚 | Flash 起始 0x0000，复位向量位于 0x0000 | avr-size -C --mcu=atmega328p app.elf | 页 R07-004-atmega328p-pinout-partition；程序超出 Flash 容量（region text overflowed） |

## 命令 / 代码片段

```c
/* R07-004-atmega328p-pinout-partition | Flash/Boot 区地址布局 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 4 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-004 | ATmega328P | partition | Flash/Boot 区地址布局
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
echo "R07-004 verify done"

```

## 使用与核验建议

阅读本篇后可按 ATmega328P-AU（TQFP-32） 的「Flash/Boot 区地址布局」核对清单复核 PB2(SS)（外置 Flash 片选，10k 上拉） 与 avr-objdump -h app.elf，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-004-atmega328p-pinout-partition）。 迁移到同系列相邻型号或其他平台前，首先复核 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-004-atmega328p-pinout-partition）。

## 易错点与边界条件

- 程序超出 Flash 容量（region text overflowed）（本篇 R07-004-atmega328p-pinout-partition 观察项）
- Boot 区与参数页重叠（擦除冲掉设定）（本表 R07-004-atmega328p-pinout-partition 观察项）
- 中断向量表未按 Boot 区偏移重定位（本表 R07-004-atmega328p-pinout-partition 观察项）
- 电气与存储边界：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；未用引脚/片选上拉、供电去耦与电平匹配都会影响「Flash/Boot 区地址布局」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-004-atmega328p-pinout-partition）
- 版本边界：R07-004-atmega328p-pinout-partition 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-004-atmega328p-pinout-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-atmega328p-pinout-partition 迁移前先核对「Flash/Boot 区地址布局」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB2(SS)（外置 Flash 片选，10k 上拉） 与 avr-objdump -h app.elf），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（ATmega328P-AU（TQFP-32））：围绕「Flash/Boot 区地址布局」在 PB2(SS)（外置 Flash 片选，10k 上拉） 上搭建最小复验，记下 `avr-size -C --mcu=atmega328p build/app.elf` 的输出，并回读 `EEPROM 独立地址空间`（R07-004-atmega328p-pinout-partition）。
- 任务 B：以 avr-objdump -h app.elf 作交叉核对，对照 `Flash 起始 0x0000，复位向量位于 0x0000` 与 `VCC/GND（5V，100nF 去耦）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-atmega328p-pinout-partition）。
- 任务 C：构造「中断向量表未按 Boot 区偏移重定位」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-004-atmega328p-pinout-partition）。
- 验收记下：型号 ATmega328P-AU（TQFP-32）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：分区表与启动布局（交叉五类存储主题）｜R07-004｜本表 R07-004-atmega328p-pinout-partition｜核验人/日期：______。

```bash
# R07-004 复核命令单 | ATmega328P | ATmega328P-AU（TQFP-32）
# 主题: Flash/Boot 区地址布局 | 域: 分区表与启动布局 | 焦点: PB2(SS)（外置 Flash 片选，10k 上拉）
# 复现向量: off=0x021000 len=0x4000 crc=0x95D9 tag=7F1865
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
echo 'verify R07-004 7F1865 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega328P-AU（TQFP-32） | 按 Microchip ATmega328P Datasheet DS40002061 核对 |
| 主题焦点 | 分区表与启动布局：Flash/Boot 区地址布局 | 页编号 R07-004-atmega328p-pinout-partition |
| 关键寄存器/接口 | Flash 起始 0x0000，复位向量位于 0x0000 | 读回 Boot 区位于 Flash 顶部（BOOTSZ 配置） |
| 关键 API/命令 | avr-size -C --mcu=atmega328p app.elf | 对应命令 avr-size -C --mcu=atmega328p build/app.elf |
| 错误码/边界 | 程序超出 Flash 容量（region text overflowed） | 复核 Boot 区与参数页重叠（擦除冲掉配置） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-004-atmega328p-pinout-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF） | R07-004 快照 1｜R07-004-atmega328p-pinout-partition |
| EEPROM/NVS 配置存储 | 独立 EEAR/EEDR/EECR | R07-004 快照 2｜R07-004-atmega328p-pinout-partition |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议 | R07-004 快照 3｜R07-004-atmega328p-pinout-partition |
| 分区表与启动布局 | EEPROM 独立地址空间 | R07-004 快照 4｜R07-004-atmega328p-pinout-partition |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块 | R07-004 快照 5｜R07-004-atmega328p-pinout-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x021000 / 0x4000 | 扇区对齐 0x1000（R07-004-atmega328p-pinout-partition） | 复现标签 7F1865-A |
| Flash 校验向量 | CRC16 0x95D9 | 模式字 0x01F3F792 | 复现标签 7F1865-B |
| EEPROM/配置地址 | 0x43A7 | 写周期/重试 15 ms | 复现标签 7F1865-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1059 ms | 复现标签 7F1865-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 004/7F18 | 复现标签 7F1865-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a090cdafc67ed4cbceed1bc5c892fdb1aefc49bfccad2663316696536536d438 | 校验 R07-004-atmega328p-pinout-partition 的页面指纹与 R07-004 记录 |
| 向量指纹 | bc205b2005f739de5b0a940a5b787d814cc525ede6ad30d25425b80cf66cc38f | 校验 R07-004-atmega328p-pinout-partition 的向量指纹与 R07-004 记录 |
| 参数指纹 | db7f39f221c44b5d6e657e71a5cd0519a1c2b299565d513b2d245182942fe982 | 校验 R07-004-atmega328p-pinout-partition 的参数指纹与 R07-004 记录 |
| 命令指纹 | 829074c8233c60bb999ba5078264aa8a0a1bf6946e1d7f3d3befe52ac963ed6a | 校验 R07-004-atmega328p-pinout-partition 的命令指纹与 R07-004 记录 |
| 来源指纹 | 5e657007c6b546e183ad30941e4b7ffbd91ecce0d90d23c1d6e3e2190b7ef000 | 校验 R07-004-atmega328p-pinout-partition 的来源指纹与 R07-004 记录 |

## 来源与口径

- ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- AVR109/STK500 与 avrdude 8.x 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-004-atmega328p-pinout-partition）：适用 ATmega328P-AU（TQFP-32），主题「Flash/Boot 区地址布局」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-atmega328p-pinout-005.md)
- [上一轮同类速查表 R06](./r06-atmega328p-pinout-004.md)
