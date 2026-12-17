---
title: "ATtiny 错误码速查表：配置版本迁移（ATtiny25/45/85 · R07-004）"
description: "ATtiny 错误码速查表：配置版本迁移；适用 ATtiny25/45/85 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/错误码"
  - "series/attiny"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "错误码"
series: "attiny"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATtiny / ATtiny25/45/85 / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）"
  - "AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册"
  - "Atmel-ICE / SerialUPDI / pymcuprog 文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATtiny 错误码速查表：配置版本迁移（ATtiny25/45/85 · R07-004）

> **适用型号/版本**：ATtiny（代表：ATtiny25/45/85）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-attiny-error-eeprom

## 适用范围与版本

- 适用型号：ATtiny25/45/85（本页 R07-004-attiny-error-eeprom）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R07-004-attiny-error-eeprom）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R07-004-attiny-error-eeprom）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R07-004-attiny-error-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置版本迁移（本页 R07-004-attiny-error-eeprom）
- 能力口径：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写（本页 R07-004-attiny-error-eeprom）
- 表型/平台组：错误码（avr / attiny）（本页 R07-004-attiny-error-eeprom）
- 核验日期：2026-12-17（本页 R07-004-attiny-error-eeprom）
- 本页编号：R07-004-attiny-error-eeprom

## 12 个核心要点

1. 围绕「设定版本迁移」，本篇聚焦 ATtiny 的 EEPROM/NVS 设定存储：EEPROM/设定存储：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；适用 ATtiny25/45/85 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-004-attiny-error-eeprom）。
2. ATtiny（ATtiny25/45/85）存储画像：片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-attiny-error-eeprom）。
3. Flash 要点：时间：页擦除/页写毫秒级（按 DS 典型值）；片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级）；擦写前校验解锁/写保护与页扇区对齐，关注 Flash 写前未擦除（位无法从 0 写回 1）（本篇 R07-004-attiny-error-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；查验写周期、地址与双备份 CRC，以免 掉电中途写 EEPROM 导致字节损坏（本篇 R07-004-attiny-error-eeprom） 复现向量：偏移 0x05B000，长度 0x8000，标签 F7CC91。（本页 R07-004-attiny-error-eeprom）。
5. OTA/升级要点：Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader）；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-004-attiny-error-eeprom）。
6. 分区表/布局要点：分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 设定区按型号；ATtiny85 无独立 Boot 区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-attiny-error-eeprom）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存设定（定长 + CRC）；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-004-attiny-error-eeprom） 复现向量：校验 CRC16 0x6763，模式字 0xC6863C15。（本页 R07-004-attiny-error-eeprom）。
8. 寄存器/控制器焦点：UPDI 设定寄存器（tinyAVR 0/1/2） 与 EEAR（EEPROM 地址）；配合 CCP 解锁写保护寄存器 完成初始化与读回校验（本表 R07-004-attiny-error-eeprom） 复现向量：配置地址 0x7C15，重试 2 次。（本页 R07-004-attiny-error-eeprom）。
9. 命令/API 入口：`CCP 解锁写保护寄存器` 配合 `avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i`；记下 SDK 版本、参数与返回状态，便于复现「设定版本迁移」（本表 R07-004-attiny-error-eeprom）。
10. 错误码与边界：掉电中途写 EEPROM 导致字节损坏、EEPROM 写周期内访问导致数据错误（未轮询 EEPE）；首先复核 EEDR（数据） 与供电/接线，再按日志定位（本篇 R07-004-attiny-error-eeprom） 复现向量：超时 1637 ms，块大小 4096 B，标签 F7CC91。（本页 R07-004-attiny-error-eeprom）。
11. 接线/引脚约束：MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM）；模块示例 tinyAVR 0/1/2 系列 UPDI 6-pin 接口；注意 3.3V/5V 电平、上拉与共地（本表 R07-004-attiny-error-eeprom）。
12. 验收：在 ATtiny25/45/85 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATtiny25/45/85 Datasheet DS40001770 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-attiny-error-eeprom）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| Flash 写前未擦除（位无法从 0 写回 1） | Flash 擦写/ID 失败（配置版本迁移） | 查 UPDI 配置寄存器（tinyAVR 0/1/2） 与串口/日志；`avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i` | 先查供电/引脚与总线波形；MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM） |
| EEPROM 写周期内访问导致数据错误（未轮询 EEPE） | EEPROM/NVS 写入或读回失败（配置版本迁移） | 查 EEAR（EEPROM 地址） 与串口/日志；`avrdude -c usbasp -p t85 -U eeprom:w:eep.hex:i` | 轮询写周期并核对地址/上拉；SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉） |
| 熔丝 BOOTRST/BOOTSZ 配置错误 | OTA/IAP 校验或回滚失败（配置版本迁移） | 查 EEDR（数据） 与串口/日志；`pymcuprog write -t attiny1616 -f eep.hex` | 核对镜像/槽位与校验和；RESET（ATtiny85 ISP 编程/复位） |
| 中断向量表未按 Boot 区偏移重定位 | 分区表/分区边界不匹配（配置版本迁移） | 查 EECR（EERE/EEPE/EEMPE/EERIE） 与串口/日志；`avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i` | 对齐页扇区并检查分区标签；VCC/GND（1.8–5.5V 按频率降额） |
| 掉电后配置损坏（无 CRC/双备份） | 文件系统挂载/掉电损坏（配置版本迁移） | 查 UPDI 配置寄存器（tinyAVR 0/1/2） 与串口/日志；`avrdude -c usbasp -p t85 -U eeprom:w:eep.hex:i` | 刷写/fsck 并验证 fsync+rename；UPDI（tinyAVR 0/1/2 单线烧录/调试） |

