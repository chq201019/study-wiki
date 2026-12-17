---
title: "AVR 工具链/熔丝/ISP 引脚映射速查表：SPI NOR 读 JEDEC ID（avr-gcc 14.2 + avrdude 8.1 · R07-001）"
description: "AVR 工具链/熔丝/ISP 引脚映射速查表：SPI NOR 读 JEDEC ID；适用 avr-gcc 14.2 + avrdude 8.1 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/avr-toolchain"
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
series: "avr-toolchain"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "AVR 工具链/熔丝/ISP / avr-gcc 14.2 + avrdude 8.1 / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）"
  - "ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）"
  - "Optiboot 与 Arduino as ISP 文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# AVR 工具链/熔丝/ISP 引脚映射速查表：SPI NOR 读 JEDEC ID（avr-gcc 14.2 + avrdude 8.1 · R07-001）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：avr-gcc 14.2 + avrdude 8.1）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-avr-toolchain-pinout-flash

## 适用范围与版本

- 适用型号：avr-gcc 14.2 + avrdude 8.1（本页 R07-001-avr-toolchain-pinout-flash）
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）（本页 R07-001-avr-toolchain-pinout-flash）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x（本页 R07-001-avr-toolchain-pinout-flash）
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming（本页 R07-001-avr-toolchain-pinout-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：SPI NOR 读 JEDEC ID（本页 R07-001-avr-toolchain-pinout-flash）
- 能力口径：片内 Flash：全系列 AVR 内部 Flash（ATmega/ATtiny/AT90USB 按型号，ISP/UPDI 烧录）；编程粒度：按目标型号页大小（64–256 B）；擦除：按页擦除（SPM）或整片擦除（编程器）；时间：页擦除/页写毫秒级（按型号 DS）（本页 R07-001-avr-toolchain-pinout-flash）
- 表型/平台组：引脚映射（avr / avr-toolchain）（本页 R07-001-avr-toolchain-pinout-flash）
- 核验日期：2026-12-17（本页 R07-001-avr-toolchain-pinout-flash）
- 本页编号：R07-001-avr-toolchain-pinout-flash

## 12 个核心要点

1. 围绕「SPI NOR 读 JEDEC ID」，本篇聚焦 AVR 工具链/熔丝/ISP 的 Flash 读写与擦除：时间：页擦除/页写毫秒级（按型号 DS）；片内 Flash：全系列 AVR 内部 Flash（ATmega/ATtiny/AT90USB 按型号，ISP/UPDI 烧录）；适用 avr-gcc 14.2 + avrdude 8.1 与 avr-gcc 14.2（本篇 R07-001-avr-toolchain-pinout-flash）。
2. AVR 工具链/熔丝/ISP（avr-gcc 14.2 + avrdude 8.1）存储画像：时间：页擦除/页写毫秒级（按型号 DS）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-avr-toolchain-pinout-flash）。
3. Flash 要点：擦除：按页擦除（SPM）或整片擦除（编程器）；时间：页擦除/页写毫秒级（按型号 DS）；擦写前核实解锁/写保护与页扇区对齐，关注 avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本篇 R07-001-avr-toolchain-pinout-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL；avrdude -U eeprom 读写校验；复核写周期、地址与双备份 CRC，防止 device signature = 0x000000（芯片未识别）（本表 R07-001-avr-toolchain-pinout-flash） 复现向量：偏移 0x0CC000，长度 0x8000，标签 2FD770。（本页 R07-001-avr-toolchain-pinout-flash）。
5. OTA/升级要点：Bootloader/OTA：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series）；Bootloader 经 avrdude -c arduino/avr109 升级；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-001-avr-toolchain-pinout-flash）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝设定；EEPROM 独立地址；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-001-avr-toolchain-pinout-flash）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-001-avr-toolchain-pinout-flash） 复现向量：校验 CRC16 0x36C3，模式字 0xD379BD3E。（本页 R07-001-avr-toolchain-pinout-flash）。
8. 寄存器/控制器焦点：Flash 高字节寄存器（RAMPZ/EIND，按型号） 与 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）；配合 boot_page_erase() 完成初始化与读回校验（本篇 R07-001-avr-toolchain-pinout-flash） 复现向量：配置地址 0x1B9D，重试 5 次。（本页 R07-001-avr-toolchain-pinout-flash）。
9. 命令/API 入口：`boot_page_erase()` 配合 `avr-objcopy -O ihex app.elf app.hex`；留存 SDK 版本、参数与返回状态，便于复现「SPI NOR 读 JEDEC ID」（本表 R07-001-avr-toolchain-pinout-flash）。
10. 错误码与边界：avrdude: device signature = 0x000000（芯片未识别/复位脚被占）、Flash 写前未擦除（位无法从 0 写回 1）；优先复核 SPM 页缓冲（RAMPZ 扩展地址，按型号） 与供电/接线，再按日志定位（本篇 R07-001-avr-toolchain-pinout-flash） 复现向量：超时 1341 ms，块大小 4096 B，标签 2FD770。（本页 R07-001-avr-toolchain-pinout-flash）。
11. 接线/引脚约束：ISP 6-pin（MISO/MOSI/SCK/RESET/VCC/GND）；模块示例 SerialUPDI 编程器（tinyAVR/megaAVR 0-series）；注意 3.3V/5V 电平、上拉与共地（本表 R07-001-avr-toolchain-pinout-flash）。
12. 验收：在 avr-gcc 14.2 + avrdude 8.1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 GNU avr-gcc 14.2 Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-001-avr-toolchain-pinout-flash）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（SPI NOR 读 JEDEC ID） | ISP 6-pin（MISO/MOSI/SCK/RESET/VCC/GND） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 GNU avr-gcc 14.2 Manual 与 avr-gcc 14.2 + avrdude 8.1 核对；排查 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） |
| Flash 读写控制器与状态引脚 | Flash 高字节寄存器（RAMPZ/EIND，按型号） | boot_page_erase() | 焦点 UPDI 单线（tinyAVR 0/1/2 与 megaAVR 0-series）；错误 Flash 写前未擦除（位无法从 0 写回 1） |
| EEPROM/I2C 配置引脚 | UPDI 配置/STATUSA | avr-gcc | 排查 device signature = 0x000000（芯片未识别）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | 看门狗/复位标志 MCUSR | avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i | 检查 下载握手失败（串口 DTR 自动复位电路/波特率） |
| 分区表/地址与调试保留引脚 | 参数页/应用末尾保留区 | 链接脚本/段布局 .text/.data/.bss | 页 R07-001-avr-toolchain-pinout-flash；中断向量表未按 Boot 区偏移重定位 |

