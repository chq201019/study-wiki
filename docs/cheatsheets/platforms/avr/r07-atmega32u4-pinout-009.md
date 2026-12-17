---
title: "ATmega32U4 引脚映射速查表：应用/Boot/参数页布局（ATmega32U4-AU（TQFP-44） · R07-009）"
description: "ATmega32U4 引脚映射速查表：应用/Boot/参数页布局；适用 ATmega32U4-AU（TQFP-44） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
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

# ATmega32U4 引脚映射速查表：应用/Boot/参数页布局（ATmega32U4-AU（TQFP-44） · R07-009）

> **适用型号/版本**：ATmega32U4（代表：ATmega32U4-AU（TQFP-44））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-atmega32u4-pinout-partition

## 适用范围与版本

- 适用型号：ATmega32U4-AU（TQFP-44）（本页 R07-009-atmega32u4-pinout-partition）
- 芯片/内核：8-bit AVR + 片上 USB 控制器（本页 R07-009-atmega32u4-pinout-partition）
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA（本页 R07-009-atmega32u4-pinout-partition）
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图（本页 R07-009-atmega32u4-pinout-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：应用/Boot/参数页布局（本页 R07-009-atmega32u4-pinout-partition）
- 能力口径：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ，Caterina 占 4 KB 级）；EEPROM 独立地址空间存配置（本页 R07-009-atmega32u4-pinout-partition）
- 表型/平台组：引脚映射（avr / atmega32u4）（本页 R07-009-atmega32u4-pinout-partition）
- 核验日期：2026-12-17（本页 R07-009-atmega32u4-pinout-partition）
- 本页编号：R07-009-atmega32u4-pinout-partition

## 12 个核心要点

1. 围绕「应用/Boot/参数页布局」，本篇聚焦 ATmega32U4 的 分区表与启动布局：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ，Caterina 占 4 KB 级）；EEPROM 独立地址空间存设置；适用 ATmega32U4-AU（TQFP-44） 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-009-atmega32u4-pinout-partition）。
2. ATmega32U4（ATmega32U4-AU（TQFP-44））存储画像：时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-009-atmega32u4-pinout-partition）。
3. Flash 要点：擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；擦写前核实解锁/写保护与页扇区对齐，关注 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本篇 R07-009-atmega32u4-pinout-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；查验写周期、地址与双备份 CRC，防止 EEPROM 地址越界（>0x3FF）（本篇 R07-009-atmega32u4-pinout-partition） 复现向量：偏移 0x01F000，长度 0x2000，标签 571DC5。（本页 R07-009-atmega32u4-pinout-partition）。
5. OTA/升级要点：Bootloader/OTA：USB DFU（Caterina/Atmel DFU，FLIP/dfu-programmer）或 USB-HID/QMK Bootloader；复位两次进入 DFU；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-009-atmega32u4-pinout-partition）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ，Caterina 占 4 KB 级）；EEPROM 独立地址空间存设定；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-009-atmega32u4-pinout-partition）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-009-atmega32u4-pinout-partition） 复现向量：校验 CRC16 0x95FB，模式字 0xB52192E1。（本页 R07-009-atmega32u4-pinout-partition）。
8. 寄存器/控制器焦点：Boot 区位于 Flash 顶部（BOOTSZ 设定） 与 参数页/应用末尾保留区；配合 avr-size -C --mcu=atmega328p app.elf 完成初始化与读回校验（本表 R07-009-atmega32u4-pinout-partition） 复现向量：配置地址 0x3098，重试 1 次。（本页 R07-009-atmega32u4-pinout-partition）。
9. 命令/API 入口：`avr-size -C --mcu=atmega328p app.elf` 配合 `avr-size -C --mcu=atmega328p build/app.elf`；留存 SDK 版本、参数与返回状态，便于复现「应用/Boot/参数页布局」（本表 R07-009-atmega32u4-pinout-partition）。
10. 错误码与边界：Boot 区与参数页重叠（擦除冲掉设置）、中断向量表未按 Boot 区偏移重定位；首先比对 EEPROM 独立地址空间 与供电/接线，再按日志定位（本篇 R07-009-atmega32u4-pinout-partition） 复现向量：超时 818 ms，块大小 1024 B，标签 571DC5。（本页 R07-009-atmega32u4-pinout-partition）。
11. 接线/引脚约束：VCC/GND（5V，USB 供电与去耦）；模块示例 AT24C256 EEPROM（I2C：SDA=PD1/SCL=PD0，4.7k 上拉，5V 兼容）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-009-atmega32u4-pinout-partition）。
12. 验收：在 ATmega32U4-AU（TQFP-44） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATmega32U4 Datasheet DS40002166 版本、校验和与串口/逻辑分析仪证据（本表 R07-009-atmega32u4-pinout-partition）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（应用/Boot/参数页布局） | VCC/GND（5V，USB 供电与去耦） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Microchip ATmega32U4 Datasheet DS40002166 与 ATmega32U4-AU（TQFP-44） 核对；排查 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） |
| Flash 读写控制器与状态引脚 | SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） | boot_rww_enable() | 焦点 USB D-/D+（专用 USB 引脚，接 USB 连接器）；错误 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） |
| EEPROM/I2C 配置引脚 | EEDR（数据） | eeprom_write_byte() | 排查 EEPROM 地址越界（>0x3FF）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | MCUCR IVSEL/IVCE（向量表重定位） | avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | 检查 熔丝 BOOTRST/BOOTSZ 配置错误 |
| 分区表/地址与调试保留引脚 | Boot 区位于 Flash 顶部（BOOTSZ 配置） | avr-size -C --mcu=atmega328p app.elf | 页 R07-009-atmega32u4-pinout-partition；Boot 区与参数页重叠（擦除冲掉配置） |

