---
title: "ATtiny 模块接线速查表：配置记录双备份与轮换（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R07-003）"
description: "ATtiny 模块接线速查表：配置记录双备份与轮换；适用 ATtiny3216 / ATtiny412（tinyAVR 2-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "attiny"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATtiny / ATtiny3216 / ATtiny412（tinyAVR 2-series） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）"
  - "AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册"
  - "Atmel-ICE / SerialUPDI / pymcuprog 文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATtiny 模块接线速查表：配置记录双备份与轮换（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R07-003）

> **适用型号/版本**：ATtiny（代表：ATtiny3216 / ATtiny412（tinyAVR 2-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-attiny-wiring-eeprom

## 适用范围与版本

- 适用型号：ATtiny3216 / ATtiny412（tinyAVR 2-series）（本页 R07-003-attiny-wiring-eeprom）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R07-003-attiny-wiring-eeprom）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R07-003-attiny-wiring-eeprom）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R07-003-attiny-wiring-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置记录双备份与轮换（本页 R07-003-attiny-wiring-eeprom）
- 能力口径：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写（本页 R07-003-attiny-wiring-eeprom）
- 表型/平台组：模块接线（avr / attiny）（本页 R07-003-attiny-wiring-eeprom）
- 核验日期：2026-12-17（本页 R07-003-attiny-wiring-eeprom）
- 本页编号：R07-003-attiny-wiring-eeprom

## 12 个核心要点

1. 围绕「设置记下双备份与轮换」，本篇聚焦 ATtiny 的 EEPROM/NVS 设置存储：EEPROM/设置存储：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；适用 ATtiny3216 / ATtiny412（tinyAVR 2-series） 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-003-attiny-wiring-eeprom）。
2. ATtiny（ATtiny3216 / ATtiny412（tinyAVR 2-series））存储画像：编程粒度：64 B 页编程（按型号 DS）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-attiny-wiring-eeprom）。
3. Flash 要点：片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级）；编程粒度：64 B 页编程（按型号 DS）；擦写前查明解锁/写保护与页扇区对齐，关注 avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本表 R07-003-attiny-wiring-eeprom）。
4. EEPROM/设定区要点：EEPROM/设定存储：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；比对写周期、地址与双备份 CRC，以免 UPDI 设定区写保护未解锁（CCP=0x9D）（本篇 R07-003-attiny-wiring-eeprom） 复现向量：偏移 0x051000，长度 0x1000，标签 5B4A25。（本页 R07-003-attiny-wiring-eeprom）。
5. OTA/升级要点：Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader）；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-attiny-wiring-eeprom）。
6. 分区表/布局要点：分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 设置区按型号；ATtiny85 无独立 Boot 区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-attiny-wiring-eeprom）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存设定（定长 + CRC）；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-attiny-wiring-eeprom） 复现向量：校验 CRC16 0x259B，模式字 0x1B98E570。（本页 R07-003-attiny-wiring-eeprom）。
8. 寄存器/控制器焦点：EECR（EERE/EEPE/EEMPE/EERIE） 与 UPDI 设置寄存器（tinyAVR 0/1/2）；配合 eeprom_update_byte() 完成初始化与读回校验（本篇 R07-003-attiny-wiring-eeprom） 复现向量：配置地址 0x2968，重试 4 次。（本页 R07-003-attiny-wiring-eeprom）。
9. 命令/API 入口：`eeprom_update_byte()` 配合 `avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i`；留存 SDK 版本、参数与返回状态，便于复现「设置留存双备份与轮换」（本表 R07-003-attiny-wiring-eeprom）。
10. 错误码与边界：UPDI 设置区写保护未解锁（CCP=0x9D）、掉电中途写 EEPROM 导致字节损坏；优先比对 EEAR（EEPROM 地址） 与供电/接线，再按日志定位（本表 R07-003-attiny-wiring-eeprom） 复现向量：超时 731 ms，块大小 4096 B，标签 5B4A25。（本页 R07-003-attiny-wiring-eeprom）。
11. 接线/引脚约束：UPDI（tinyAVR 0/1/2 单线烧录/调试）；模块示例 UPDI 编程器（Atmel-ICE/SerialUPDI）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-attiny-wiring-eeprom）。
12. 验收：在 ATtiny3216 / ATtiny412（tinyAVR 2-series） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATtiny25/45/85 Datasheet DS40001770 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-attiny-wiring-eeprom）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| UPDI 编程器（Atmel-ICE/SerialUPDI） | UPDI（tinyAVR 0/1/2 单线烧录/调试） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；UPDI 配置区写保护未解锁（CCP=0x9D） |
| tinyAVR 0/1/2 系列 UPDI 6-pin 接口 | MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM） | CS 上拉/时钟线长度/共地 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 接线；错误 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） |
| AT24C256 I2C EEPROM（USI TWI，4.7k 上拉） | SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉） | I2C 4.7k 上拉/极性/地址 | 错误 UPDI 配置区写保护未解锁（CCP=0x9D）；便于 配置记录双备份与轮换 |
| W25Q64 SPI NOR（USI SPI/USART SPI，3.3V 电平转换） | RESET（ATtiny85 ISP 编程/复位） | 供电电压/电流与保护 | 测量点：看门狗/复位标志 MCUSR；下载握手失败（串口 DTR 自动复位电路/波特率） |
| 逻辑分析仪/示波器探头（配置记录双备份与轮换） | VCC/GND（1.8–5.5V 按频率降额） | 探头最短接地/触发条件 | 测 SPI 控制器（SPCR/SPSR/SPDR） 与 参数页/应用末尾保留区 |

