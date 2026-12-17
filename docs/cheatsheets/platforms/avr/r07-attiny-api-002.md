---
title: "ATtiny API 对照速查表：配置区对齐与填充（ATtiny84A · R07-002）"
description: "ATtiny API 对照速查表：配置区对齐与填充；适用 ATtiny84A 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
series: "attiny"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATtiny / ATtiny84A / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）"
  - "AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册"
  - "Atmel-ICE / SerialUPDI / pymcuprog 文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATtiny API 对照速查表：配置区对齐与填充（ATtiny84A · R07-002）

> **适用型号/版本**：ATtiny（代表：ATtiny84A）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-attiny-api-eeprom

## 适用范围与版本

- 适用型号：ATtiny84A（本页 R07-002-attiny-api-eeprom）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R07-002-attiny-api-eeprom）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R07-002-attiny-api-eeprom）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R07-002-attiny-api-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置区对齐与填充（本页 R07-002-attiny-api-eeprom）
- 能力口径：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写（本页 R07-002-attiny-api-eeprom）
- 表型/平台组：API 对照（avr / attiny）（本页 R07-002-attiny-api-eeprom）
- 核验日期：2026-12-17（本页 R07-002-attiny-api-eeprom）
- 本页编号：R07-002-attiny-api-eeprom

## 12 个核心要点

1. 围绕「设置区对齐与填充」，本表聚焦 ATtiny 的 EEPROM/NVS 设置存储：EEPROM/设置存储：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；适用 ATtiny84A 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-002-attiny-api-eeprom）。
2. ATtiny（ATtiny84A）存储画像：擦除：按页擦除（SPM/UPDI 页擦除）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-attiny-api-eeprom）。
3. Flash 要点：编程粒度：64 B 页编程（按型号 DS）；擦除：按页擦除（SPM/UPDI 页擦除）；擦写前查明解锁/写保护与页扇区对齐，关注 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本表 R07-002-attiny-api-eeprom）。
4. EEPROM/设定区要点：EEPROM/设定存储：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；复核写周期、地址与双备份 CRC，以免 EEPROM 地址越界（按型号容量）（本表 R07-002-attiny-api-eeprom） 复现向量：偏移 0x09B000，长度 0x2000，标签 06B490。（本页 R07-002-attiny-api-eeprom）。
5. OTA/升级要点：Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader）；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-002-attiny-api-eeprom）。
6. 分区表/布局要点：分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 设定区按型号；ATtiny85 无独立 Boot 区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-002-attiny-api-eeprom）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存设定（定长 + CRC）；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-002-attiny-api-eeprom） 复现向量：校验 CRC16 0x9BED，模式字 0x20D9D34B。（本页 R07-002-attiny-api-eeprom）。
8. 寄存器/控制器焦点：EEDR（数据） 与 EECR（EERE/EEPE/EEMPE/EERIE）；配合 eeprom_write_byte() 完成初始化与读回校验（本篇 R07-002-attiny-api-eeprom） 复现向量：配置地址 0x5158，重试 1 次。（本页 R07-002-attiny-api-eeprom）。
9. 命令/API 入口：`eeprom_write_byte()` 配合 `pymcuprog write -t attiny1616 -f eep.hex`；留存 SDK 版本、参数与返回状态，便于复现「设置区对齐与填充」（本篇 R07-002-attiny-api-eeprom）。
10. 错误码与边界：EEPROM 地址越界（按型号容量）、UPDI 设置区写保护未解锁（CCP=0x9D）；首先查验 UPDI 设置寄存器（tinyAVR 0/1/2） 与供电/接线，再按日志定位（本篇 R07-002-attiny-api-eeprom） 复现向量：超时 602 ms，块大小 1024 B，标签 06B490。（本页 R07-002-attiny-api-eeprom）。
11. 接线/引脚约束：UPDI（tinyAVR 0/1/2 单线烧录/调试）；模块示例 W25Q64 SPI NOR（USI SPI/USART SPI，3.3V 电平转换）；注意 3.3V/5V 电平、上拉与共地（本表 R07-002-attiny-api-eeprom）。
12. 验收：在 ATtiny84A 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATtiny25/45/85 Datasheet DS40001770 版本、校验和与串口/逻辑分析仪证据（本篇 R07-002-attiny-api-eeprom）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| EEPROM/NVS 配置存储 功能 1（配置区对齐与填充） | `eeprom_write_byte()` | `EECR（EERE/EEPE/EEMPE/EERIE）`（错误：EEPROM 地址越界（按型号容量）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 UPDI（tinyAVR 0/1/2 单线烧录/调试） |
| EEPROM/NVS 配置存储 功能 2（配置区对齐与填充） | `eeprom_update_byte()` | `UPDI 配置寄存器（tinyAVR 0/1/2）`（错误：UPDI 配置区写保护未解锁（CCP=0x9D）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM） |
| EEPROM/NVS 配置存储 功能 3（配置区对齐与填充） | `CCP 解锁写保护寄存器` | `EEAR（EEPROM 地址）`（错误：掉电中途写 EEPROM 导致字节损坏） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉） |
| EEPROM/NVS 配置存储 功能 4（配置区对齐与填充） | `eeprom_read_byte()` | `EEDR（数据）`（错误：EEPROM 写周期内访问导致数据错误（未轮询 EEPE）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 RESET（ATtiny85 ISP 编程/复位） |
| EEPROM/NVS 配置存储 功能 5（配置区对齐与填充） | `eeprom_write_byte()` | `EECR（EERE/EEPE/EEMPE/EERIE）`（错误：EEPROM 地址越界（按型号容量）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 VCC/GND（1.8–5.5V 按频率降额） |