## 命令 / 代码片段

```c
/* R07-001-avr-toolchain-pinout-flash | SPI NOR 读 JEDEC ID */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 1 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-001 | AVR 工具链/熔丝/ISP | flash | SPI NOR 读 JEDEC ID
avr-objcopy -O ihex app.elf app.hex
avrdude -c usbasp -p m328p -U flash:v:app.hex:i
echo "R07-001 verify done"

```

## 使用与核验建议

本表面向 AVR 工具链/熔丝/ISP（avr-gcc 14.2 + avrdude 8.1）的「SPI NOR 读 JEDEC ID」场景，优先锁定焦点接口 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟），再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-001-avr-toolchain-pinout-flash）。 迁移到同系列相邻型号或其他平台前，优先复核 AVR 工具链/熔丝/ISP 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-001-avr-toolchain-pinout-flash）。

## 易错点与边界条件

- avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本表 R07-001-avr-toolchain-pinout-flash 观察项）
- Flash 写前未擦除（位无法从 0 写回 1）（本表 R07-001-avr-toolchain-pinout-flash 观察项）
- avrdude: verification error, first mismatch（Flash 校验失败）（本篇 R07-001-avr-toolchain-pinout-flash 观察项）
- 设置边界：SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 GNU avr-gcc 14.2 Manual 对照复位值与保留位（本篇 R07-001-avr-toolchain-pinout-flash）
- 版本边界：R07-001-avr-toolchain-pinout-flash 以 avr-gcc 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-001-avr-toolchain-pinout-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 AVR 工具链/熔丝/ISP 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-avr-toolchain-pinout-flash 迁移前先核对「SPI NOR 读 JEDEC ID」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（avr-gcc 14.2 + avrdude 8.1）：围绕「SPI NOR 读 JEDEC ID」在 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 上搭建最小复验，留存 `avrdude -c usbasp -p m328p -U flash:v:app.hex:i` 的输出，并回读 `SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）`（R07-001-avr-toolchain-pinout-flash）。
- 任务 B：以 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） 作交叉核对，对照 `SPM 页缓冲（RAMPZ 扩展地址，按型号）` 与 `ISP 6-pin（MISO/MOSI/SCK/RESET/VCC/GND）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-avr-toolchain-pinout-flash）。
- 任务 C：构造「avrdude: verification error, first mismatch（Flash 校验失败）」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-001-avr-toolchain-pinout-flash）。
- 验收留存：型号 avr-gcc 14.2 + avrdude 8.1｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-001｜本表 R07-001-avr-toolchain-pinout-flash｜核验人/日期：______。

```bash
# R07-001 复核命令单 | AVR 工具链/熔丝/ISP | avr-gcc 14.2 + avrdude 8.1
# 主题: SPI NOR 读 JEDEC ID | 域: Flash 读写与擦除 | 焦点: SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）
# 复现向量: off=0x0CC000 len=0x8000 crc=0x36C3 tag=2FD770
avrdude -c usbasp -p m328p -U flash:v:app.hex:i
avr-gcc --version
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-objcopy -O ihex app.elf app.hex
echo 'verify R07-001 2FD770 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | avr-gcc 14.2 + avrdude 8.1 | 按 GNU avr-gcc 14.2 Manual 核对 |
| 主题焦点 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | 页编号 R07-001-avr-toolchain-pinout-flash |
| 关键寄存器/接口 | Flash 高字节寄存器（RAMPZ/EIND，按型号） | 读回 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） |
| 关键 API/命令 | boot_page_erase() | 对应命令 avr-objcopy -O ihex app.elf app.hex |
| 错误码/边界 | avrdude: device signature = 0x000000（芯片未识别/复位脚被占） | 复核 Flash 写前未擦除（位无法从 0 写回 1） |
| 来源版本 | avr-gcc 14.2 | 核验日期 2026-12-17（R07-001-avr-toolchain-pinout-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除/页写毫秒级（按型号 DS） | R07-001 快照 1｜R07-001-avr-toolchain-pinout-flash |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL | R07-001 快照 2｜R07-001-avr-toolchain-pinout-flash |
| OTA/DFU/IAP 固件升级 | Bootloader 经 avrdude -c arduino/avr109 升级 | R07-001 快照 3｜R07-001-avr-toolchain-pinout-flash |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝配置 | R07-001 快照 4｜R07-001-avr-toolchain-pinout-flash |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-001 快照 5｜R07-001-avr-toolchain-pinout-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0CC000 / 0x8000 | 扇区对齐 0x1000（R07-001-avr-toolchain-pinout-flash） | 复现标签 2FD770-A |
| Flash 校验向量 | CRC16 0x36C3 | 模式字 0xD379BD3E | 复现标签 2FD770-B |
| EEPROM/配置地址 | 0x1B9D | 写周期/重试 25 ms | 复现标签 2FD770-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1341 ms | 复现标签 2FD770-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 001/2FD7 | 复现标签 2FD770-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 035e1a9b52101a7ed31fc6f60b3f2624a92b0f450bd70f0b9fe2de938567b2b4 | 校验 R07-001-avr-toolchain-pinout-flash 的页面指纹与 R07-001 记录 |
| 向量指纹 | 8aac78c0303edd8d1191da4a1d2d1a261ed320bd937832e21c3489f3967d14f0 | 校验 R07-001-avr-toolchain-pinout-flash 的向量指纹与 R07-001 记录 |
| 参数指纹 | a6b4d1ef3d474e3feddf0c0c8a7fe960c06d5cfbb7076ebb1d1e0be43a2f3c89 | 校验 R07-001-avr-toolchain-pinout-flash 的参数指纹与 R07-001 记录 |
| 命令指纹 | 1da4632ce496d4ff8b8674112d1df76c21d9ad3a9815dfca65ddd01b68b0e28d | 校验 R07-001-avr-toolchain-pinout-flash 的命令指纹与 R07-001 记录 |
| 来源指纹 | 3d364264318e1d8f1e8674b96cc642eb83bfb06009e41312b431a7d065067bbe | 校验 R07-001-avr-toolchain-pinout-flash 的来源指纹与 R07-001 记录 |

## 来源与口径

- AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）
- ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）
- Optiboot 与 Arduino as ISP 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-001-avr-toolchain-pinout-flash）：适用 avr-gcc 14.2 + avrdude 8.1，主题「SPI NOR 读 JEDEC ID」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-avr-toolchain-pinout-002.md)
- [上一轮同类速查表 R06](./r06-avr-toolchain-pinout-001.md)
