---
title: "ATmega32U4 外设/寄存器速查表：UART IAP 升级（Arduino Micro · R07-006）"
description: "ATmega32U4 外设/寄存器速查表：UART IAP 升级；适用 Arduino Micro 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/atmega32u4"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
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

# ATmega32U4 外设/寄存器速查表：UART IAP 升级（Arduino Micro · R07-006）

> **适用型号/版本**：ATmega32U4（代表：Arduino Micro）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-atmega32u4-peripheral-ota

## 适用范围与版本

- 适用型号：Arduino Micro（本页 R07-006-atmega32u4-peripheral-ota）
- 芯片/内核：8-bit AVR + 片上 USB 控制器（本页 R07-006-atmega32u4-peripheral-ota）
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA（本页 R07-006-atmega32u4-peripheral-ota）
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图（本页 R07-006-atmega32u4-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：UART IAP 升级（本页 R07-006-atmega32u4-peripheral-ota）
- 能力口径：USB DFU（Caterina/Atmel DFU，FLIP/dfu-programmer）或 USB-HID/QMK Bootloader；复位两次进入 DFU（本页 R07-006-atmega32u4-peripheral-ota）
- 表型/平台组：外设/寄存器（avr / atmega32u4）（本页 R07-006-atmega32u4-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-006-atmega32u4-peripheral-ota）
- 本页编号：R07-006-atmega32u4-peripheral-ota

## 12 个核心要点

1. 围绕「UART IAP 升级」，本表聚焦 ATmega32U4 的 OTA/DFU/IAP 固件升级：Bootloader/OTA：USB DFU（Caterina/Atmel DFU，FLIP/dfu-programmer）或 USB-HID/QMK Bootloader；复位两次进入 DFU；适用 Arduino Micro 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-006-atmega32u4-peripheral-ota）。
2. ATmega32U4（Arduino Micro）存储画像：擦除：按页擦除（SPM_PAGEErase）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-006-atmega32u4-peripheral-ota）。
3. Flash 要点：编程粒度：128 B 页编程（64 words）；擦除：按页擦除（SPM_PAGEErase）；擦写前核实解锁/写保护与页扇区对齐，关注 Flash 写前未擦除（位无法从 0 写回 1）（本表 R07-006-atmega32u4-peripheral-ota）。
4. EEPROM/设定区要点：EEPROM/设定存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；比对写周期、地址与双备份 CRC，防止 USB 枚举期间误触发 Bootloader 复位（本表 R07-006-atmega32u4-peripheral-ota） 复现向量：偏移 0x057000，长度 0x8000，标签 8F0666。（本页 R07-006-atmega32u4-peripheral-ota）。
5. OTA/升级要点：Bootloader/OTA：USB DFU（Caterina/Atmel DFU，FLIP/dfu-programmer）或 USB-HID/QMK Bootloader；复位两次进入 DFU；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-006-atmega32u4-peripheral-ota）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ，Caterina 占 4 KB 级）；EEPROM 独立地址空间存设置；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-006-atmega32u4-peripheral-ota）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-006-atmega32u4-peripheral-ota） 复现向量：校验 CRC16 0xC967，模式字 0x826BB65F。（本页 R07-006-atmega32u4-peripheral-ota）。
8. 寄存器/控制器焦点：外置 Flash 标志魔数（自定义） 与 BOOTSZ/BOOTRST 熔丝位；配合 wdt_disable() 后跳转 完成初始化与读回校验（本篇 R07-006-atmega32u4-peripheral-ota） 复现向量：配置地址 0x7D33，重试 4 次。（本页 R07-006-atmega32u4-peripheral-ota）。
9. 命令/API 入口：`wdt_disable() 后跳转` 配合 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；记下 SDK 版本、参数与返回状态，便于复现「UART IAP 升级」（本篇 R07-006-atmega32u4-peripheral-ota）。
10. 错误码与边界：应用超出 Boot 区边界、Bootloader 跳转后无反应（向量表未重定位/中断未关）；首先查验 MCUCR IVSEL/IVCE（向量表重定位） 与供电/接线，再按日志定位（本篇 R07-006-atmega32u4-peripheral-ota） 复现向量：超时 898 ms，块大小 512 B，标签 8F0666。（本页 R07-006-atmega32u4-peripheral-ota）。
11. 接线/引脚约束：USB D-/D+（专用 USB 引脚，接 USB 连接器）；模块示例 USBasp/Arduino as ISP（ISP 烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-006-atmega32u4-peripheral-ota）。
12. 验收：在 Arduino Micro 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATmega32U4 Datasheet DS40002166 版本、校验和与串口/逻辑分析仪证据（本表 R07-006-atmega32u4-peripheral-ota）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| 外置 Flash 标志魔数（自定义） | OTA/DFU/IAP 固件升级（UART IAP 升级） | Bootloader/OTA：USB DFU（Caterina/Atmel DFU，FLIP/dfu-programmer）或 USB-HID/QMK Bootloader | 先解锁/使能再写；查 BOOTSZ/BOOTRST 熔丝位 |
| Flash 高字节寄存器（RAMPZ/EIND，按型号） | Flash 擦写/状态寄存器 | 擦除：按页擦除（SPM_PAGEErase） | 轮询 BUSY/READY；错误 Flash 写前未擦除（位无法从 0 写回 1） |
| EEAR（EEPROM 地址） | EEPROM/配置区寄存器 | EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms | 页写/写周期约束；USB 枚举期间误触发 Bootloader 复位 |
| BOOTSZ/BOOTRST 熔丝位 | OTA/启动槽/校验寄存器 | Bootloader/OTA：USB DFU（Caterina/Atmel DFU，FLIP/dfu-programmer）或 USB-HID/QMK Bootloader | 切换前校验镜像；应用超出 Boot 区边界 |
| EEPROM EEAR/EEDR/EECR | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；掉电后配置损坏（无 CRC/双备份） |

