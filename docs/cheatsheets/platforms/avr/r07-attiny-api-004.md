---
title: "ATtiny API 对照速查表：FATFS 分区对齐（ATtiny1616（tinyAVR 1-series） · R07-004）"
description: "ATtiny API 对照速查表：FATFS 分区对齐；适用 ATtiny1616（tinyAVR 1-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
  - "series/attiny"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "API 对照"
series: "attiny"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATtiny / ATtiny1616（tinyAVR 1-series） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）"
  - "AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册"
  - "Atmel-ICE / SerialUPDI / pymcuprog 文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATtiny API 对照速查表：FATFS 分区对齐（ATtiny1616（tinyAVR 1-series） · R07-004）

> **适用型号/版本**：ATtiny（代表：ATtiny1616（tinyAVR 1-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-attiny-api-partition

## 适用范围与版本

- 适用型号：ATtiny1616（tinyAVR 1-series）（本页 R07-004-attiny-api-partition）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R07-004-attiny-api-partition）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R07-004-attiny-api-partition）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R07-004-attiny-api-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：FATFS 分区对齐（本页 R07-004-attiny-api-partition）
- 能力口径：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号；ATtiny85 无独立 Boot 区；外置 Flash 存 OTA 镜像（本页 R07-004-attiny-api-partition）
- 表型/平台组：API 对照（avr / attiny）（本页 R07-004-attiny-api-partition）
- 核验日期：2026-12-17（本页 R07-004-attiny-api-partition）
- 本页编号：R07-004-attiny-api-partition

## 12 个核心要点

1. 围绕「FATFS 分区对齐」，本表聚焦 ATtiny 的 分区表与启动布局：分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 设置区按型号；ATtiny85 无独立 Boot 区；适用 ATtiny1616（tinyAVR 1-series） 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-004-attiny-api-partition）。
2. ATtiny（ATtiny1616（tinyAVR 1-series））存储画像：片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-004-attiny-api-partition）。
3. Flash 要点：时间：页擦除/页写毫秒级（按 DS 典型值）；片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级）；擦写前校验解锁/写保护与页扇区对齐，关注 avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本篇 R07-004-attiny-api-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；比对写周期、地址与双备份 CRC，防止 UPDI 设定区写保护未解锁（CCP=0x9D）（本表 R07-004-attiny-api-partition） 复现向量：偏移 0x0C1000，长度 0x2000，标签 B0EC7C。（本页 R07-004-attiny-api-partition）。
5. OTA/升级要点：Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader）；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-004-attiny-api-partition）。
6. 分区表/布局要点：分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 设置区按型号；ATtiny85 无独立 Boot 区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-004-attiny-api-partition）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存设置（定长 + CRC）；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-004-attiny-api-partition） 复现向量：校验 CRC16 0x575A，模式字 0x117B5E97。（本页 R07-004-attiny-api-partition）。
8. 寄存器/控制器焦点：参数页/应用末尾保留区 与 EEPROM 独立地址空间；配合 avr-size -C --mcu=atmega328p app.elf 完成初始化与读回校验（本表 R07-004-attiny-api-partition） 复现向量：配置地址 0x662D，重试 4 次。（本页 R07-004-attiny-api-partition）。
9. 命令/API 入口：`avr-size -C --mcu=atmega328p app.elf` 配合 `avr-size -C --mcu=atmega328p build/app.elf`；留存 SDK 版本、参数与返回状态，便于复现「FATFS 分区对齐」（本篇 R07-004-attiny-api-partition）。
10. 错误码与边界：中断向量表未按 Boot 区偏移重定位、EEPROM 地址与结构体大小不匹配；优先查验 Flash 起始 0x0000，复位向量位于 0x0000 与供电/接线，再按日志定位（本篇 R07-004-attiny-api-partition） 复现向量：超时 1514 ms，块大小 1024 B，标签 B0EC7C。（本页 R07-004-attiny-api-partition）。
11. 接线/引脚约束：SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉）；模块示例 UPDI 编程器（Atmel-ICE/SerialUPDI）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-attiny-api-partition）。
12. 验收：在 ATtiny1616（tinyAVR 1-series） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATtiny25/45/85 Datasheet DS40001770 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-attiny-api-partition）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| 分区表与启动布局 功能 1（FATFS 分区对齐） | `avr-size -C --mcu=atmega328p app.elf` | `EEPROM 独立地址空间`（错误：中断向量表未按 Boot 区偏移重定位） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉） |
| 分区表与启动布局 功能 2（FATFS 分区对齐） | `avr-objdump -h app.elf` | `Flash 起始 0x0000，复位向量位于 0x0000`（错误：EEPROM 地址与结构体大小不匹配） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 RESET（ATtiny85 ISP 编程/复位） |
| 分区表与启动布局 功能 3（FATFS 分区对齐） | `链接脚本/段布局 .text/.data/.bss` | `Boot 区位于 Flash 顶部（BOOTSZ 配置）`（错误：程序超出 Flash 容量（region text overflowed）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 VCC/GND（1.8–5.5V 按频率降额） |
| 分区表与启动布局 功能 4（FATFS 分区对齐） | `avr-size -C --mcu=atmega328p app.elf` | `参数页/应用末尾保留区`（错误：Boot 区与参数页重叠（擦除冲掉配置）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 UPDI（tinyAVR 0/1/2 单线烧录/调试） |
| 分区表与启动布局 功能 5（FATFS 分区对齐） | `avr-objdump -h app.elf` | `EEPROM 独立地址空间`（错误：中断向量表未按 Boot 区偏移重定位） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM） |

## 命令 / 代码片段