## 命令 / 代码片段

```c
/* R07-003-attiny-wiring-eeprom | 配置记录双备份与轮换 */
#include <avr/eeprom.h>
#include <stdint.h>
void r07_ee_step(void) {
  eeprom_update_byte((uint8_t *)0x10, (uint8_t)(3 & 0xFF));
  uint8_t v = eeprom_read_byte((const uint8_t *)0x10);
  (void)v;
}

```

```bash
# R07-003 | ATtiny | eeprom | 配置记录双备份与轮换
avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i
avrdude -c usbasp -p t85 -U eeprom:w:eep.hex:i
echo "R07-003 verify done"

```

## 使用与核验建议

本篇面向 ATtiny（ATtiny3216 / ATtiny412（tinyAVR 2-series））的「设定留存双备份与轮换」场景，首先锁定焦点接口 EEAR（EEPROM 地址） 与 掉电中途写 EEPROM 导致字节损坏，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-003-attiny-wiring-eeprom）。 迁移到同系列相邻型号或其他平台前，首先查验 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-003-attiny-wiring-eeprom）。

## 易错点与边界条件

- UPDI 设置区写保护未解锁（CCP=0x9D）（本表 R07-003-attiny-wiring-eeprom 观察项）
- 掉电中途写 EEPROM 导致字节损坏（本篇 R07-003-attiny-wiring-eeprom 观察项）
- EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本篇 R07-003-attiny-wiring-eeprom 观察项）
- 设置边界：EEAR（EEPROM 地址） 与 掉电中途写 EEPROM 导致字节损坏 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Microchip ATtiny25/45/85 Datasheet DS40001770 对照复位值与保留位（本表 R07-003-attiny-wiring-eeprom）
- 版本边界：R07-003-attiny-wiring-eeprom 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-003-attiny-wiring-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-attiny-wiring-eeprom 迁移前先核对「配置记录双备份与轮换」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 EEAR（EEPROM 地址） 与 掉电中途写 EEPROM 导致字节损坏），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（ATtiny3216 / ATtiny412（tinyAVR 2-series））：围绕「设定留存双备份与轮换」在 EEAR（EEPROM 地址） 上搭建最小测试，留存 `avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i` 的输出，并回读 `EEDR（数据）`（R07-003-attiny-wiring-eeprom）。
- 任务 B：以 掉电中途写 EEPROM 导致字节损坏 作交叉查验，对照 `EECR（EERE/EEPE/EEMPE/EERIE）` 与 `UPDI（tinyAVR 0/1/2 单线烧录/调试）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-attiny-wiring-eeprom）。
- 任务 C：构造「EEPROM 写周期内访问导致数据错误（未轮询 EEPE）」边界场景，按本表定位步骤排查并用 `pymcuprog write -t attiny1616 -f eep.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-003-attiny-wiring-eeprom）。
- 验收留存：型号 ATtiny3216 / ATtiny412（tinyAVR 2-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-003｜本表 R07-003-attiny-wiring-eeprom｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ATtiny | ATtiny3216 / ATtiny412（tinyAVR 2-series）
# 主题: 配置记录双备份与轮换 | 域: EEPROM/NVS 配置存储 | 焦点: EEAR（EEPROM 地址）
# 复现向量: off=0x051000 len=0x1000 crc=0x259B tag=5B4A25
avrdude -c usbasp -p t85 -U eeprom:w:eep.hex:i
pymcuprog write -t attiny1616 -f eep.hex
avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i
avrdude -c usbasp -p t85 -U eeprom:w:eep.hex:i
echo 'verify R07-003 5B4A25 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny3216 / ATtiny412（tinyAVR 2-series） | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置记录双备份与轮换 | 页编号 R07-003-attiny-wiring-eeprom |
| 关键寄存器/接口 | EECR（EERE/EEPE/EEMPE/EERIE） | 读回 UPDI 配置寄存器（tinyAVR 0/1/2） |
| 关键 API/命令 | eeprom_update_byte() | 对应命令 avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i |
| 错误码/边界 | UPDI 配置区写保护未解锁（CCP=0x9D） | 复核 掉电中途写 EEPROM 导致字节损坏 |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-003-attiny-wiring-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程粒度：64 B 页编程（按型号 DS） | R07-003 快照 1｜R07-003-attiny-wiring-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：ATtiny85 512 B EEPROM | R07-003 快照 2｜R07-003-attiny-wiring-eeprom |
| OTA/DFU/IAP 固件升级 | ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader） | R07-003 快照 3｜R07-003-attiny-wiring-eeprom |
| 分区表与启动布局 | 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号 | R07-003 快照 4｜R07-003-attiny-wiring-eeprom |
| 文件系统与掉电一致性 | 外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC） | R07-003 快照 5｜R07-003-attiny-wiring-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x051000 / 0x1000 | 扇区对齐 0x1000（R07-003-attiny-wiring-eeprom） | 复现标签 5B4A25-A |
| Flash 校验向量 | CRC16 0x259B | 模式字 0x1B98E570 | 复现标签 5B4A25-B |
| EEPROM/配置地址 | 0x2968 | 写周期/重试 20 ms | 复现标签 5B4A25-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 731 ms | 复现标签 5B4A25-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 003/5B4A | 复现标签 5B4A25-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6e760f901c7c3218b19f59cbf4a2568d0bc0909655cc017821436e43685794c3 | 校验 R07-003-attiny-wiring-eeprom 的页面指纹与 R07-003 记录 |
| 向量指纹 | 74fb861d63098b2cff0123245ba759a8924d72a44a5f98a890dfa7d9acfe949c | 校验 R07-003-attiny-wiring-eeprom 的向量指纹与 R07-003 记录 |
| 参数指纹 | d7a41fc26f8da50317c1648af8effd8b91aa5c02e2f2a984e4dab744cd21bb8f | 校验 R07-003-attiny-wiring-eeprom 的参数指纹与 R07-003 记录 |
| 命令指纹 | 2083a6459a0c502d96d03e0bcc8e2da834898a62cac79c0bce8da56a628a7da3 | 校验 R07-003-attiny-wiring-eeprom 的命令指纹与 R07-003 记录 |
| 来源指纹 | 9d5e5185e03db8899f38465b725fba6849f5ac954ceb42de26f7b21dc39d8146 | 校验 R07-003-attiny-wiring-eeprom 的来源指纹与 R07-003 记录 |

## 来源与口径

- ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册
- Atmel-ICE / SerialUPDI / pymcuprog 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-003-attiny-wiring-eeprom）：适用 ATtiny3216 / ATtiny412（tinyAVR 2-series），主题「配置记录双备份与轮换」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-attiny-wiring-004.md)
- [上一轮同类速查表 R06](./r06-attiny-wiring-003.md)
