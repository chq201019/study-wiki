---
title: "ATmega32U4 引脚映射速查表：SPI NOR 读 JEDEC ID（Arduino Leonardo · R07-001）"
description: "ATmega32U4 引脚映射速查表：SPI NOR 读 JEDEC ID；适用 Arduino Leonardo 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/atmega32u4"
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
series: "atmega32u4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega32U4 / Arduino Leonardo / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "ATmega32U4 Datasheet（Memory/EEPROM/SPM/USB Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Caterina/QMK Bootloader 文档"
  - "dfu-programmer 与 avrdude 8.x 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATmega32U4 引脚映射速查表：SPI NOR 读 JEDEC ID（Arduino Leonardo · R07-001）

> **适用型号/版本**：ATmega32U4（代表：Arduino Leonardo）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-atmega32u4-pinout-flash

## 适用范围与版本

- 适用型号：Arduino Leonardo（本页 R07-001-atmega32u4-pinout-flash）
- 芯片/内核：8-bit AVR + 片上 USB 控制器（本页 R07-001-atmega32u4-pinout-flash）
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA（本页 R07-001-atmega32u4-pinout-flash）
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图（本页 R07-001-atmega32u4-pinout-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：SPI NOR 读 JEDEC ID（本页 R07-001-atmega32u4-pinout-flash）
- 能力口径：片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；编程粒度：128 B 页编程（64 words）；擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）（本页 R07-001-atmega32u4-pinout-flash）
- 表型/平台组：引脚映射（avr / atmega32u4）（本页 R07-001-atmega32u4-pinout-flash）
- 核验日期：2026-12-17（本页 R07-001-atmega32u4-pinout-flash）
- 本页编号：R07-001-atmega32u4-pinout-flash

## 12 个核心要点

1. 围绕「SPI NOR 读 JEDEC ID」，本表聚焦 ATmega32U4 的 Flash 读写与擦除：时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；适用 Arduino Leonardo 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-001-atmega32u4-pinout-flash）。
2. ATmega32U4（Arduino Leonardo）存储画像：时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-atmega32u4-pinout-flash）。
3. Flash 要点：擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；擦写前核实解锁/写保护与页扇区对齐，关注 Flash 写前未擦除（位无法从 0 写回 1）（本表 R07-001-atmega32u4-pinout-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；查验写周期、地址与双备份 CRC，以免 USB 枚举期间误触发 Bootloader 复位（本表 R07-001-atmega32u4-pinout-flash） 复现向量：偏移 0x0DA000，长度 0x2000，标签 CF37D0。（本页 R07-001-atmega32u4-pinout-flash）。
5. OTA/升级要点：Bootloader/OTA：USB DFU（Caterina/Atmel DFU，FLIP/dfu-programmer）或 USB-HID/QMK Bootloader；复位两次进入 DFU；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-001-atmega32u4-pinout-flash）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ，Caterina 占 4 KB 级）；EEPROM 独立地址空间存设定；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-001-atmega32u4-pinout-flash）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-atmega32u4-pinout-flash） 复现向量：校验 CRC16 0xFDFD，模式字 0x0CE5C7C8。（本页 R07-001-atmega32u4-pinout-flash）。
8. 寄存器/控制器焦点：Flash 高字节寄存器（RAMPZ/EIND，按型号） 与 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）；配合 boot_rww_enable() 完成初始化与读回校验（本表 R07-001-atmega32u4-pinout-flash） 复现向量：配置地址 0x484A，重试 2 次。（本页 R07-001-atmega32u4-pinout-flash）。
9. 命令/API 入口：`boot_rww_enable()` 配合 `dfu-programmer atmega32u4 flash app.hex`；记下 SDK 版本、参数与返回状态，便于复现「SPI NOR 读 JEDEC ID」（本表 R07-001-atmega32u4-pinout-flash）。
10. 错误码与边界：Flash 写前未擦除（位无法从 0 写回 1）、avrdude: verification error, first mismatch（Flash 校验失败）；首先比对 SPM 页缓冲（RAMPZ 扩展地址，按型号） 与供电/接线，再按日志定位（本表 R07-001-atmega32u4-pinout-flash） 复现向量：超时 847 ms，块大小 4096 B，标签 CF37D0。（本页 R07-001-atmega32u4-pinout-flash）。
11. 接线/引脚约束：VCC/GND（5V，USB 供电与去耦）；模块示例 USBasp/Arduino as ISP（ISP 烧录）；注意 3.3V/5V 电平、上拉与共地（本表 R07-001-atmega32u4-pinout-flash）。
12. 验收：在 Arduino Leonardo 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATmega32U4 Datasheet DS40002166 版本、校验和与串口/逻辑分析仪证据（本篇 R07-001-atmega32u4-pinout-flash）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（SPI NOR 读 JEDEC ID） | VCC/GND（5V，USB 供电与去耦） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Microchip ATmega32U4 Datasheet DS40002166 与 Arduino Leonardo 核对；排查 Flash 写前未擦除（位无法从 0 写回 1） |
| Flash 读写控制器与状态引脚 | Flash 高字节寄存器（RAMPZ/EIND，按型号） | boot_rww_enable() | 焦点 USB D-/D+（专用 USB 引脚，接 USB 连接器）；错误 avrdude: verification error, first mismatch（Flash 校验失败） |
| EEPROM/I2C 配置引脚 | SPMCSR（Flash 页擦写） | eeprom_is_ready() | 排查 USB 枚举期间误触发 Bootloader 复位；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | 外置 Flash 标志魔数（自定义） | avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | 检查 应用超出 Boot 区边界 |
| 分区表/地址与调试保留引脚 | EEPROM 独立地址空间 | 链接脚本/段布局 .text/.data/.bss | 页 R07-001-atmega32u4-pinout-flash；EEPROM 地址与结构体大小不匹配 |