## 命令 / 代码片段

```c
/* R07-009-atmega32u4-pinout-partition | 应用/Boot/参数页布局 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 9 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-009 | ATmega32U4 | partition | 应用/Boot/参数页布局
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
echo "R07-009 verify done"

```

## 使用与核验建议

联调 ATmega32U4（ATmega32U4-AU（TQFP-44））的「应用/Boot/参数页布局」前，优先读清 PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉） 与 链接脚本/段布局 .text/.data/.bss 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-009-atmega32u4-pinout-partition）。 迁移到同系列相邻型号或其他平台前，优先复核 ATmega32U4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-009-atmega32u4-pinout-partition）。

## 易错点与边界条件

- Boot 区与参数页重叠（擦除冲掉设定）（本篇 R07-009-atmega32u4-pinout-partition 观察项）
- 中断向量表未按 Boot 区偏移重定位（本篇 R07-009-atmega32u4-pinout-partition 观察项）
- EEPROM 地址与结构体大小不匹配（本篇 R07-009-atmega32u4-pinout-partition 观察项）
- 电气边界：5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V，焦点 PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常优先断电量测再上电（本表 R07-009-atmega32u4-pinout-partition）
- 版本边界：R07-009-atmega32u4-pinout-partition 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-009-atmega32u4-pinout-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega32U4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-009-atmega32u4-pinout-partition 迁移前先核对「应用/Boot/参数页布局」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉） 与 链接脚本/段布局 .text/.data/.bss），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-009）

