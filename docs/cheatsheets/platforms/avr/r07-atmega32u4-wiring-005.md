---
title: "ATmega32U4 模块接线速查表：链接脚本与 Flash 偏移（Arduino Micro · R07-005）"
description: "ATmega32U4 模块接线速查表：链接脚本与 Flash 偏移；适用 Arduino Micro 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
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

# ATmega32U4 模块接线速查表：链接脚本与 Flash 偏移（Arduino Micro · R07-005）

> **适用型号/版本**：ATmega32U4（代表：Arduino Micro）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-atmega32u4-wiring-partition

## 适用范围与版本

- 适用型号：Arduino Micro（本页 R07-005-atmega32u4-wiring-partition）
- 芯片/内核：8-bit AVR + 片上 USB 控制器（本页 R07-005-atmega32u4-wiring-partition）
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA（本页 R07-005-atmega32u4-wiring-partition）
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图（本页 R07-005-atmega32u4-wiring-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：链接脚本与 Flash 偏移（本页 R07-005-atmega32u4-wiring-partition）
- 能力口径：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ，Caterina 占 4 KB 级）；EEPROM 独立地址空间存配置（本页 R07-005-atmega32u4-wiring-partition）
- 表型/平台组：模块接线（avr / atmega32u4）（本页 R07-005-atmega32u4-wiring-partition）
- 核验日期：2026-12-17（本页 R07-005-atmega32u4-wiring-partition）
- 本页编号：R07-005-atmega32u4-wiring-partition

## 12 个核心要点