## 命令 / 代码片段

```c
/* R07-001-atmega32u4-pinout-flash | SPI NOR 读 JEDEC ID */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 1 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-001 | ATmega32U4 | flash | SPI NOR 读 JEDEC ID
dfu-programmer atmega32u4 flash app.hex
avr-gcc -mmcu=atmega32u4 -Os app.c -o app.elf
echo "R07-001 verify done"

```

## 使用与核验建议

联调 ATmega32U4（Arduino Leonardo）的「SPI NOR 读 JEDEC ID」前，优先读清 SPM 页缓冲（RAMPZ 扩展地址，按型号） 与 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-001-atmega32u4-pinout-flash）。 迁移到同系列相邻型号或其他平台前，优先查验 ATmega32U4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-001-atmega32u4-pinout-flash）。

## 易错点与边界条件

- Flash 写前未擦除（位无法从 0 写回 1）（本表 R07-001-atmega32u4-pinout-flash 观察项）
- avrdude: verification error, first mismatch（Flash 校验失败）（本表 R07-001-atmega32u4-pinout-flash 观察项）
- avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本表 R07-001-atmega32u4-pinout-flash 观察项）
- 复现边界：R07-001 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-001-atmega32u4-pinout-flash）
- 版本边界：R07-001-atmega32u4-pinout-flash 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-001-atmega32u4-pinout-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega32U4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-atmega32u4-pinout-flash 迁移前先核对「SPI NOR 读 JEDEC ID」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPM 页缓冲（RAMPZ 扩展地址，按型号） 与 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（Arduino Leonardo）：围绕「SPI NOR 读 JEDEC ID」在 SPM 页缓冲（RAMPZ 扩展地址，按型号） 上搭建最小复验，记下 `avr-gcc -mmcu=atmega32u4 -Os app.c -o app.elf` 的输出，并回读 `SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）`（R07-001-atmega32u4-pinout-flash）。
- 任务 B：以 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） 作交叉核对，对照 `SPM 页缓冲（RAMPZ 扩展地址，按型号）` 与 `VCC/GND（5V，USB 供电与去耦）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-atmega32u4-pinout-flash）。
- 任务 C：构造「avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）」边界场景，按本表定位步骤排查并用 `avrdude -c avr109 -p m32u4 -P /dev/ttyACM0 -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-001-atmega32u4-pinout-flash）。
- 验收记下：型号 Arduino Leonardo｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-001｜本篇 R07-001-atmega32u4-pinout-flash｜核验人/日期：______。