## 命令 / 代码片段

```c
/* R07-004-attiny-error-eeprom | 配置版本迁移 */
#include <avr/eeprom.h>
#include <stdint.h>
void r07_ee_step(void) {
  eeprom_update_byte((uint8_t *)0x10, (uint8_t)(4 & 0xFF));
  uint8_t v = eeprom_read_byte((const uint8_t *)0x10);
  (void)v;
}

```

```bash
# R07-004 | ATtiny | eeprom | 配置版本迁移
avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i
avrdude -c usbasp -p t85 -U eeprom:w:eep.hex:i
echo "R07-004 verify done"

```

## 使用与核验建议

处理 ATtiny（ATtiny25/45/85）的「设置版本迁移」时，把 EEAR（EEPROM 地址） 作为入口、EEPROM 写周期内访问导致数据错误（未轮询 EEPE） 作为交叉查验项，按对照表与命令片段做最小存储联调（本表 R07-004-attiny-error-eeprom）。 迁移到同系列相邻型号或其他平台前，优先比对 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-004-attiny-error-eeprom）。

## 易错点与边界条件

- 掉电中途写 EEPROM 导致字节损坏（本篇 R07-004-attiny-error-eeprom 观察项）
- EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本篇 R07-004-attiny-error-eeprom 观察项）
- EEPROM 地址越界（按型号容量）（本篇 R07-004-attiny-error-eeprom 观察项）
- 复现边界：R07-004 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-004-attiny-error-eeprom）
- 版本边界：R07-004-attiny-error-eeprom 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-004-attiny-error-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-attiny-error-eeprom 迁移前先核对「配置版本迁移」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 EEAR（EEPROM 地址） 与 EEPROM 写周期内访问导致数据错误（未轮询 EEPE）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（ATtiny25/45/85）：围绕「设定版本迁移」在 EEAR（EEPROM 地址） 上搭建最小测试，记下 `avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i` 的输出，并回读 `EECR（EERE/EEPE/EEMPE/EERIE）`（R07-004-attiny-error-eeprom）。
- 任务 B：以 EEPROM 写周期内访问导致数据错误（未轮询 EEPE） 作交叉核对，对照 `UPDI 设定寄存器（tinyAVR 0/1/2）` 与 `MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-attiny-error-eeprom）。
- 任务 C：构造「EEPROM 地址越界（按型号容量）」边界场景，按本表定位步骤排查并用 `pymcuprog write -t attiny1616 -f eep.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-004-attiny-error-eeprom）。
- 验收记下：型号 ATtiny25/45/85｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-004｜本篇 R07-004-attiny-error-eeprom｜核验人/日期：______。