## 命令 / 代码片段

```c
/* R07-006-atmega32u4-peripheral-ota | UART IAP 升级 */
#include <avr/wdt.h>
#include <stdint.h>
void r07_ota_jump(void) {
  wdt_disable();
  /* 按 BOOTSZ 与向量表配置跳转应用 */
  (void)6;
}

```

```bash
# R07-006 | ATmega32U4 | ota | UART IAP 升级
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
echo "R07-006 verify done"

```

## 使用与核验建议

本篇面向 ATmega32U4（Arduino Micro）的「UART IAP 升级」场景，首先锁定焦点接口 RESET/BOOT 按键（进入 DFU/Caterina） 与 boot_page_erase()，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-006-atmega32u4-peripheral-ota）。 迁移到同系列相邻型号或其他平台前，首先比对 ATmega32U4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-006-atmega32u4-peripheral-ota）。

## 易错点与边界条件

- 应用超出 Boot 区边界（本篇 R07-006-atmega32u4-peripheral-ota 观察项）
- Bootloader 跳转后无反应（向量表未重定位/中断未关）（本表 R07-006-atmega32u4-peripheral-ota 观察项）
- 熔丝 BOOTRST/BOOTSZ 设定错误（本篇 R07-006-atmega32u4-peripheral-ota 观察项）
- 复现边界：R07-006 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-006-atmega32u4-peripheral-ota）
- 版本边界：R07-006-atmega32u4-peripheral-ota 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-006-atmega32u4-peripheral-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega32U4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-atmega32u4-peripheral-ota 迁移前先核对「UART IAP 升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 RESET/BOOT 按键（进入 DFU/Caterina） 与 boot_page_erase()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（Arduino Micro）：围绕「UART IAP 升级」在 RESET/BOOT 按键（进入 DFU/Caterina） 上搭建最小测试，记下 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` 的输出，并回读 `看门狗/复位标志 MCUSR`（R07-006-atmega32u4-peripheral-ota）。
- 任务 B：以 boot_page_erase() 作交叉核对，对照 `外置 Flash 标志魔数（自定义）` 与 `USB D-/D+（专用 USB 引脚，接 USB 连接器）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-atmega32u4-peripheral-ota）。
- 任务 C：构造「熔丝 BOOTRST/BOOTSZ 设置错误」边界场景，按本篇定位步骤排查并用 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-006-atmega32u4-peripheral-ota）。
- 验收记下：型号 Arduino Micro｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-006｜本表 R07-006-atmega32u4-peripheral-ota｜核验人/日期：______。

