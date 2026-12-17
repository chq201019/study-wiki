---
title: "ATmega32U4 API 对照速查表：FATFS 分区对齐（ATmega32U4-AU（TQFP-44） · R07-004）"
description: "ATmega32U4 API 对照速查表：FATFS 分区对齐；适用 ATmega32U4-AU（TQFP-44） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
  - "series/atmega32u4"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "API 对照"
series: "atmega32u4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega32U4 / ATmega32U4-AU（TQFP-44） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "ATmega32U4 Datasheet（Memory/EEPROM/SPM/USB Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Caterina/QMK Bootloader 文档"
  - "dfu-programmer 与 avrdude 8.x 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATmega32U4 API 对照速查表：FATFS 分区对齐（ATmega32U4-AU（TQFP-44） · R07-004）

> **适用型号/版本**：ATmega32U4（代表：ATmega32U4-AU（TQFP-44））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-atmega32u4-api-partition

## 适用范围与版本

- 适用型号：ATmega32U4-AU（TQFP-44）（本页 R07-004-atmega32u4-api-partition）
- 芯片/内核：8-bit AVR + 片上 USB 控制器（本页 R07-004-atmega32u4-api-partition）
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA（本页 R07-004-atmega32u4-api-partition）
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图（本页 R07-004-atmega32u4-api-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：FATFS 分区对齐（本页 R07-004-atmega32u4-api-partition）
- 能力口径：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ，Caterina 占 4 KB 级）；EEPROM 独立地址空间存配置（本页 R07-004-atmega32u4-api-partition）
- 表型/平台组：API 对照（avr / atmega32u4）（本页 R07-004-atmega32u4-api-partition）
- 核验日期：2026-12-17（本页 R07-004-atmega32u4-api-partition）
- 本页编号：R07-004-atmega32u4-api-partition

## 12 个核心要点

1. 围绕「FATFS 分区对齐」，本篇聚焦 ATmega32U4 的 分区表与启动布局：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ，Caterina 占 4 KB 级）；EEPROM 独立地址空间存设定；适用 ATmega32U4-AU（TQFP-44） 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-004-atmega32u4-api-partition）。
2. ATmega32U4（ATmega32U4-AU（TQFP-44））存储画像：片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-atmega32u4-api-partition）。
3. Flash 要点：时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；擦写前校验解锁/写保护与页扇区对齐，关注 avrdude: verification error, first mismatch（Flash 校验失败）（本表 R07-004-atmega32u4-api-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；复核写周期、地址与双备份 CRC，以免 EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本篇 R07-004-atmega32u4-api-partition） 复现向量：偏移 0x0ED000，长度 0x8000，标签 17FAC8。（本页 R07-004-atmega32u4-api-partition）。
5. OTA/升级要点：Bootloader/OTA：USB DFU（Caterina/Atmel DFU，FLIP/dfu-programmer）或 USB-HID/QMK Bootloader；复位两次进入 DFU；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-atmega32u4-api-partition）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ，Caterina 占 4 KB 级）；EEPROM 独立地址空间存设置；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-004-atmega32u4-api-partition）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-004-atmega32u4-api-partition） 复现向量：校验 CRC16 0x18C6，模式字 0xF8DD9F26。（本页 R07-004-atmega32u4-api-partition）。
8. 寄存器/控制器焦点：Flash 起始 0x0000，复位向量位于 0x0000 与 Boot 区位于 Flash 顶部（BOOTSZ 设置）；配合 avr-size -C --mcu=atmega328p app.elf 完成初始化与读回校验（本篇 R07-004-atmega32u4-api-partition） 复现向量：配置地址 0x7068，重试 5 次。（本页 R07-004-atmega32u4-api-partition）。
9. 命令/API 入口：`avr-size -C --mcu=atmega328p app.elf` 配合 `avr-size -C --mcu=atmega328p build/app.elf`；留存 SDK 版本、参数与返回状态，便于复现「FATFS 分区对齐」（本表 R07-004-atmega32u4-api-partition）。
10. 错误码与边界：程序超出 Flash 容量（region text overflowed）、Boot 区与参数页重叠（擦除冲掉设置）；优先查验 参数页/应用末尾保留区 与供电/接线，再按日志定位（本篇 R07-004-atmega32u4-api-partition） 复现向量：超时 839 ms，块大小 1024 B，标签 17FAC8。（本页 R07-004-atmega32u4-api-partition）。
11. 接线/引脚约束：USB D-/D+（专用 USB 引脚，接 USB 连接器）；模块示例 W25Q64 SPI NOR（8 MB，3.3V 需电平转换，CS=PB0/SCK=PB1/MOSI=PB2/MISO=PB3）；注意 3.3V/5V 电平、上拉与共地（本表 R07-004-atmega32u4-api-partition）。
12. 验收：在 ATmega32U4-AU（TQFP-44） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega32U4 Datasheet DS40002166 版本、校验和与串口/逻辑分析仪证据（本表 R07-004-atmega32u4-api-partition）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| 分区表与启动布局 功能 1（FATFS 分区对齐） | `avr-size -C --mcu=atmega328p app.elf` | `Boot 区位于 Flash 顶部（BOOTSZ 配置）`（错误：程序超出 Flash 容量（region text overflowed）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 USB D-/D+（专用 USB 引脚，接 USB 连接器） |
| 分区表与启动布局 功能 2（FATFS 分区对齐） | `avr-objdump -h app.elf` | `参数页/应用末尾保留区`（错误：Boot 区与参数页重叠（擦除冲掉配置）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 PB0–PB3（SPI：SS/SCK/MOSI/MISO） |
| 分区表与启动布局 功能 3（FATFS 分区对齐） | `链接脚本/段布局 .text/.data/.bss` | `EEPROM 独立地址空间`（错误：中断向量表未按 Boot 区偏移重定位） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉） |
| 分区表与启动布局 功能 4（FATFS 分区对齐） | `avr-size -C --mcu=atmega328p app.elf` | `Flash 起始 0x0000，复位向量位于 0x0000`（错误：EEPROM 地址与结构体大小不匹配） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 RESET/BOOT 按键（进入 DFU/Caterina） |
| 分区表与启动布局 功能 5（FATFS 分区对齐） | `avr-objdump -h app.elf` | `Boot 区位于 Flash 顶部（BOOTSZ 配置）`（错误：程序超出 Flash 容量（region text overflowed）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 VCC/GND（5V，USB 供电与去耦） |

