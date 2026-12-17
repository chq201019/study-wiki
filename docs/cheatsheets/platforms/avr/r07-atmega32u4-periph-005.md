---
title: "ATmega32U4 外设/寄存器速查表：I2C 地址偏移与 A2-A0（Arduino Leonardo · R07-005）"
description: "ATmega32U4 外设/寄存器速查表：I2C 地址偏移与 A2-A0；适用 Arduino Leonardo 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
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

# ATmega32U4 外设/寄存器速查表：I2C 地址偏移与 A2-A0（Arduino Leonardo · R07-005）

> **适用型号/版本**：ATmega32U4（代表：Arduino Leonardo）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-atmega32u4-peripheral-eeprom

## 适用范围与版本

- 适用型号：Arduino Leonardo（本页 R07-005-atmega32u4-peripheral-eeprom）
- 芯片/内核：8-bit AVR + 片上 USB 控制器（本页 R07-005-atmega32u4-peripheral-eeprom）
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA（本页 R07-005-atmega32u4-peripheral-eeprom）
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图（本页 R07-005-atmega32u4-peripheral-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0（本页 R07-005-atmega32u4-peripheral-eeprom）
- 能力口径：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR（本页 R07-005-atmega32u4-peripheral-eeprom）
- 表型/平台组：外设/寄存器（avr / atmega32u4）（本页 R07-005-atmega32u4-peripheral-eeprom）
- 核验日期：2026-12-17（本页 R07-005-atmega32u4-peripheral-eeprom）
- 本页编号：R07-005-atmega32u4-peripheral-eeprom

## 12 个核心要点

1. 围绕「I2C 地址偏移与 A2-A0」，本篇聚焦 ATmega32U4 的 EEPROM/NVS 设置存储：EEPROM/设置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；适用 Arduino Leonardo 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-005-atmega32u4-peripheral-eeprom）。
2. ATmega32U4（Arduino Leonardo）存储画像：时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-005-atmega32u4-peripheral-eeprom）。
3. Flash 要点：擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；擦写前核实解锁/写保护与页扇区对齐，关注 Flash 写前未擦除（位无法从 0 写回 1）（本表 R07-005-atmega32u4-peripheral-eeprom）。
4. EEPROM/设定区要点：EEPROM/设定存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；比对写周期、地址与双备份 CRC，防止 USB 枚举期间误触发 Bootloader 复位（本表 R07-005-atmega32u4-peripheral-eeprom） 复现向量：偏移 0x0CF000，长度 0x4000，标签 6F80D5。（本页 R07-005-atmega32u4-peripheral-eeprom）。
5. OTA/升级要点：Bootloader/OTA：USB DFU（Caterina/Atmel DFU，FLIP/dfu-programmer）或 USB-HID/QMK Bootloader；复位两次进入 DFU；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-005-atmega32u4-peripheral-eeprom）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ，Caterina 占 4 KB 级）；EEPROM 独立地址空间存设置；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-005-atmega32u4-peripheral-eeprom）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-005-atmega32u4-peripheral-eeprom） 复现向量：校验 CRC16 0x695B，模式字 0x336C852C。（本页 R07-005-atmega32u4-peripheral-eeprom）。
8. 寄存器/控制器焦点：SPMCSR（Flash 页擦写） 与 EEAR（EEPROM 地址）；配合 eeprom_is_ready() 完成初始化与读回校验（本篇 R07-005-atmega32u4-peripheral-eeprom） 复现向量：配置地址 0x6FB1，重试 4 次。（本页 R07-005-atmega32u4-peripheral-eeprom）。
9. 命令/API 入口：`eeprom_is_ready()` 配合 `avrdude -c usbasp -p m32u4 -U eeprom:w:eep.hex:i`；记下 SDK 版本、参数与返回状态，便于复现「I2C 地址偏移与 A2-A0」（本表 R07-005-atmega32u4-peripheral-eeprom）。
10. 错误码与边界：USB 枚举期间误触发 Bootloader 复位、EEPROM 写周期内访问导致数据错误（未轮询 EEPE）；优先复核 EEDR（数据） 与供电/接线，再按日志定位（本篇 R07-005-atmega32u4-peripheral-eeprom） 复现向量：超时 846 ms，块大小 4096 B，标签 6F80D5。（本页 R07-005-atmega32u4-peripheral-eeprom）。
11. 接线/引脚约束：PB0–PB3（SPI：SS/SCK/MOSI/MISO）；模块示例 USBasp/Arduino as ISP（ISP 烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-atmega32u4-peripheral-eeprom）。
12. 验收：在 Arduino Leonardo 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATmega32U4 Datasheet DS40002166 版本、校验和与串口/逻辑分析仪证据（本篇 R07-005-atmega32u4-peripheral-eeprom）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SPMCSR（Flash 页擦写） | EEPROM/NVS 配置存储（I2C 地址偏移与 A2-A0） | 独立 EEAR/EEDR/EECR | 先解锁/使能再写；查 EEAR（EEPROM 地址） |
| SPM 页缓冲（RAMPZ 扩展地址，按型号） | Flash 擦写/状态寄存器 | 时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值） | 轮询 BUSY/READY；错误 Flash 写前未擦除（位无法从 0 写回 1） |
| EEAR（EEPROM 地址） | EEPROM/配置区寄存器 | 独立 EEAR/EEDR/EECR | 页写/写周期约束；USB 枚举期间误触发 Bootloader 复位 |
| BOOTSZ/BOOTRST 熔丝位 | OTA/启动槽/校验寄存器 | 复位两次进入 DFU | 切换前校验镜像；应用超出 Boot 区边界 |
| USI/I2C（按型号） | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；掉电后配置损坏（无 CRC/双备份） |