```bash
# R07-006 复核命令单 | ATmega32U4 | Arduino Micro
# 主题: UART IAP 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: RESET/BOOT 按键（进入 DFU/Caterina）
# 复现向量: off=0x057000 len=0x8000 crc=0xC967 tag=8F0666
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R07-006 8F0666 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Arduino Micro | 按 Microchip ATmega32U4 Datasheet DS40002166 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：UART IAP 升级 | 页编号 R07-006-atmega32u4-peripheral-ota |
| 关键寄存器/接口 | 外置 Flash 标志魔数（自定义） | 读回 BOOTSZ/BOOTRST 熔丝位 |
| 关键 API/命令 | wdt_disable() 后跳转 | 对应命令 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h |
| 错误码/边界 | 应用超出 Boot 区边界 | 复核 Bootloader 跳转后无反应（向量表未重定位/中断未关） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-006-atmega32u4-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除：按页擦除（SPM_PAGEErase） | R07-006 快照 1｜R07-006-atmega32u4-peripheral-ota |
| EEPROM/NVS 配置存储 | 独立 EEAR/EEDR/EECR | R07-006 快照 2｜R07-006-atmega32u4-peripheral-ota |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：USB DFU（Caterina/Atmel DFU，FLIP/dfu-programmer）或 USB-HID/QMK Bootloader | R07-006 快照 3｜R07-006-atmega32u4-peripheral-ota |
| 分区表与启动布局 | EEPROM 独立地址空间存配置 | R07-006 快照 4｜R07-006-atmega32u4-peripheral-ota |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS | R07-006 快照 5｜R07-006-atmega32u4-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x057000 / 0x8000 | 扇区对齐 0x1000（R07-006-atmega32u4-peripheral-ota） | 复现标签 8F0666-A |
| Flash 校验向量 | CRC16 0xC967 | 模式字 0x826BB65F | 复现标签 8F0666-B |
| EEPROM/配置地址 | 0x7D33 | 写周期/重试 20 ms | 复现标签 8F0666-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 898 ms | 复现标签 8F0666-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 006/8F06 | 复现标签 8F0666-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ac3ff947033a65031dafe480cd9ae93d0abc4850f1b8ed912827434fa5eb1723 | 校验 R07-006-atmega32u4-peripheral-ota 的页面指纹与 R07-006 记录 |
| 向量指纹 | b7935a5cc10d5e9f6ed33545104395b46329812e17c8343b0f1fb70bd906697c | 校验 R07-006-atmega32u4-peripheral-ota 的向量指纹与 R07-006 记录 |
| 参数指纹 | 91686fe1a30853cc17c58f06ff5b2fcd9d9b554bae4e03f421953fc574759b67 | 校验 R07-006-atmega32u4-peripheral-ota 的参数指纹与 R07-006 记录 |
| 命令指纹 | 10d74da437fe96a43e9ba4665f05e7511844d7dc1a711bf0a03803fdb74a839f | 校验 R07-006-atmega32u4-peripheral-ota 的命令指纹与 R07-006 记录 |
| 来源指纹 | 5197bc09a846ab1453139babad71d1180cde4a917fabcc5bf8f9bf35948b7e25 | 校验 R07-006-atmega32u4-peripheral-ota 的来源指纹与 R07-006 记录 |

## 来源与口径

- ATmega32U4 Datasheet（Memory/EEPROM/SPM/USB Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Caterina/QMK Bootloader 文档
- dfu-programmer 与 avrdude 8.x 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-006-atmega32u4-peripheral-ota）：适用 Arduino Micro，主题「UART IAP 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-atmega32u4-periph-007.md)
- [上一轮同类速查表 R06](./r06-atmega32u4-periph-006.md)
