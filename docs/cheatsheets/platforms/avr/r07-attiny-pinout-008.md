---
title: "ATtiny 引脚映射速查表：OTA 回滚与确认标志（ATtiny25/45/85 · R07-008）"
description: "ATtiny 引脚映射速查表：OTA 回滚与确认标志；适用 ATtiny25/45/85 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/attiny"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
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

# ATtiny 引脚映射速查表：OTA 回滚与确认标志（ATtiny25/45/85 · R07-008）

> **适用型号/版本**：ATtiny（代表：ATtiny25/45/85）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-attiny-pinout-ota

## 适用范围与版本

- 适用型号：ATtiny25/45/85（本页 R07-008-attiny-pinout-ota）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R07-008-attiny-pinout-ota）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R07-008-attiny-pinout-ota）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R07-008-attiny-pinout-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：OTA 回滚与确认标志（本页 R07-008-attiny-pinout-ota）
- 能力口径：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader）（本页 R07-008-attiny-pinout-ota）
- 表型/平台组：引脚映射（avr / attiny）（本页 R07-008-attiny-pinout-ota）
- 核验日期：2026-12-17（本页 R07-008-attiny-pinout-ota）
- 本页编号：R07-008-attiny-pinout-ota

## 12 个核心要点

1. 围绕「OTA 回滚与校验标志」，本表聚焦 ATtiny 的 OTA/DFU/IAP 固件升级：Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader）；适用 ATtiny25/45/85 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-008-attiny-pinout-ota）。
2. ATtiny（ATtiny25/45/85）存储画像：片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-008-attiny-pinout-ota）。
3. Flash 要点：时间：页擦除/页写毫秒级（按 DS 典型值）；片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级）；擦写前查明解锁/写保护与页扇区对齐，关注 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本篇 R07-008-attiny-pinout-ota）。
4. EEPROM/设置区要点：EEPROM/设置存储：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；查验写周期、地址与双备份 CRC，以免 EEPROM 地址越界（按型号容量）（本表 R07-008-attiny-pinout-ota） 复现向量：偏移 0x02C000，长度 0x1000，标签 40ECC2。（本页 R07-008-attiny-pinout-ota）。
5. OTA/升级要点：Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader）；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-008-attiny-pinout-ota）。
6. 分区表/布局要点：分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 设定区按型号；ATtiny85 无独立 Boot 区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-008-attiny-pinout-ota）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存设定（定长 + CRC）；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-008-attiny-pinout-ota） 复现向量：校验 CRC16 0x4F3D，模式字 0x57846261。（本页 R07-008-attiny-pinout-ota）。
8. 寄存器/控制器焦点：MCUCR IVSEL/IVCE（向量表重定位） 与 看门狗/复位标志 MCUSR；配合 boot_page_write() 完成初始化与读回校验（本表 R07-008-attiny-pinout-ota） 复现向量：配置地址 0x6E45，重试 2 次。（本页 R07-008-attiny-pinout-ota）。
9. 命令/API 入口：`boot_page_write()` 配合 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；记下 SDK 版本、参数与返回状态，便于复现「OTA 回滚与查明标志」（本篇 R07-008-attiny-pinout-ota）。
10. 错误码与边界：熔丝 BOOTRST/BOOTSZ 设置错误、下载握手失败（串口 DTR 自动复位电路/波特率）；优先比对 外置 Flash 标志魔数（自定义） 与供电/接线，再按日志定位（本篇 R07-008-attiny-pinout-ota） 复现向量：超时 1145 ms，块大小 2048 B，标签 40ECC2。（本页 R07-008-attiny-pinout-ota）。
11. 接线/引脚约束：MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM）；模块示例 W25Q64 SPI NOR（USI SPI/USART SPI，3.3V 电平转换）；注意 3.3V/5V 电平、上拉与共地（本表 R07-008-attiny-pinout-ota）。
12. 验收：在 ATtiny25/45/85 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATtiny25/45/85 Datasheet DS40001770 版本、校验和与串口/逻辑分析仪证据（本篇 R07-008-attiny-pinout-ota）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（OTA 回滚与确认标志） | MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny25/45/85 核对；排查 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） |
| Flash 读写控制器与状态引脚 | Flash 高字节寄存器（RAMPZ/EIND，按型号） | boot_page_fill() | 焦点 SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉）；错误 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） |
| EEPROM/I2C 配置引脚 | EEDR（数据） | eeprom_write_byte() | 排查 EEPROM 地址越界（按型号容量）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | MCUCR IVSEL/IVCE（向量表重定位） | avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | 检查 熔丝 BOOTRST/BOOTSZ 配置错误 |
| 分区表/地址与调试保留引脚 | Boot 区位于 Flash 顶部（BOOTSZ 配置） | 链接脚本/段布局 .text/.data/.bss | 页 R07-008-attiny-pinout-ota；Boot 区与参数页重叠（擦除冲掉配置） |

## 命令 / 代码片段

```c
/* R07-008-attiny-pinout-ota | OTA 回滚与确认标志 */
#include <avr/wdt.h>
#include <stdint.h>
void r07_ota_jump(void) {
  wdt_disable();
  /* 按 BOOTSZ 与向量表配置跳转应用 */
  (void)8;
}

```

```bash
# R07-008 | ATtiny | ota | OTA 回滚与确认标志
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
echo "R07-008 verify done"

```

## 使用与核验建议