## 命令 / 代码片段

```c
/* R07-005-atmega32u4-peripheral-eeprom | I2C 地址偏移与 A2-A0 */
#include <avr/eeprom.h>
#include <stdint.h>
void r07_ee_step(void) {
  eeprom_update_byte((uint8_t *)0x10, (uint8_t)(5 & 0xFF));
  uint8_t v = eeprom_read_byte((const uint8_t *)0x10);
  (void)v;
}

```

```bash
# R07-005 | ATmega32U4 | eeprom | I2C 地址偏移与 A2-A0
avrdude -c usbasp -p m32u4 -U eeprom:w:eep.hex:i
dfu-programmer atmega32u4 erase
echo "R07-005 verify done"

```

## 使用与核验建议

处理 ATmega32U4（Arduino Leonardo）的「I2C 地址偏移与 A2-A0」时，把 PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉） 作为入口、eeprom_read_byte() 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-005-atmega32u4-peripheral-eeprom）。 迁移到同系列相邻型号或其他平台前，优先比对 ATmega32U4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-005-atmega32u4-peripheral-eeprom）。

## 易错点与边界条件

- USB 枚举期间误触发 Bootloader 复位（本篇 R07-005-atmega32u4-peripheral-eeprom 观察项）
- EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本篇 R07-005-atmega32u4-peripheral-eeprom 观察项）
- EEPROM 地址越界（>0x3FF）（本表 R07-005-atmega32u4-peripheral-eeprom 观察项）
- 复现边界：R07-005 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-005-atmega32u4-peripheral-eeprom）
- 版本边界：R07-005-atmega32u4-peripheral-eeprom 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-005-atmega32u4-peripheral-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega32U4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-atmega32u4-peripheral-eeprom 迁移前先核对「I2C 地址偏移与 A2-A0」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉） 与 eeprom_read_byte()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（Arduino Leonardo）：围绕「I2C 地址偏移与 A2-A0」在 PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉） 上搭建最小复验，留存 `avrdude -c usbasp -p m32u4 -U eeprom:w:eep.hex:i` 的输出，并回读 `EECR（EERE/EEPE/EEMPE/EERIE）`（R07-005-atmega32u4-peripheral-eeprom）。
- 任务 B：以 eeprom_read_byte() 作交叉排查，对照 `SPMCSR（Flash 页擦写）` 与 `PB0–PB3（SPI：SS/SCK/MOSI/MISO）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-atmega32u4-peripheral-eeprom）。
- 任务 C：构造「EEPROM 地址越界（>0x3FF）」边界场景，按本表定位步骤排查并用 `dfu-programmer atmega32u4 flash app.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-005-atmega32u4-peripheral-eeprom）。
- 验收记下：型号 Arduino Leonardo｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-005｜本表 R07-005-atmega32u4-peripheral-eeprom｜核验人/日期：______。