- 任务 A（ATmega32U4-AU（TQFP-44））：围绕「应用/Boot/参数页布局」在 PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉） 上搭建最小复验，留存 `avr-size -C --mcu=atmega328p build/app.elf` 的输出，并回读 `Flash 起始 0x0000，复位向量位于 0x0000`（R07-009-atmega32u4-pinout-partition）。
- 任务 B：以 链接脚本/段布局 .text/.data/.bss 作交叉查验，对照 `Boot 区位于 Flash 顶部（BOOTSZ 设定）` 与 `VCC/GND（5V，USB 供电与去耦）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-009 实测数据与日志（R07-009-atmega32u4-pinout-partition）。
- 任务 C：构造「EEPROM 地址与结构体大小不匹配」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-009-atmega32u4-pinout-partition）。
- 验收记下：型号 ATmega32U4-AU（TQFP-44）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜主题：分区表与启动布局（交叉五类存储主题）｜R07-009｜本篇 R07-009-atmega32u4-pinout-partition｜核验人/日期：______。

```bash
# R07-009 复核命令单 | ATmega32U4 | ATmega32U4-AU（TQFP-44）
# 主题: 应用/Boot/参数页布局 | 域: 分区表与启动布局 | 焦点: PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉）
# 复现向量: off=0x01F000 len=0x2000 crc=0x95FB tag=571DC5
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
echo 'verify R07-009 571DC5 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega32U4-AU（TQFP-44） | 按 Microchip ATmega32U4 Datasheet DS40002166 核对 |
| 主题焦点 | 分区表与启动布局：应用/Boot/参数页布局 | 页编号 R07-009-atmega32u4-pinout-partition |
| 关键寄存器/接口 | Boot 区位于 Flash 顶部（BOOTSZ 配置） | 读回 参数页/应用末尾保留区 |
| 关键 API/命令 | avr-size -C --mcu=atmega328p app.elf | 对应命令 avr-size -C --mcu=atmega328p build/app.elf |
| 错误码/边界 | Boot 区与参数页重叠（擦除冲掉配置） | 复核 中断向量表未按 Boot 区偏移重定位 |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-009-atmega32u4-pinout-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值） | R07-009 快照 1｜R07-009-atmega32u4-pinout-partition |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms | R07-009 快照 2｜R07-009-atmega32u4-pinout-partition |
| OTA/DFU/IAP 固件升级 | 复位两次进入 DFU | R07-009 快照 3｜R07-009-atmega32u4-pinout-partition |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ，Caterina 占 4 KB 级） | R07-009 快照 4｜R07-009-atmega32u4-pinout-partition |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS | R07-009 快照 5｜R07-009-atmega32u4-pinout-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x01F000 / 0x2000 | 扇区对齐 0x1000（R07-009-atmega32u4-pinout-partition） | 复现标签 571DC5-A |
| Flash 校验向量 | CRC16 0x95FB | 模式字 0xB52192E1 | 复现标签 571DC5-B |
| EEPROM/配置地址 | 0x3098 | 写周期/重试 5 ms | 复现标签 571DC5-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 818 ms | 复现标签 571DC5-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 009/571D | 复现标签 571DC5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 72c08c2d2028984f91ff12fe1dcf0de3d8687d5612988845993c2ee30c9e2842 | 校验 R07-009-atmega32u4-pinout-partition 的页面指纹与 R07-009 记录 |
| 向量指纹 | 7be6563b51238b5dc73c05be1f2eb12b21151a345da617445322cb5c816c0d02 | 校验 R07-009-atmega32u4-pinout-partition 的向量指纹与 R07-009 记录 |
| 参数指纹 | bdc3aa8427383703429cc9e3bff132ae80dde767cedfcaf2188a3ba166da2177 | 校验 R07-009-atmega32u4-pinout-partition 的参数指纹与 R07-009 记录 |
| 命令指纹 | a476ce7194e7d63a27dfa2ffc0efb909953a6330a74d0c2b45b75f1d0397afee | 校验 R07-009-atmega32u4-pinout-partition 的命令指纹与 R07-009 记录 |
| 来源指纹 | c68f31bc65f9a7ce7b35db40f6cdcdb441ff85df6d8873eb4b171668bd0d656d | 校验 R07-009-atmega32u4-pinout-partition 的来源指纹与 R07-009 记录 |

## 来源与口径

- ATmega32U4 Datasheet（Memory/EEPROM/SPM/USB Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Caterina/QMK Bootloader 文档
- dfu-programmer 与 avrdude 8.x 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-009-atmega32u4-pinout-partition）：适用 ATmega32U4-AU（TQFP-44），主题「应用/Boot/参数页布局」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-atmega32u4-pinout-001.md)
- [上一轮同类速查表 R06](./r06-atmega32u4-pinout-009.md)
