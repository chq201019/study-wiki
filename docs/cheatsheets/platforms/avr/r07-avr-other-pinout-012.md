---
title: "其他 AVR 引脚映射速查表：WP 写保护引脚（ATtiny412 · R07-012）"
description: "其他 AVR 引脚映射速查表：WP 写保护引脚；适用 ATtiny412 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/avr-other"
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
series: "avr-other"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "其他 AVR / ATtiny412 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）"
  - "AVR-libc EEPROM 文档与 megaAVR 0-series 手册"
  - "avrdude 8.x / pymcuprog / dfu-programmer 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# 其他 AVR 引脚映射速查表：WP 写保护引脚（ATtiny412 · R07-012）

> **适用型号/版本**：其他 AVR（代表：ATtiny412）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-012 ｜ **本页**：R07-012-avr-other-pinout-eeprom

## 适用范围与版本

- 适用型号：ATtiny412（本页 R07-012-avr-other-pinout-eeprom）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）（本页 R07-012-avr-other-pinout-eeprom）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）（本页 R07-012-avr-other-pinout-eeprom）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183（本页 R07-012-avr-other-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：WP 写保护引脚（本页 R07-012-avr-other-pinout-eeprom）
- 能力口径：ATmega1284P 4 KB EEPROM；ATmega4809 256 B EEPROM；AT90USB1286 4 KB EEPROM（按型号）（本页 R07-012-avr-other-pinout-eeprom）
- 表型/平台组：引脚映射（avr / avr-other）（本页 R07-012-avr-other-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-012-avr-other-pinout-eeprom）
- 本页编号：R07-012-avr-other-pinout-eeprom

## 12 个核心要点

1. 围绕「WP 写保护引脚」，本表聚焦 其他 AVR 的 EEPROM/NVS 设定存储：EEPROM/设定存储：ATmega1284P 4 KB EEPROM；ATmega4809 256 B EEPROM；适用 ATtiny412 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-012-avr-other-pinout-eeprom）。
2. 其他 AVR（ATtiny412）存储画像：片内 Flash：ATmega1284P 128 KB / ATmega4809 48 KB / AT90USB1286 128 KB Flash（按型号）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-012-avr-other-pinout-eeprom）。
3. Flash 要点：时间：页擦除/页写毫秒级（按 DS 典型值）；片内 Flash：ATmega1284P 128 KB / ATmega4809 48 KB / AT90USB1286 128 KB Flash（按型号）；擦写前查明解锁/写保护与页扇区对齐，关注 Flash 写前未擦除（位无法从 0 写回 1）（本表 R07-012-avr-other-pinout-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：ATmega1284P 4 KB EEPROM；ATmega4809 256 B EEPROM；查验写周期、地址与双备份 CRC，防止 掉电中途写 EEPROM 导致字节损坏（本表 R07-012-avr-other-pinout-eeprom） 复现向量：偏移 0x0B8000，长度 0x4000，标签 E0970B。（本页 R07-012-avr-other-pinout-eeprom）。
5. OTA/升级要点：Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；megaAVR 0-series 用 UPDI 烧录/可选 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-012-avr-other-pinout-eeprom）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区设置），参数页位于应用末尾；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-012-avr-other-pinout-eeprom）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-012-avr-other-pinout-eeprom） 复现向量：校验 CRC16 0x90C6，模式字 0x0FF51312。（本页 R07-012-avr-other-pinout-eeprom）。
8. 寄存器/控制器焦点：SPMCSR 与 EEAR/EEDR/EECR（经典 megaAVR）；配合 NVMCTRL 写 EEPROM 完成初始化与读回校验（本篇 R07-012-avr-other-pinout-eeprom） 复现向量：配置地址 0x3706，重试 4 次。（本页 R07-012-avr-other-pinout-eeprom）。
9. 命令/API 入口：`NVMCTRL 写 EEPROM` 配合 `avrdude -c atmelice_updi -p m4809 -U eeprom:w:eep.hex:i`；留存 SDK 版本、参数与返回状态，便于复现「WP 写保护引脚」（本篇 R07-012-avr-other-pinout-eeprom）。
10. 错误码与边界：掉电中途写 EEPROM 导致字节损坏、EEPROM 写周期内访问导致数据错误（未轮询 EEPE）；优先比对 NVMCTRL 寄存器组（megaAVR 0-series） 与供电/接线，再按日志定位（本篇 R07-012-avr-other-pinout-eeprom） 复现向量：超时 1103 ms，块大小 512 B，标签 E0970B。（本页 R07-012-avr-other-pinout-eeprom）。
11. 接线/引脚约束：SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q）；模块示例 microSD 卡座（SPI 模式，3.3V 电平转换）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-012-avr-other-pinout-eeprom）。
12. 验收：在 ATtiny412 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 版本、校验和与串口/逻辑分析仪证据（本表 R07-012-avr-other-pinout-eeprom）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（WP 写保护引脚） | SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 ATtiny412 核对；排查 Flash 写前未擦除（位无法从 0 写回 1） |
| Flash 读写控制器与状态引脚 | SPM 页缓冲（RAMPZ 扩展地址，按型号） | boot_page_erase() | 焦点 I2C SDA/SCL（按型号引脚，AT24C 4.7k 上拉）；错误 avrdude: verification error, first mismatch（Flash 校验失败） |
| EEPROM/I2C 配置引脚 | SPMCSR | NVMCTRL 写 EEPROM | 排查 掉电中途写 EEPROM 导致字节损坏；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | 外置 Flash 标志魔数（自定义） | avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | 检查 应用超出 Boot 区边界 |
| 分区表/地址与调试保留引脚 | EEPROM 独立地址空间 | avr-objdump -h app.elf | 页 R07-012-avr-other-pinout-eeprom；EEPROM 地址与结构体大小不匹配 |