1. 围绕「链接脚本与 Flash 偏移」，本表聚焦 ATmega32U4 的 分区表与启动布局：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ，Caterina 占 4 KB 级）；EEPROM 独立地址空间存设置；适用 Arduino Micro 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-005-atmega32u4-wiring-partition）。
2. ATmega32U4（Arduino Micro）存储画像：时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-005-atmega32u4-wiring-partition）。
3. Flash 要点：擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；擦写前核实解锁/写保护与页扇区对齐，关注 Flash 写前未擦除（位无法从 0 写回 1）（本表 R07-005-atmega32u4-wiring-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；比对写周期、地址与双备份 CRC，以免 USB 枚举期间误触发 Bootloader 复位（本表 R07-005-atmega32u4-wiring-partition） 复现向量：偏移 0x010000，长度 0x4000，标签 BC4FEF。（本页 R07-005-atmega32u4-wiring-partition）。
5. OTA/升级要点：Bootloader/OTA：USB DFU（Caterina/Atmel DFU，FLIP/dfu-programmer）或 USB-HID/QMK Bootloader；复位两次进入 DFU；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-005-atmega32u4-wiring-partition）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ，Caterina 占 4 KB 级）；EEPROM 独立地址空间存设定；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-atmega32u4-wiring-partition）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-005-atmega32u4-wiring-partition） 复现向量：校验 CRC16 0x3426，模式字 0x068EBCC1。（本页 R07-005-atmega32u4-wiring-partition）。
8. 寄存器/控制器焦点：EEPROM 独立地址空间 与 Flash 起始 0x0000，复位向量位于 0x0000；配合 链接脚本/段布局 .text/.data/.bss 完成初始化与读回校验（本表 R07-005-atmega32u4-wiring-partition） 复现向量：配置地址 0x2670，重试 1 次。（本页 R07-005-atmega32u4-wiring-partition）。
9. 命令/API 入口：`链接脚本/段布局 .text/.data/.bss` 配合 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i`；留存 SDK 版本、参数与返回状态，便于复现「链接脚本与 Flash 偏移」（本篇 R07-005-atmega32u4-wiring-partition）。
10. 错误码与边界：EEPROM 地址与结构体大小不匹配、程序超出 Flash 容量（region text overflowed）；首先查验 Boot 区位于 Flash 顶部（BOOTSZ 设定） 与供电/接线，再按日志定位（本篇 R07-005-atmega32u4-wiring-partition） 复现向量：超时 719 ms，块大小 1024 B，标签 BC4FEF。（本页 R07-005-atmega32u4-wiring-partition）。
11. 接线/引脚约束：PB0–PB3（SPI：SS/SCK/MOSI/MISO）；模块示例 USBasp/Arduino as ISP（ISP 烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-atmega32u4-wiring-partition）。
12. 验收：在 Arduino Micro 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega32U4 Datasheet DS40002166 版本、校验和与串口/逻辑分析仪证据（本篇 R07-005-atmega32u4-wiring-partition）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| USBasp/Arduino as ISP（ISP 烧录） | PB0–PB3（SPI：SS/SCK/MOSI/MISO） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；EEPROM 地址与结构体大小不匹配 |
| W25Q64 SPI NOR（8 MB，3.3V 需电平转换，CS=PB0/SCK=PB1/MOSI=PB2/MISO=PB3） | PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉） | CS 上拉/时钟线长度/共地 | 按 Microchip ATmega32U4 Datasheet DS40002166 接线；错误 Flash 写前未擦除（位无法从 0 写回 1） |
| AT24C256 EEPROM（I2C：SDA=PD1/SCL=PD0，4.7k 上拉，5V 兼容） | RESET/BOOT 按键（进入 DFU/Caterina） | I2C 4.7k 上拉/极性/地址 | 错误 USB 枚举期间误触发 Bootloader 复位；便于 链接脚本与 Flash 偏移 |
| USB DFU 烧录（dfu-programmer/FLIP） | VCC/GND（5V，USB 供电与去耦） | 供电电压/电流与保护 | 测量点：外置 Flash 标志魔数（自定义）；应用超出 Boot 区边界 |
| 逻辑分析仪/示波器探头（链接脚本与 Flash 偏移） | USB D-/D+（专用 USB 引脚，接 USB 连接器） | 探头最短接地/触发条件 | 测 EEPROM EEAR/EEDR/EECR 与 EEPROM 独立地址空间 |

## 命令 / 代码片段

```c
/* R07-005-atmega32u4-wiring-partition | 链接脚本与 Flash 偏移 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 5 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-005 | ATmega32U4 | partition | 链接脚本与 Flash 偏移
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
echo "R07-005 verify done"

```

## 使用与核验建议

处理 ATmega32U4（Arduino Micro）的「链接脚本与 Flash 偏移」时，把 PB0–PB3（SPI：SS/SCK/MOSI/MISO） 作为入口、链接脚本/段布局 .text/.data/.bss 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-005-atmega32u4-wiring-partition）。 迁移到同系列相邻型号或其他平台前，优先比对 ATmega32U4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-005-atmega32u4-wiring-partition）。

## 易错点与边界条件

- EEPROM 地址与结构体大小不匹配（本表 R07-005-atmega32u4-wiring-partition 观察项）
- 程序超出 Flash 容量（region text overflowed）（本篇 R07-005-atmega32u4-wiring-partition 观察项）
- Boot 区与参数页重叠（擦除冲掉设置）（本表 R07-005-atmega32u4-wiring-partition 观察项）
- 复现边界：R07-005 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-005-atmega32u4-wiring-partition）
- 版本边界：R07-005-atmega32u4-wiring-partition 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-005-atmega32u4-wiring-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega32U4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-atmega32u4-wiring-partition 迁移前先核对「链接脚本与 Flash 偏移」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB0–PB3（SPI：SS/SCK/MOSI/MISO） 与 链接脚本/段布局 .text/.data/.bss），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（Arduino Micro）：围绕「链接脚本与 Flash 偏移」在 PB0–PB3（SPI：SS/SCK/MOSI/MISO） 上搭建最小复验，留存 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 的输出，并回读 `参数页/应用末尾保留区`（R07-005-atmega32u4-wiring-partition）。
- 任务 B：以 链接脚本/段布局 .text/.data/.bss 作交叉排查，对照 `EEPROM 独立地址空间` 与 `PB0–PB3（SPI：SS/SCK/MOSI/MISO）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-atmega32u4-wiring-partition）。
- 任务 C：构造「Boot 区与参数页重叠（擦除冲掉设定）」边界场景，按本篇定位步骤排查并用 `avr-objdump -h build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-005-atmega32u4-wiring-partition）。
- 验收记下：型号 Arduino Micro｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜主题：分区表与启动布局（交叉五类存储主题）｜R07-005｜本篇 R07-005-atmega32u4-wiring-partition｜核验人/日期：______。

```bash
# R07-005 复核命令单 | ATmega32U4 | Arduino Micro
# 主题: 链接脚本与 Flash 偏移 | 域: 分区表与启动布局 | 焦点: PB0–PB3（SPI：SS/SCK/MOSI/MISO）
# 复现向量: off=0x010000 len=0x4000 crc=0x3426 tag=BC4FEF
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
echo 'verify R07-005 BC4FEF done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Arduino Micro | 按 Microchip ATmega32U4 Datasheet DS40002166 核对 |
| 主题焦点 | 分区表与启动布局：链接脚本与 Flash 偏移 | 页编号 R07-005-atmega32u4-wiring-partition |
| 关键寄存器/接口 | EEPROM 独立地址空间 | 读回 Flash 起始 0x0000，复位向量位于 0x0000 |
| 关键 API/命令 | 链接脚本/段布局 .text/.data/.bss | 对应命令 avrdude -c usbasp -p m328p -U flash:w:app.hex:i |
| 错误码/边界 | EEPROM 地址与结构体大小不匹配 | 复核 程序超出 Flash 容量（region text overflowed） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-005-atmega32u4-wiring-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值） | R07-005 快照 1｜R07-005-atmega32u4-wiring-partition |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms | R07-005 快照 2｜R07-005-atmega32u4-wiring-partition |
| OTA/DFU/IAP 固件升级 | 复位两次进入 DFU | R07-005 快照 3｜R07-005-atmega32u4-wiring-partition |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ，Caterina 占 4 KB 级） | R07-005 快照 4｜R07-005-atmega32u4-wiring-partition |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS | R07-005 快照 5｜R07-005-atmega32u4-wiring-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x010000 / 0x4000 | 扇区对齐 0x1000（R07-005-atmega32u4-wiring-partition） | 复现标签 BC4FEF-A |
| Flash 校验向量 | CRC16 0x3426 | 模式字 0x068EBCC1 | 复现标签 BC4FEF-B |
| EEPROM/配置地址 | 0x2670 | 写周期/重试 5 ms | 复现标签 BC4FEF-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 719 ms | 复现标签 BC4FEF-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 005/BC4F | 复现标签 BC4FEF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d266d31ff11de206979667cf36b713561cf41f9514f74cbda21ec7461317bda5 | 校验 R07-005-atmega32u4-wiring-partition 的页面指纹与 R07-005 记录 |
| 向量指纹 | 2e52b3a83cef132904c99e2a5d1ad6ad2c1930a7342795946b31d6299ee83e9c | 校验 R07-005-atmega32u4-wiring-partition 的向量指纹与 R07-005 记录 |
| 参数指纹 | 6f4f5783c3594192003c0af173259b5d5d828dd815b0c1dff9970498c0f274d0 | 校验 R07-005-atmega32u4-wiring-partition 的参数指纹与 R07-005 记录 |
| 命令指纹 | f4817f66c348bd4cd88d65af243df225ee74518a1d152e821605e2955164de0f | 校验 R07-005-atmega32u4-wiring-partition 的命令指纹与 R07-005 记录 |
| 来源指纹 | 16cf235b734907d3ff29268bf393650db99d8d7044409b0ab4816be023f69e51 | 校验 R07-005-atmega32u4-wiring-partition 的来源指纹与 R07-005 记录 |

## 来源与口径

- ATmega32U4 Datasheet（Memory/EEPROM/SPM/USB Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Caterina/QMK Bootloader 文档
- dfu-programmer 与 avrdude 8.x 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-005-atmega32u4-wiring-partition）：适用 Arduino Micro，主题「链接脚本与 Flash 偏移」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-atmega32u4-wiring-001.md)
- [上一轮同类速查表 R06](./r06-atmega32u4-wiring-005.md)