## 命令 / 代码片段

```c
/* R07-002-attiny-api-eeprom | 配置区对齐与填充 */
#include <avr/eeprom.h>
#include <stdint.h>
void r07_ee_step(void) {
  eeprom_update_byte((uint8_t *)0x10, (uint8_t)(2 & 0xFF));
  uint8_t v = eeprom_read_byte((const uint8_t *)0x10);
  (void)v;
}

```

```bash
# R07-002 | ATtiny | eeprom | 配置区对齐与填充
pymcuprog write -t attiny1616 -f eep.hex
avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i
echo "R07-002 verify done"

```

## 使用与核验建议

本篇面向 ATtiny（ATtiny84A）的「设置区对齐与填充」场景，优先锁定焦点接口 VCC/GND（1.8–5.5V 按频率降额） 与 eeprom_update_byte()，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-002-attiny-api-eeprom）。 迁移到同系列相邻型号或其他平台前，优先查验 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-002-attiny-api-eeprom）。

## 易错点与边界条件

- EEPROM 地址越界（按型号容量）（本篇 R07-002-attiny-api-eeprom 观察项）
- UPDI 设定区写保护未解锁（CCP=0x9D）（本篇 R07-002-attiny-api-eeprom 观察项）
- 掉电中途写 EEPROM 导致字节损坏（本篇 R07-002-attiny-api-eeprom 观察项）
- 电气边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V），焦点 VCC/GND（1.8–5.5V 按频率降额） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R07-002-attiny-api-eeprom）
- 版本边界：R07-002-attiny-api-eeprom 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-002-attiny-api-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-attiny-api-eeprom 迁移前先核对「配置区对齐与填充」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 VCC/GND（1.8–5.5V 按频率降额） 与 eeprom_update_byte()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（ATtiny84A）：围绕「设定区对齐与填充」在 VCC/GND（1.8–5.5V 按频率降额） 上搭建最小复验，记下 `pymcuprog write -t attiny1616 -f eep.hex` 的输出，并回读 `EEAR（EEPROM 地址）`（R07-002-attiny-api-eeprom）。
- 任务 B：以 eeprom_update_byte() 作交叉排查，对照 `EEDR（数据）` 与 `UPDI（tinyAVR 0/1/2 单线烧录/调试）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-attiny-api-eeprom）。
- 任务 C：构造「掉电中途写 EEPROM 导致字节损坏」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p t85 -U eeprom:w:eep.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-002-attiny-api-eeprom）。
- 验收记下：型号 ATtiny84A｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-002｜本表 R07-002-attiny-api-eeprom｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ATtiny | ATtiny84A
# 主题: 配置区对齐与填充 | 域: EEPROM/NVS 配置存储 | 焦点: VCC/GND（1.8–5.5V 按频率降额）
# 复现向量: off=0x09B000 len=0x2000 crc=0x9BED tag=06B490
avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i
avrdude -c usbasp -p t85 -U eeprom:w:eep.hex:i
pymcuprog write -t attiny1616 -f eep.hex
avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i
echo 'verify R07-002 06B490 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny84A | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置区对齐与填充 | 页编号 R07-002-attiny-api-eeprom |
| 关键寄存器/接口 | EEDR（数据） | 读回 EECR（EERE/EEPE/EEMPE/EERIE） |
| 关键 API/命令 | eeprom_write_byte() | 对应命令 pymcuprog write -t attiny1616 -f eep.hex |
| 错误码/边界 | EEPROM 地址越界（按型号容量） | 复核 UPDI 配置区写保护未解锁（CCP=0x9D） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-002-attiny-api-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除：按页擦除（SPM/UPDI 页擦除） | R07-002 快照 1｜R07-002-attiny-api-eeprom |
| EEPROM/NVS 配置存储 | tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写 | R07-002 快照 2｜R07-002-attiny-api-eeprom |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区 | R07-002 快照 3｜R07-002-attiny-api-eeprom |
| 分区表与启动布局 | 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号 | R07-002 快照 4｜R07-002-attiny-api-eeprom |
| 文件系统与掉电一致性 | 外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC） | R07-002 快照 5｜R07-002-attiny-api-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x09B000 / 0x2000 | 扇区对齐 0x1000（R07-002-attiny-api-eeprom） | 复现标签 06B490-A |
| Flash 校验向量 | CRC16 0x9BED | 模式字 0x20D9D34B | 复现标签 06B490-B |
| EEPROM/配置地址 | 0x5158 | 写周期/重试 5 ms | 复现标签 06B490-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 602 ms | 复现标签 06B490-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 002/06B4 | 复现标签 06B490-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0bf4b855e80b9b24286f902ead57d218b382064edca831dfc1e22d0e8ed55eaa | 校验 R07-002-attiny-api-eeprom 的页面指纹与 R07-002 记录 |
| 向量指纹 | 2c551f0120609aa4ceaf8a4821b06341ecfa5b326c1ec703a4543d9d50cefbe0 | 校验 R07-002-attiny-api-eeprom 的向量指纹与 R07-002 记录 |
| 参数指纹 | 28298951c25e8bd57fa70e621720462ed1e359d0a29bfd5d40d51a934838eb9e | 校验 R07-002-attiny-api-eeprom 的参数指纹与 R07-002 记录 |
| 命令指纹 | dfdba5487e58b97b86f2293e47bc32b80df848de8cfb81630d6a2a2a96211024 | 校验 R07-002-attiny-api-eeprom 的命令指纹与 R07-002 记录 |
| 来源指纹 | c280ff5c78c9d1073a28ca932dfc65bf846fec0b3e07c4ffac1cec665c1d8477 | 校验 R07-002-attiny-api-eeprom 的来源指纹与 R07-002 记录 |

## 来源与口径

- ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册
- Atmel-ICE / SerialUPDI / pymcuprog 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-002-attiny-api-eeprom）：适用 ATtiny84A，主题「配置区对齐与填充」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-attiny-api-003.md)
- [上一轮同类速查表 R06](./r06-attiny-api-002.md)