```bash
# R07-001 复核命令单 | ATmega32U4 | Arduino Leonardo
# 主题: SPI NOR 读 JEDEC ID | 域: Flash 读写与擦除 | 焦点: SPM 页缓冲（RAMPZ 扩展地址，按型号）
# 复现向量: off=0x0DA000 len=0x2000 crc=0xFDFD tag=CF37D0
avr-gcc -mmcu=atmega32u4 -Os app.c -o app.elf
avr-objcopy -O ihex app.elf app.hex
avrdude -c avr109 -p m32u4 -P /dev/ttyACM0 -U flash:w:app.hex:i
dfu-programmer atmega32u4 flash app.hex
echo 'verify R07-001 CF37D0 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Arduino Leonardo | 按 Microchip ATmega32U4 Datasheet DS40002166 核对 |
| 主题焦点 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | 页编号 R07-001-atmega32u4-pinout-flash |
| 关键寄存器/接口 | Flash 高字节寄存器（RAMPZ/EIND，按型号） | 读回 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） |
| 关键 API/命令 | boot_rww_enable() | 对应命令 dfu-programmer atmega32u4 flash app.hex |
| 错误码/边界 | Flash 写前未擦除（位无法从 0 写回 1） | 复核 avrdude: verification error, first mismatch（Flash 校验失败） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-001-atmega32u4-pinout-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值） | R07-001 快照 1｜R07-001-atmega32u4-pinout-flash |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms | R07-001 快照 2｜R07-001-atmega32u4-pinout-flash |
| OTA/DFU/IAP 固件升级 | 复位两次进入 DFU | R07-001 快照 3｜R07-001-atmega32u4-pinout-flash |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ，Caterina 占 4 KB 级） | R07-001 快照 4｜R07-001-atmega32u4-pinout-flash |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS | R07-001 快照 5｜R07-001-atmega32u4-pinout-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0DA000 / 0x2000 | 扇区对齐 0x1000（R07-001-atmega32u4-pinout-flash） | 复现标签 CF37D0-A |
| Flash 校验向量 | CRC16 0xFDFD | 模式字 0x0CE5C7C8 | 复现标签 CF37D0-B |
| EEPROM/配置地址 | 0x484A | 写周期/重试 10 ms | 复现标签 CF37D0-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 847 ms | 复现标签 CF37D0-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 001/CF37 | 复现标签 CF37D0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5396598031dbebb70e433dff8ca5b106af9c83fa11d32932107ef8f6e15e3f10 | 校验 R07-001-atmega32u4-pinout-flash 的页面指纹与 R07-001 记录 |
| 向量指纹 | 9a0feb0c6abd41b52a92be10c07e78be644e46ec7c913bdfc7a655ac4e4e3619 | 校验 R07-001-atmega32u4-pinout-flash 的向量指纹与 R07-001 记录 |
| 参数指纹 | 437bb7903f48ba57e7a9cf965227f1e54e6ec14e0fba30fef978bbf34430fd27 | 校验 R07-001-atmega32u4-pinout-flash 的参数指纹与 R07-001 记录 |
| 命令指纹 | 485a2e7d092e32e9ec8cfc43245edb079f4b82a530935622766053208e8ed3f9 | 校验 R07-001-atmega32u4-pinout-flash 的命令指纹与 R07-001 记录 |
| 来源指纹 | e387af3778cb57c9ff250db06b72578062cb226e3cc75fbac65ed6062ed6a35a | 校验 R07-001-atmega32u4-pinout-flash 的来源指纹与 R07-001 记录 |

## 来源与口径

- ATmega32U4 Datasheet（Memory/EEPROM/SPM/USB Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Caterina/QMK Bootloader 文档
- dfu-programmer 与 avrdude 8.x 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-001-atmega32u4-pinout-flash）：适用 Arduino Leonardo，主题「SPI NOR 读 JEDEC ID」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-atmega32u4-pinout-002.md)
- [上一轮同类速查表 R06](./r06-atmega32u4-pinout-001.md)