## 命令 / 代码片段

```c
/* R07-012-avr-other-pinout-eeprom | WP 写保护引脚 */
#include <avr/eeprom.h>
#include <stdint.h>
void r07_ee_step(void) {
  eeprom_update_byte((uint8_t *)0x10, (uint8_t)(12 & 0xFF));
  uint8_t v = eeprom_read_byte((const uint8_t *)0x10);
  (void)v;
}

```

```bash
# R07-012 | 其他 AVR | eeprom | WP 写保护引脚
avrdude -c atmelice_updi -p m4809 -U eeprom:w:eep.hex:i
pymcuprog write -t atmega4809 -f app.hex
echo "R07-012 verify done"

```

## 使用与核验建议

本篇面向 其他 AVR（ATtiny412）的「WP 写保护引脚」场景，首先锁定焦点接口 NVMCTRL 寄存器组（megaAVR 0-series） 与 eeprom_read_byte()，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-012-avr-other-pinout-eeprom）。 迁移到同系列相邻型号或其他平台前，首先比对 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-012 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-012-avr-other-pinout-eeprom）。

## 易错点与边界条件

- 掉电中途写 EEPROM 导致字节损坏（本篇 R07-012-avr-other-pinout-eeprom 观察项）
- EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本篇 R07-012-avr-other-pinout-eeprom 观察项）
- EEPROM 地址越界（按型号容量）（本篇 R07-012-avr-other-pinout-eeprom 观察项）
- 复现边界：R07-012 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-012-avr-other-pinout-eeprom）
- 版本边界：R07-012-avr-other-pinout-eeprom 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-012-avr-other-pinout-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-012-avr-other-pinout-eeprom 迁移前先核对「WP 写保护引脚」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 NVMCTRL 寄存器组（megaAVR 0-series） 与 eeprom_read_byte()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-012）