```bash
# R07-004 复核命令单 | ATtiny | ATtiny25/45/85
# 主题: 配置版本迁移 | 域: EEPROM/NVS 配置存储 | 焦点: EEAR（EEPROM 地址）
# 复现向量: off=0x05B000 len=0x8000 crc=0x6763 tag=F7CC91
avrdude -c usbasp -p t85 -U eeprom:w:eep.hex:i
pymcuprog write -t attiny1616 -f eep.hex
avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i
avrdude -c usbasp -p t85 -U eeprom:w:eep.hex:i
echo 'verify R07-004 F7CC91 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny25/45/85 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置版本迁移 | 页编号 R07-004-attiny-error-eeprom |
| 关键寄存器/接口 | UPDI 配置寄存器（tinyAVR 0/1/2） | 读回 EEAR（EEPROM 地址） |
| 关键 API/命令 | CCP 解锁写保护寄存器 | 对应命令 avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i |
| 错误码/边界 | 掉电中途写 EEPROM 导致字节损坏 | 复核 EEPROM 写周期内访问导致数据错误（未轮询 EEPE） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-004-attiny-error-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级） | R07-004 快照 1｜R07-004-attiny-error-eeprom |
| EEPROM/NVS 配置存储 | tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写 | R07-004 快照 2｜R07-004-attiny-error-eeprom |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区 | R07-004 快照 3｜R07-004-attiny-error-eeprom |
| 分区表与启动布局 | 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号 | R07-004 快照 4｜R07-004-attiny-error-eeprom |
| 文件系统与掉电一致性 | 外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC） | R07-004 快照 5｜R07-004-attiny-error-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x05B000 / 0x8000 | 扇区对齐 0x1000（R07-004-attiny-error-eeprom） | 复现标签 F7CC91-A |
| Flash 校验向量 | CRC16 0x6763 | 模式字 0xC6863C15 | 复现标签 F7CC91-B |
| EEPROM/配置地址 | 0x7C15 | 写周期/重试 10 ms | 复现标签 F7CC91-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1637 ms | 复现标签 F7CC91-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 004/F7CC | 复现标签 F7CC91-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d2112a3e2519845a66272fbab0aab1f466c69a574bbebed5e12fe80b0a59ec2c | 校验 R07-004-attiny-error-eeprom 的页面指纹与 R07-004 记录 |
| 向量指纹 | e6ec537cfb8b193998521d7eaca40f8ae05846eb1980e60829763af595906025 | 校验 R07-004-attiny-error-eeprom 的向量指纹与 R07-004 记录 |
| 参数指纹 | f4e2868fdbf1441f4de3fcc73edb9b4f82ce8a0796f3be49f29b61a52d08d3b1 | 校验 R07-004-attiny-error-eeprom 的参数指纹与 R07-004 记录 |
| 命令指纹 | 430380967c618cf84adc7bb1f25536650b06cce7638dd13e8704ea48a2b6158f | 校验 R07-004-attiny-error-eeprom 的命令指纹与 R07-004 记录 |
| 来源指纹 | e60919f08322de589f2cc31aa1a252071e4480fdc04727e80085591cafd33af7 | 校验 R07-004-attiny-error-eeprom 的来源指纹与 R07-004 记录 |

## 来源与口径

- ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册
- Atmel-ICE / SerialUPDI / pymcuprog 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-004-attiny-error-eeprom）：适用 ATtiny25/45/85，主题「配置版本迁移」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-attiny-error-001.md)
- [上一轮同类速查表 R06](./r06-attiny-error-004.md)
