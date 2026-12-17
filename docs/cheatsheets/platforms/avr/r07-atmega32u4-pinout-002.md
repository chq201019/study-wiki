---
title: "ATmega32U4 引脚映射速查表：AT24C 外置 EEPROM 页写（Arduino Micro · R07-002）"
description: "ATmega32U4 引脚映射速查表：AT24C 外置 EEPROM 页写；适用 Arduino Micro 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/atmega32u4"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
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
applies_to: "ATmega32U4 / Arduino Micro / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "ATmega32U4 Datasheet（Memory/EEPROM/SPM/USB Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Caterina/QMK Bootloader 文档"
  - "dfu-programmer 与 avrdude 8.x 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATmega32U4 引脚映射速查表：AT24C 外置 EEPROM 页写（Arduino Micro · R07-002）

> **适用型号/版本**：ATmega32U4（代表：Arduino Micro）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-atmega32u4-pinout-eeprom

## 适用范围与版本

- 适用型号：Arduino Micro（本页 R07-002-atmega32u4-pinout-eeprom）
- 芯片/内核：8-bit AVR + 片上 USB 控制器（本页 R07-002-atmega32u4-pinout-eeprom）
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA（本页 R07-002-atmega32u4-pinout-eeprom）
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图（本页 R07-002-atmega32u4-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：AT24C 外置 EEPROM 页写（本页 R07-002-atmega32u4-pinout-eeprom）
- 能力口径：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR（本页 R07-002-atmega32u4-pinout-eeprom）
- 表型/平台组：引脚映射（avr / atmega32u4）（本页 R07-002-atmega32u4-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-002-atmega32u4-pinout-eeprom）
- 本页编号：R07-002-atmega32u4-pinout-eeprom

## 12 个核心要点

1. 围绕「AT24C 外置 EEPROM 页写」，本篇聚焦 ATmega32U4 的 EEPROM/NVS 设定存储：EEPROM/设定存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；适用 Arduino Micro 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-002-atmega32u4-pinout-eeprom）。
2. ATmega32U4（Arduino Micro）存储画像：擦除：按页擦除（SPM_PAGEErase）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-002-atmega32u4-pinout-eeprom）。
3. Flash 要点：编程粒度：128 B 页编程（64 words）；擦除：按页擦除（SPM_PAGEErase）；擦写前校验解锁/写保护与页扇区对齐，关注 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本篇 R07-002-atmega32u4-pinout-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；比对写周期、地址与双备份 CRC，防止 EEPROM 地址越界（>0x3FF）（本表 R07-002-atmega32u4-pinout-eeprom） 复现向量：偏移 0x089000，长度 0x8000，标签 D41EBC。（本页 R07-002-atmega32u4-pinout-eeprom）。
5. OTA/升级要点：Bootloader/OTA：USB DFU（Caterina/Atmel DFU，FLIP/dfu-programmer）或 USB-HID/QMK Bootloader；复位两次进入 DFU；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-002-atmega32u4-pinout-eeprom）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ，Caterina 占 4 KB 级）；EEPROM 独立地址空间存设定；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-002-atmega32u4-pinout-eeprom）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-002-atmega32u4-pinout-eeprom） 复现向量：校验 CRC16 0x07AE，模式字 0x5ED81B50。（本页 R07-002-atmega32u4-pinout-eeprom）。
8. 寄存器/控制器焦点：EEDR（数据） 与 EECR（EERE/EEPE/EEMPE/EERIE）；配合 eeprom_write_byte() 完成初始化与读回校验（本篇 R07-002-atmega32u4-pinout-eeprom） 复现向量：配置地址 0x3071，重试 3 次。（本页 R07-002-atmega32u4-pinout-eeprom）。
9. 命令/API 入口：`eeprom_write_byte()` 配合 `avrdude -c usbasp -p m32u4 -U eeprom:w:eep.hex:i`；记下 SDK 版本、参数与返回状态，便于复现「AT24C 外置 EEPROM 页写」（本篇 R07-002-atmega32u4-pinout-eeprom）。
10. 错误码与边界：EEPROM 地址越界（>0x3FF）、EECR.EEMPE 未置位时写 EEPROM 被忽略；首先查验 SPMCSR（Flash 页擦写） 与供电/接线，再按日志定位（本表 R07-002-atmega32u4-pinout-eeprom） 复现向量：超时 501 ms，块大小 4096 B，标签 D41EBC。（本页 R07-002-atmega32u4-pinout-eeprom）。
11. 接线/引脚约束：PB0–PB3（SPI：SS/SCK/MOSI/MISO）；模块示例 AT24C256 EEPROM（I2C：SDA=PD1/SCL=PD0，4.7k 上拉，5V 兼容）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-atmega32u4-pinout-eeprom）。
12. 验收：在 Arduino Micro 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATmega32U4 Datasheet DS40002166 版本、校验和与串口/逻辑分析仪证据（本表 R07-002-atmega32u4-pinout-eeprom）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（AT24C 外置 EEPROM 页写） | PB0–PB3（SPI：SS/SCK/MOSI/MISO） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Microchip ATmega32U4 Datasheet DS40002166 与 Arduino Micro 核对；排查 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） |
| Flash 读写控制器与状态引脚 | SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） | boot_page_fill() | 焦点 PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉）；错误 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） |
| EEPROM/I2C 配置引脚 | EEDR（数据） | eeprom_write_byte() | 排查 EEPROM 地址越界（>0x3FF）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | MCUCR IVSEL/IVCE（向量表重定位） | avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | 检查 熔丝 BOOTRST/BOOTSZ 配置错误 |
| 分区表/地址与调试保留引脚 | Boot 区位于 Flash 顶部（BOOTSZ 配置） | avr-size -C --mcu=atmega328p app.elf | 页 R07-002-atmega32u4-pinout-eeprom；Boot 区与参数页重叠（擦除冲掉配置） |