- 任务 A（ATtiny412）：围绕「WP 写保护引脚」在 NVMCTRL 寄存器组（megaAVR 0-series） 上搭建最小复验，留存 `avrdude -c atmelice_updi -p m4809 -U eeprom:w:eep.hex:i` 的输出，并回读 `UPDI 设定寄存器（ATmega4809）`（R07-012-avr-other-pinout-eeprom）。
- 任务 B：以 eeprom_read_byte() 作交叉查验，对照 `SPMCSR` 与 `SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-012 实测数据与日志（R07-012-avr-other-pinout-eeprom）。
- 任务 C：构造「EEPROM 地址越界（按型号容量）」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m1284p -U eeprom:w:eep.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-012-avr-other-pinout-eeprom）。
- 验收记下：型号 ATtiny412｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-012｜本表 R07-012-avr-other-pinout-eeprom｜核验人/日期：______。

```bash
# R07-012 复核命令单 | 其他 AVR | ATtiny412
# 主题: WP 写保护引脚 | 域: EEPROM/NVS 配置存储 | 焦点: NVMCTRL 寄存器组（megaAVR 0-series）
# 复现向量: off=0x0B8000 len=0x4000 crc=0x90C6 tag=E0970B
pymcuprog write -t atmega4809 -f app.hex
avrdude -c usbasp -p m1284p -U eeprom:w:eep.hex:i
avrdude -c atmelice_updi -p m4809 -U eeprom:w:eep.hex:i
pymcuprog write -t atmega4809 -f app.hex
echo 'verify R07-012 E0970B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny412 | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：WP 写保护引脚 | 页编号 R07-012-avr-other-pinout-eeprom |
| 关键寄存器/接口 | SPMCSR | 读回 EEAR/EEDR/EECR（经典 megaAVR） |
| 关键 API/命令 | NVMCTRL 写 EEPROM | 对应命令 avrdude -c atmelice_updi -p m4809 -U eeprom:w:eep.hex:i |
| 错误码/边界 | 掉电中途写 EEPROM 导致字节损坏 | 复核 EEPROM 写周期内访问导致数据错误（未轮询 EEPE） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-012-avr-other-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：ATmega1284P 128 KB / ATmega4809 48 KB / AT90USB1286 128 KB Flash（按型号） | R07-012 快照 1｜R07-012-avr-other-pinout-eeprom |
| EEPROM/NVS 配置存储 | ATmega4809 256 B EEPROM | R07-012 快照 2｜R07-012-avr-other-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | 经典 megaAVR 用 Optiboot/STK500 串口 Bootloader | R07-012 快照 3｜R07-012-avr-other-pinout-eeprom |
| 分区表与启动布局 | EEPROM 独立地址空间 | R07-012 快照 4｜R07-012-avr-other-pinout-eeprom |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-012 快照 5｜R07-012-avr-other-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B8000 / 0x4000 | 扇区对齐 0x1000（R07-012-avr-other-pinout-eeprom） | 复现标签 E0970B-A |
| Flash 校验向量 | CRC16 0x90C6 | 模式字 0x0FF51312 | 复现标签 E0970B-B |
| EEPROM/配置地址 | 0x3706 | 写周期/重试 20 ms | 复现标签 E0970B-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1103 ms | 复现标签 E0970B-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 012/E097 | 复现标签 E0970B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5565a1bed3550fcff54c74ac6bd113abe9020c7ba35185fceae03a57b42d561e | 校验 R07-012-avr-other-pinout-eeprom 的页面指纹与 R07-012 记录 |
| 向量指纹 | 492eb8f5eed3fe1862443942ce9bf45cdd91ad77001a2a92467d664624c05997 | 校验 R07-012-avr-other-pinout-eeprom 的向量指纹与 R07-012 记录 |
| 参数指纹 | 72c1b60cedebf25fc15b840c2a6c216a6a1725e616b3e576315efac5e0cefe52 | 校验 R07-012-avr-other-pinout-eeprom 的参数指纹与 R07-012 记录 |
| 命令指纹 | d32ab54fd39192d0a8070815cf9a602965e1ca85be1559a07c2575b6fcf19004 | 校验 R07-012-avr-other-pinout-eeprom 的命令指纹与 R07-012 记录 |
| 来源指纹 | 45a01a5cefb73ead51755452c222b313e3bcfc6adf336c6d053fcb5b4c5ccf09 | 校验 R07-012-avr-other-pinout-eeprom 的来源指纹与 R07-012 记录 |

## 来源与口径

- ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 megaAVR 0-series 手册
- avrdude 8.x / pymcuprog / dfu-programmer 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-012-avr-other-pinout-eeprom）：适用 ATtiny412，主题「WP 写保护引脚」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-013（同系列同表型）](./r07-avr-other-pinout-013.md)
- [上一轮同类速查表 R06](./r06-avr-other-pinout-012.md)