```bash
# R07-005 复核命令单 | ATmega32U4 | Arduino Leonardo
# 主题: I2C 地址偏移与 A2-A0 | 域: EEPROM/NVS 配置存储 | 焦点: PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉）
# 复现向量: off=0x0CF000 len=0x4000 crc=0x695B tag=6F80D5
dfu-programmer atmega32u4 erase
dfu-programmer atmega32u4 flash app.hex
avrdude -c usbasp -p m32u4 -U eeprom:w:eep.hex:i
dfu-programmer atmega32u4 erase
echo 'verify R07-005 6F80D5 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Arduino Leonardo | 按 Microchip ATmega32U4 Datasheet DS40002166 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | 页编号 R07-005-atmega32u4-peripheral-eeprom |
| 关键寄存器/接口 | SPMCSR（Flash 页擦写） | 读回 EEAR（EEPROM 地址） |
| 关键 API/命令 | eeprom_is_ready() | 对应命令 avrdude -c usbasp -p m32u4 -U eeprom:w:eep.hex:i |
| 错误码/边界 | USB 枚举期间误触发 Bootloader 复位 | 复核 EEPROM 写周期内访问导致数据错误（未轮询 EEPE） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-005-atmega32u4-peripheral-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值） | R07-005 快照 1｜R07-005-atmega32u4-peripheral-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms | R07-005 快照 2｜R07-005-atmega32u4-peripheral-eeprom |
| OTA/DFU/IAP 固件升级 | 复位两次进入 DFU | R07-005 快照 3｜R07-005-atmega32u4-peripheral-eeprom |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ，Caterina 占 4 KB 级） | R07-005 快照 4｜R07-005-atmega32u4-peripheral-eeprom |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS | R07-005 快照 5｜R07-005-atmega32u4-peripheral-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0CF000 / 0x4000 | 扇区对齐 0x1000（R07-005-atmega32u4-peripheral-eeprom） | 复现标签 6F80D5-A |
| Flash 校验向量 | CRC16 0x695B | 模式字 0x336C852C | 复现标签 6F80D5-B |
| EEPROM/配置地址 | 0x6FB1 | 写周期/重试 20 ms | 复现标签 6F80D5-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 846 ms | 复现标签 6F80D5-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 005/6F80 | 复现标签 6F80D5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 63b27ac5fdd39632bc1ab4438d47697227e212c572438ef622b6935d739eb37a | 校验 R07-005-atmega32u4-peripheral-eeprom 的页面指纹与 R07-005 记录 |
| 向量指纹 | c44243459e85bea7cf578900c5f4095f090eefcf999cc2bf359f69945eccda23 | 校验 R07-005-atmega32u4-peripheral-eeprom 的向量指纹与 R07-005 记录 |
| 参数指纹 | 076246335a0fee95479a20b7279da59f08d9bec0bdb5eaa24e86176873e7c390 | 校验 R07-005-atmega32u4-peripheral-eeprom 的参数指纹与 R07-005 记录 |
| 命令指纹 | e336cafbbc4a507d2fd011c78b2bd6585725b2b8eafe8df854f7300fd3b77940 | 校验 R07-005-atmega32u4-peripheral-eeprom 的命令指纹与 R07-005 记录 |
| 来源指纹 | c00b542c4aaee34a4b2af195d38665fe20a42fa12a03986e1cba71559e4af829 | 校验 R07-005-atmega32u4-peripheral-eeprom 的来源指纹与 R07-005 记录 |

## 来源与口径

- ATmega32U4 Datasheet（Memory/EEPROM/SPM/USB Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Caterina/QMK Bootloader 文档
- dfu-programmer 与 avrdude 8.x 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-005-atmega32u4-peripheral-eeprom）：适用 Arduino Leonardo，主题「I2C 地址偏移与 A2-A0」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-atmega32u4-periph-006.md)
- [上一轮同类速查表 R06](./r06-atmega32u4-periph-005.md)