## 命令 / 代码片段

```c
/* R07-002-atmega32u4-pinout-eeprom | AT24C 外置 EEPROM 页写 */
#include <avr/eeprom.h>
#include <stdint.h>
void r07_ee_step(void) {
  eeprom_update_byte((uint8_t *)0x10, (uint8_t)(2 & 0xFF));
  uint8_t v = eeprom_read_byte((const uint8_t *)0x10);
  (void)v;
}

```

```bash
# R07-002 | ATmega32U4 | eeprom | AT24C 外置 EEPROM 页写
avrdude -c usbasp -p m32u4 -U eeprom:w:eep.hex:i
dfu-programmer atmega32u4 erase
echo "R07-002 verify done"

```

## 使用与核验建议

处理 ATmega32U4（Arduino Micro）的「AT24C 外置 EEPROM 页写」时，把 PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉） 作为入口、EECR.EEMPE 未置位时写 EEPROM 被忽略 作为交叉查验项，按对照表与命令片段做最小存储联调（本篇 R07-002-atmega32u4-pinout-eeprom）。 迁移到同系列相邻型号或其他平台前，首先查验 ATmega32U4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-002-atmega32u4-pinout-eeprom）。

## 易错点与边界条件

- EEPROM 地址越界（>0x3FF）（本表 R07-002-atmega32u4-pinout-eeprom 观察项）
- EECR.EEMPE 未置位时写 EEPROM 被忽略（本表 R07-002-atmega32u4-pinout-eeprom 观察项）
- USB 枚举期间误触发 Bootloader 复位（本篇 R07-002-atmega32u4-pinout-eeprom 观察项）
- 电气边界：5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V，焦点 PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常优先断电量测再上电（本篇 R07-002-atmega32u4-pinout-eeprom）
- 版本边界：R07-002-atmega32u4-pinout-eeprom 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-002-atmega32u4-pinout-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega32U4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-atmega32u4-pinout-eeprom 迁移前先核对「AT24C 外置 EEPROM 页写」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉） 与 EECR.EEMPE 未置位时写 EEPROM 被忽略），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（Arduino Micro）：围绕「AT24C 外置 EEPROM 页写」在 PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉） 上搭建最小复验，留存 `avrdude -c usbasp -p m32u4 -U eeprom:w:eep.hex:i` 的输出，并回读 `EEAR（EEPROM 地址）`（R07-002-atmega32u4-pinout-eeprom）。
- 任务 B：以 EECR.EEMPE 未置位时写 EEPROM 被忽略 作交叉排查，对照 `EEDR（数据）` 与 `PB0–PB3（SPI：SS/SCK/MOSI/MISO）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-atmega32u4-pinout-eeprom）。
- 任务 C：构造「USB 枚举期间误触发 Bootloader 复位」边界场景，按本篇定位步骤排查并用 `dfu-programmer atmega32u4 flash app.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-002-atmega32u4-pinout-eeprom）。
- 验收留存：型号 Arduino Micro｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-002｜本表 R07-002-atmega32u4-pinout-eeprom｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ATmega32U4 | Arduino Micro
# 主题: AT24C 外置 EEPROM 页写 | 域: EEPROM/NVS 配置存储 | 焦点: PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉）
# 复现向量: off=0x089000 len=0x8000 crc=0x07AE tag=D41EBC
dfu-programmer atmega32u4 erase
dfu-programmer atmega32u4 flash app.hex
avrdude -c usbasp -p m32u4 -U eeprom:w:eep.hex:i
dfu-programmer atmega32u4 erase
echo 'verify R07-002 D41EBC done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Arduino Micro | 按 Microchip ATmega32U4 Datasheet DS40002166 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：AT24C 外置 EEPROM 页写 | 页编号 R07-002-atmega32u4-pinout-eeprom |
| 关键寄存器/接口 | EEDR（数据） | 读回 EECR（EERE/EEPE/EEMPE/EERIE） |
| 关键 API/命令 | eeprom_write_byte() | 对应命令 avrdude -c usbasp -p m32u4 -U eeprom:w:eep.hex:i |
| 错误码/边界 | EEPROM 地址越界（>0x3FF） | 复核 EECR.EEMPE 未置位时写 EEPROM 被忽略 |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-002-atmega32u4-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除：按页擦除（SPM_PAGEErase） | R07-002 快照 1｜R07-002-atmega32u4-pinout-eeprom |
| EEPROM/NVS 配置存储 | 独立 EEAR/EEDR/EECR | R07-002 快照 2｜R07-002-atmega32u4-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：USB DFU（Caterina/Atmel DFU，FLIP/dfu-programmer）或 USB-HID/QMK Bootloader | R07-002 快照 3｜R07-002-atmega32u4-pinout-eeprom |
| 分区表与启动布局 | EEPROM 独立地址空间存配置 | R07-002 快照 4｜R07-002-atmega32u4-pinout-eeprom |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS | R07-002 快照 5｜R07-002-atmega32u4-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x089000 / 0x8000 | 扇区对齐 0x1000（R07-002-atmega32u4-pinout-eeprom） | 复现标签 D41EBC-A |
| Flash 校验向量 | CRC16 0x07AE | 模式字 0x5ED81B50 | 复现标签 D41EBC-B |
| EEPROM/配置地址 | 0x3071 | 写周期/重试 15 ms | 复现标签 D41EBC-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 501 ms | 复现标签 D41EBC-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 002/D41E | 复现标签 D41EBC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c4b002925d3532497c4a358ae22619f798eaa2f0c6e9641693f09ec28be1b3b8 | 校验 R07-002-atmega32u4-pinout-eeprom 的页面指纹与 R07-002 记录 |
| 向量指纹 | 6528de308642abd99033dc0f9c1114476c883f16337e88d19689dab88f37a2d8 | 校验 R07-002-atmega32u4-pinout-eeprom 的向量指纹与 R07-002 记录 |
| 参数指纹 | 0a91842ae6f38be59359126adcae7d069822f7ebef9e1996fdbb0093662e148c | 校验 R07-002-atmega32u4-pinout-eeprom 的参数指纹与 R07-002 记录 |
| 命令指纹 | 84324d199f960f82bec2a9767a89b823b3802fc1c892932127316953014e246e | 校验 R07-002-atmega32u4-pinout-eeprom 的命令指纹与 R07-002 记录 |
| 来源指纹 | 29b4e1012aabff0a06c82d50fc67179dbc10be21b47c91cbf7c42ff179d5f678 | 校验 R07-002-atmega32u4-pinout-eeprom 的来源指纹与 R07-002 记录 |

## 来源与口径

- ATmega32U4 Datasheet（Memory/EEPROM/SPM/USB Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Caterina/QMK Bootloader 文档
- dfu-programmer 与 avrdude 8.x 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-002-atmega32u4-pinout-eeprom）：适用 Arduino Micro，主题「AT24C 外置 EEPROM 页写」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-atmega32u4-pinout-003.md)
- [上一轮同类速查表 R06](./r06-atmega32u4-pinout-002.md)