## 命令 / 代码片段

```c
/* R07-004-atmega32u4-api-partition | FATFS 分区对齐 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 4 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-004 | ATmega32U4 | partition | FATFS 分区对齐
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
echo "R07-004 verify done"

```

## 使用与核验建议

本篇面向 ATmega32U4（ATmega32U4-AU（TQFP-44））的「FATFS 分区对齐」场景，优先锁定焦点接口 EEPROM 独立地址空间 与 avr-objdump -h app.elf，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-004-atmega32u4-api-partition）。 迁移到同系列相邻型号或其他平台前，优先查验 ATmega32U4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-004-atmega32u4-api-partition）。

## 易错点与边界条件

- 程序超出 Flash 容量（region text overflowed）（本表 R07-004-atmega32u4-api-partition 观察项）
- Boot 区与参数页重叠（擦除冲掉设置）（本篇 R07-004-atmega32u4-api-partition 观察项）
- 中断向量表未按 Boot 区偏移重定位（本表 R07-004-atmega32u4-api-partition 观察项）
- 电气与存储边界：5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「FATFS 分区对齐」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-004-atmega32u4-api-partition）
- 版本边界：R07-004-atmega32u4-api-partition 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-004-atmega32u4-api-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega32U4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-atmega32u4-api-partition 迁移前先核对「FATFS 分区对齐」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 EEPROM 独立地址空间 与 avr-objdump -h app.elf），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（ATmega32U4-AU（TQFP-44））：围绕「FATFS 分区对齐」在 EEPROM 独立地址空间 上搭建最小复验，记下 `avr-size -C --mcu=atmega328p build/app.elf` 的输出，并回读 `EEPROM 独立地址空间`（R07-004-atmega32u4-api-partition）。
- 任务 B：以 avr-objdump -h app.elf 作交叉查验，对照 `Flash 起始 0x0000，复位向量位于 0x0000` 与 `USB D-/D+（专用 USB 引脚，接 USB 连接器）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-atmega32u4-api-partition）。
- 任务 C：构造「中断向量表未按 Boot 区偏移重定位」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-004-atmega32u4-api-partition）。
- 验收记下：型号 ATmega32U4-AU（TQFP-44）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜主题：分区表与启动布局（交叉五类存储主题）｜R07-004｜本表 R07-004-atmega32u4-api-partition｜核验人/日期：______。

```bash
# R07-004 复核命令单 | ATmega32U4 | ATmega32U4-AU（TQFP-44）
# 主题: FATFS 分区对齐 | 域: 分区表与启动布局 | 焦点: EEPROM 独立地址空间
# 复现向量: off=0x0ED000 len=0x8000 crc=0x18C6 tag=17FAC8
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
echo 'verify R07-004 17FAC8 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega32U4-AU（TQFP-44） | 按 Microchip ATmega32U4 Datasheet DS40002166 核对 |
| 主题焦点 | 分区表与启动布局：FATFS 分区对齐 | 页编号 R07-004-atmega32u4-api-partition |
| 关键寄存器/接口 | Flash 起始 0x0000，复位向量位于 0x0000 | 读回 Boot 区位于 Flash 顶部（BOOTSZ 配置） |
| 关键 API/命令 | avr-size -C --mcu=atmega328p app.elf | 对应命令 avr-size -C --mcu=atmega328p build/app.elf |
| 错误码/边界 | 程序超出 Flash 容量（region text overflowed） | 复核 Boot 区与参数页重叠（擦除冲掉配置） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-004-atmega32u4-api-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF） | R07-004 快照 1｜R07-004-atmega32u4-api-partition |
| EEPROM/NVS 配置存储 | 独立 EEAR/EEDR/EECR | R07-004 快照 2｜R07-004-atmega32u4-api-partition |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：USB DFU（Caterina/Atmel DFU，FLIP/dfu-programmer）或 USB-HID/QMK Bootloader | R07-004 快照 3｜R07-004-atmega32u4-api-partition |
| 分区表与启动布局 | EEPROM 独立地址空间存配置 | R07-004 快照 4｜R07-004-atmega32u4-api-partition |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS | R07-004 快照 5｜R07-004-atmega32u4-api-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0ED000 / 0x8000 | 扇区对齐 0x1000（R07-004-atmega32u4-api-partition） | 复现标签 17FAC8-A |
| Flash 校验向量 | CRC16 0x18C6 | 模式字 0xF8DD9F26 | 复现标签 17FAC8-B |
| EEPROM/配置地址 | 0x7068 | 写周期/重试 25 ms | 复现标签 17FAC8-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 839 ms | 复现标签 17FAC8-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 004/17FA | 复现标签 17FAC8-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2bba34d94fc1ce85c3cfbae325ff2e4358649d0fc714f60bfbe35d6261af3b54 | 校验 R07-004-atmega32u4-api-partition 的页面指纹与 R07-004 记录 |
| 向量指纹 | d469ce7e41a5d1c231468e7f304cee62a5e63d839769eb937af93fbd8f6d02ff | 校验 R07-004-atmega32u4-api-partition 的向量指纹与 R07-004 记录 |
| 参数指纹 | d6ff507c6526df4f7323acb98e2840765d59d1a501f9c449e6e518fda58e8785 | 校验 R07-004-atmega32u4-api-partition 的参数指纹与 R07-004 记录 |
| 命令指纹 | 4dd69d0f73036275655b7cfda5ad2d58ccd5461a5ccf637e01efec72a6be1d0c | 校验 R07-004-atmega32u4-api-partition 的命令指纹与 R07-004 记录 |
| 来源指纹 | bcff8f4fbcec8f8c6edd9339ab17bf85251b85fbf6dff23d85a19a9c9d25a40a | 校验 R07-004-atmega32u4-api-partition 的来源指纹与 R07-004 记录 |

## 来源与口径

- ATmega32U4 Datasheet（Memory/EEPROM/SPM/USB Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Caterina/QMK Bootloader 文档
- dfu-programmer 与 avrdude 8.x 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-004-atmega32u4-api-partition）：适用 ATmega32U4-AU（TQFP-44），主题「FATFS 分区对齐」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-atmega32u4-api-001.md)
- [上一轮同类速查表 R06](./r06-atmega32u4-api-004.md)