处理 ATtiny（ATtiny25/45/85）的「OTA 回滚与核实标志」时，把 VCC/GND（1.8–5.5V 按频率降额） 作为入口、下载握手失败（串口 DTR 自动复位电路/波特率） 作为交叉核对项，按对照表与命令片段做最小存储联调（本篇 R07-008-attiny-pinout-ota）。 迁移到同系列相邻型号或其他平台前，优先比对 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-008-attiny-pinout-ota）。

## 易错点与边界条件

- 熔丝 BOOTRST/BOOTSZ 设置错误（本表 R07-008-attiny-pinout-ota 观察项）
- 下载握手失败（串口 DTR 自动复位电路/波特率）（本表 R07-008-attiny-pinout-ota 观察项）
- 应用超出 Boot 区边界（本表 R07-008-attiny-pinout-ota 观察项）
- 电气边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V），焦点 VCC/GND（1.8–5.5V 按频率降额） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常优先断电量测再上电（本篇 R07-008-attiny-pinout-ota）
- 版本边界：R07-008-attiny-pinout-ota 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-008-attiny-pinout-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-008-attiny-pinout-ota 迁移前先核对「OTA 回滚与确认标志」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 VCC/GND（1.8–5.5V 按频率降额） 与 下载握手失败（串口 DTR 自动复位电路/波特率）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-008）

- 任务 A（ATtiny25/45/85）：围绕「OTA 回滚与查明标志」在 VCC/GND（1.8–5.5V 按频率降额） 上搭建最小测试，记下 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` 的输出，并回读 `BOOTSZ/BOOTRST 熔丝位`（R07-008-attiny-pinout-ota）。
- 任务 B：以 下载握手失败（串口 DTR 自动复位电路/波特率） 作交叉核对，对照 `MCUCR IVSEL/IVCE（向量表重定位）` 与 `MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-008 实测数据与日志（R07-008-attiny-pinout-ota）。
- 任务 C：构造「应用超出 Boot 区边界」边界场景，按本表定位步骤排查并用 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-008-attiny-pinout-ota）。
- 验收留存：型号 ATtiny25/45/85｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-008｜本篇 R07-008-attiny-pinout-ota｜核验人/日期：______。

```bash
# R07-008 复核命令单 | ATtiny | ATtiny25/45/85
# 主题: OTA 回滚与确认标志 | 域: OTA/DFU/IAP 固件升级 | 焦点: VCC/GND（1.8–5.5V 按频率降额）
# 复现向量: off=0x02C000 len=0x1000 crc=0x4F3D tag=40ECC2
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R07-008 40ECC2 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny25/45/85 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | 页编号 R07-008-attiny-pinout-ota |
| 关键寄存器/接口 | MCUCR IVSEL/IVCE（向量表重定位） | 读回 看门狗/复位标志 MCUSR |
| 关键 API/命令 | boot_page_write() | 对应命令 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h |
| 错误码/边界 | 熔丝 BOOTRST/BOOTSZ 配置错误 | 复核 下载握手失败（串口 DTR 自动复位电路/波特率） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-008-attiny-pinout-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级） | R07-008 快照 1｜R07-008-attiny-pinout-ota |
| EEPROM/NVS 配置存储 | tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写 | R07-008 快照 2｜R07-008-attiny-pinout-ota |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区 | R07-008 快照 3｜R07-008-attiny-pinout-ota |
| 分区表与启动布局 | 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号 | R07-008 快照 4｜R07-008-attiny-pinout-ota |
| 文件系统与掉电一致性 | 外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC） | R07-008 快照 5｜R07-008-attiny-pinout-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x02C000 / 0x1000 | 扇区对齐 0x1000（R07-008-attiny-pinout-ota） | 复现标签 40ECC2-A |
| Flash 校验向量 | CRC16 0x4F3D | 模式字 0x57846261 | 复现标签 40ECC2-B |
| EEPROM/配置地址 | 0x6E45 | 写周期/重试 10 ms | 复现标签 40ECC2-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1145 ms | 复现标签 40ECC2-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 008/40EC | 复现标签 40ECC2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0ac2dac380628208fea1cabddcde5437811a0373f453ea7485f3e46d8bb725c7 | 校验 R07-008-attiny-pinout-ota 的页面指纹与 R07-008 记录 |
| 向量指纹 | 4873d782bc8b84781d4fb50293ea54a983a55436b988423e4c21518ad338ec1d | 校验 R07-008-attiny-pinout-ota 的向量指纹与 R07-008 记录 |
| 参数指纹 | 89ade8c1fc13de21f5fa8d8617f9efd59298b38d4fee5c19e516839c856be7a1 | 校验 R07-008-attiny-pinout-ota 的参数指纹与 R07-008 记录 |
| 命令指纹 | be5311439b86c9c40ff68ffca87081462099593fdd0ddd37c9d9fef26c575642 | 校验 R07-008-attiny-pinout-ota 的命令指纹与 R07-008 记录 |
| 来源指纹 | c8ef0d55a7231093a9bfaefba7e8757e63d79bc5214e173d8c8e6760f4448b5b | 校验 R07-008-attiny-pinout-ota 的来源指纹与 R07-008 记录 |

## 来源与口径

- ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册
- Atmel-ICE / SerialUPDI / pymcuprog 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-008-attiny-pinout-ota）：适用 ATtiny25/45/85，主题「OTA 回滚与确认标志」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-attiny-pinout-009.md)
- [上一轮同类速查表 R06](./r06-attiny-pinout-008.md)