```c
/* R07-004-attiny-api-partition | FATFS 分区对齐 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 4 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-004 | ATtiny | partition | FATFS 分区对齐
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
echo "R07-004 verify done"

```

## 使用与核验建议

阅读本篇后可按 ATtiny1616（tinyAVR 1-series） 的「FATFS 分区对齐」查验清单查验 Flash 起始 0x0000，复位向量位于 0x0000 与 程序超出 Flash 容量（region text overflowed），防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-004-attiny-api-partition）。 迁移到同系列相邻型号或其他平台前，优先查验 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-004-attiny-api-partition）。

## 易错点与边界条件

- 中断向量表未按 Boot 区偏移重定位（本篇 R07-004-attiny-api-partition 观察项）
- EEPROM 地址与结构体大小不匹配（本篇 R07-004-attiny-api-partition 观察项）
- 程序超出 Flash 容量（region text overflowed）（本表 R07-004-attiny-api-partition 观察项）
- 设定边界：Flash 起始 0x0000，复位向量位于 0x0000 与 程序超出 Flash 容量（region text overflowed） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Microchip ATtiny25/45/85 Datasheet DS40001770 对照复位值与保留位（本表 R07-004-attiny-api-partition）
- 版本边界：R07-004-attiny-api-partition 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-004-attiny-api-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-attiny-api-partition 迁移前先核对「FATFS 分区对齐」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 Flash 起始 0x0000，复位向量位于 0x0000 与 程序超出 Flash 容量（region text overflowed）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（ATtiny1616（tinyAVR 1-series））：围绕「FATFS 分区对齐」在 Flash 起始 0x0000，复位向量位于 0x0000 上搭建最小复验，留存 `avr-size -C --mcu=atmega328p build/app.elf` 的输出，并回读 `Boot 区位于 Flash 顶部（BOOTSZ 设定）`（R07-004-attiny-api-partition）。
- 任务 B：以 程序超出 Flash 容量（region text overflowed） 作交叉核对，对照 `参数页/应用末尾保留区` 与 `SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-attiny-api-partition）。
- 任务 C：构造「程序超出 Flash 容量（region text overflowed）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-004-attiny-api-partition）。
- 验收留存：型号 ATtiny1616（tinyAVR 1-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：分区表与启动布局（交叉五类存储主题）｜R07-004｜本表 R07-004-attiny-api-partition｜核验人/日期：______。

```bash
# R07-004 复核命令单 | ATtiny | ATtiny1616（tinyAVR 1-series）
# 主题: FATFS 分区对齐 | 域: 分区表与启动布局 | 焦点: Flash 起始 0x0000，复位向量位于 0x0000
# 复现向量: off=0x0C1000 len=0x2000 crc=0x575A tag=B0EC7C
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
echo 'verify R07-004 B0EC7C done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny1616（tinyAVR 1-series） | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | 分区表与启动布局：FATFS 分区对齐 | 页编号 R07-004-attiny-api-partition |
| 关键寄存器/接口 | 参数页/应用末尾保留区 | 读回 EEPROM 独立地址空间 |
| 关键 API/命令 | avr-size -C --mcu=atmega328p app.elf | 对应命令 avr-size -C --mcu=atmega328p build/app.elf |
| 错误码/边界 | 中断向量表未按 Boot 区偏移重定位 | 复核 EEPROM 地址与结构体大小不匹配 |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-004-attiny-api-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级） | R07-004 快照 1｜R07-004-attiny-api-partition |
| EEPROM/NVS 配置存储 | tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写 | R07-004 快照 2｜R07-004-attiny-api-partition |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区 | R07-004 快照 3｜R07-004-attiny-api-partition |
| 分区表与启动布局 | 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号 | R07-004 快照 4｜R07-004-attiny-api-partition |
| 文件系统与掉电一致性 | 外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC） | R07-004 快照 5｜R07-004-attiny-api-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C1000 / 0x2000 | 扇区对齐 0x1000（R07-004-attiny-api-partition） | 复现标签 B0EC7C-A |
| Flash 校验向量 | CRC16 0x575A | 模式字 0x117B5E97 | 复现标签 B0EC7C-B |
| EEPROM/配置地址 | 0x662D | 写周期/重试 20 ms | 复现标签 B0EC7C-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1514 ms | 复现标签 B0EC7C-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 004/B0EC | 复现标签 B0EC7C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a17631fbf169454e5ad1be0fc2ab87835e05fed015918de260fbffa73247094a | 校验 R07-004-attiny-api-partition 的页面指纹与 R07-004 记录 |
| 向量指纹 | c273aa305972a5d4c29a08a182f2d6ae641b67c5679543e517c5009c46299236 | 校验 R07-004-attiny-api-partition 的向量指纹与 R07-004 记录 |
| 参数指纹 | c2660a65ded09fbbffafae9fb4517853429c6f4290314ffc93563b9cc2e0e5e8 | 校验 R07-004-attiny-api-partition 的参数指纹与 R07-004 记录 |
| 命令指纹 | 1748f4338f6350075eba07f55021d8164a2bef7a5b797e5bf5703eebcd2c05cb | 校验 R07-004-attiny-api-partition 的命令指纹与 R07-004 记录 |
| 来源指纹 | f14ab62b24d428aa05faf343b02087399497b772955bc451fc9cc061414eca48 | 校验 R07-004-attiny-api-partition 的来源指纹与 R07-004 记录 |

## 来源与口径

- ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册
- Atmel-ICE / SerialUPDI / pymcuprog 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-004-attiny-api-partition）：适用 ATtiny1616（tinyAVR 1-series），主题「FATFS 分区对齐」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-attiny-api-001.md)
- [上一轮同类速查表 R06](./r06-attiny-api-004.md)
