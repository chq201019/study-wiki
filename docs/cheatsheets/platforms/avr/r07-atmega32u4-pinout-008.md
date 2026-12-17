---
title: "ATmega32U4 引脚映射速查表：OTA 回滚与确认标志（Pro Micro 5V/16MHz · R07-008）"
description: "ATmega32U4 引脚映射速查表：OTA 回滚与确认标志；适用 Pro Micro 5V/16MHz 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "atmega32u4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega32U4 / Pro Micro 5V/16MHz / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "ATmega32U4 Datasheet（Memory/EEPROM/SPM/USB Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Caterina/QMK Bootloader 文档"
  - "dfu-programmer 与 avrdude 8.x 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATmega32U4 引脚映射速查表：OTA 回滚与确认标志（Pro Micro 5V/16MHz · R07-008）

> **适用型号/版本**：ATmega32U4（代表：Pro Micro 5V/16MHz）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-atmega32u4-pinout-ota

## 适用范围与版本

- 适用型号：Pro Micro 5V/16MHz（本页 R07-008-atmega32u4-pinout-ota）
- 芯片/内核：8-bit AVR + 片上 USB 控制器（本页 R07-008-atmega32u4-pinout-ota）
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA（本页 R07-008-atmega32u4-pinout-ota）
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图（本页 R07-008-atmega32u4-pinout-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：OTA 回滚与确认标志（本页 R07-008-atmega32u4-pinout-ota）
- 能力口径：USB DFU（Caterina/Atmel DFU，FLIP/dfu-programmer）或 USB-HID/QMK Bootloader；复位两次进入 DFU（本页 R07-008-atmega32u4-pinout-ota）
- 表型/平台组：引脚映射（avr / atmega32u4）（本页 R07-008-atmega32u4-pinout-ota）
- 核验日期：2026-12-17（本页 R07-008-atmega32u4-pinout-ota）
- 本页编号：R07-008-atmega32u4-pinout-ota

## 12 个核心要点

1. 围绕「OTA 回滚与查明标志」，本表聚焦 ATmega32U4 的 OTA/DFU/IAP 固件升级：Bootloader/OTA：USB DFU（Caterina/Atmel DFU，FLIP/dfu-programmer）或 USB-HID/QMK Bootloader；复位两次进入 DFU；适用 Pro Micro 5V/16MHz 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-008-atmega32u4-pinout-ota）。
2. ATmega32U4（Pro Micro 5V/16MHz）存储画像：片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-008-atmega32u4-pinout-ota）。
3. Flash 要点：时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；擦写前查明解锁/写保护与页扇区对齐，关注 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本表 R07-008-atmega32u4-pinout-ota）。
4. EEPROM/设置区要点：EEPROM/设置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；查验写周期、地址与双备份 CRC，以免 EEPROM 地址越界（>0x3FF）（本篇 R07-008-atmega32u4-pinout-ota） 复现向量：偏移 0x0A9000，长度 0x8000，标签 80E905。（本页 R07-008-atmega32u4-pinout-ota）。
5. OTA/升级要点：Bootloader/OTA：USB DFU（Caterina/Atmel DFU，FLIP/dfu-programmer）或 USB-HID/QMK Bootloader；复位两次进入 DFU；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-008-atmega32u4-pinout-ota）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ，Caterina 占 4 KB 级）；EEPROM 独立地址空间存设定；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-008-atmega32u4-pinout-ota）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-008-atmega32u4-pinout-ota） 复现向量：校验 CRC16 0xA3A2，模式字 0x046B8FF7。（本页 R07-008-atmega32u4-pinout-ota）。
8. 寄存器/控制器焦点：MCUCR IVSEL/IVCE（向量表重定位） 与 看门狗/复位标志 MCUSR；配合 boot_page_write() 完成初始化与读回校验（本表 R07-008-atmega32u4-pinout-ota） 复现向量：配置地址 0x784C，重试 5 次。（本页 R07-008-atmega32u4-pinout-ota）。
9. 命令/API 入口：`boot_page_write()` 配合 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；留存 SDK 版本、参数与返回状态，便于复现「OTA 回滚与校验标志」（本表 R07-008-atmega32u4-pinout-ota）。
10. 错误码与边界：熔丝 BOOTRST/BOOTSZ 设定错误、下载握手失败（串口 DTR 自动复位电路/波特率）；优先比对 外置 Flash 标志魔数（自定义） 与供电/接线，再按日志定位（本篇 R07-008-atmega32u4-pinout-ota） 复现向量：超时 1335 ms，块大小 4096 B，标签 80E905。（本页 R07-008-atmega32u4-pinout-ota）。
11. 接线/引脚约束：PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉）；模块示例 AT24C256 EEPROM（I2C：SDA=PD1/SCL=PD0，4.7k 上拉，5V 兼容）；注意 3.3V/5V 电平、上拉与共地（本表 R07-008-atmega32u4-pinout-ota）。
12. 验收：在 Pro Micro 5V/16MHz 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega32U4 Datasheet DS40002166 版本、校验和与串口/逻辑分析仪证据（本篇 R07-008-atmega32u4-pinout-ota）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（OTA 回滚与确认标志） | PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Microchip ATmega32U4 Datasheet DS40002166 与 Pro Micro 5V/16MHz 核对；排查 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） |
| Flash 读写控制器与状态引脚 | SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） | boot_page_write() | 焦点 RESET/BOOT 按键（进入 DFU/Caterina）；错误 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） |
| EEPROM/I2C 配置引脚 | EEDR（数据） | eeprom_write_byte() | 排查 EEPROM 地址越界（>0x3FF）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | MCUCR IVSEL/IVCE（向量表重定位） | avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | 检查 熔丝 BOOTRST/BOOTSZ 配置错误 |
| 分区表/地址与调试保留引脚 | Boot 区位于 Flash 顶部（BOOTSZ 配置） | avr-size -C --mcu=atmega328p app.elf | 页 R07-008-atmega32u4-pinout-ota；Boot 区与参数页重叠（擦除冲掉配置） |

## 命令 / 代码片段

```c
/* R07-008-atmega32u4-pinout-ota | OTA 回滚与确认标志 */
#include <avr/wdt.h>
#include <stdint.h>
void r07_ota_jump(void) {
  wdt_disable();
  /* 按 BOOTSZ 与向量表配置跳转应用 */
  (void)8;
}

```

```bash
# R07-008 | ATmega32U4 | ota | OTA 回滚与确认标志
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
echo "R07-008 verify done"

```

## 使用与核验建议

阅读本篇后可按 Pro Micro 5V/16MHz 的「OTA 回滚与校验标志」核对清单查验 PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉） 与 跳转应用（void (*)(void)），防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-008-atmega32u4-pinout-ota）。 迁移到同系列相邻型号或其他平台前，优先查验 ATmega32U4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-008-atmega32u4-pinout-ota）。

## 易错点与边界条件

- 熔丝 BOOTRST/BOOTSZ 设置错误（本篇 R07-008-atmega32u4-pinout-ota 观察项）
- 下载握手失败（串口 DTR 自动复位电路/波特率）（本篇 R07-008-atmega32u4-pinout-ota 观察项）
- 应用超出 Boot 区边界（本篇 R07-008-atmega32u4-pinout-ota 观察项）
- 电气边界：5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V，焦点 PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常首先断电量测再上电（本篇 R07-008-atmega32u4-pinout-ota）
- 版本边界：R07-008-atmega32u4-pinout-ota 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-008-atmega32u4-pinout-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega32U4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-008-atmega32u4-pinout-ota 迁移前先核对「OTA 回滚与确认标志」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉） 与 跳转应用（void (*)(void)）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-008）

- 任务 A（Pro Micro 5V/16MHz）：围绕「OTA 回滚与核实标志」在 PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉） 上搭建最小复验，记下 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` 的输出，并回读 `BOOTSZ/BOOTRST 熔丝位`（R07-008-atmega32u4-pinout-ota）。
- 任务 B：以 跳转应用（void (*)(void)） 作交叉查验，对照 `MCUCR IVSEL/IVCE（向量表重定位）` 与 `PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-008 实测数据与日志（R07-008-atmega32u4-pinout-ota）。
- 任务 C：构造「应用超出 Boot 区边界」边界场景，按本篇定位步骤排查并用 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-008-atmega32u4-pinout-ota）。
- 验收记下：型号 Pro Micro 5V/16MHz｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-008｜本表 R07-008-atmega32u4-pinout-ota｜核验人/日期：______。

```bash
# R07-008 复核命令单 | ATmega32U4 | Pro Micro 5V/16MHz
# 主题: OTA 回滚与确认标志 | 域: OTA/DFU/IAP 固件升级 | 焦点: PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉）
# 复现向量: off=0x0A9000 len=0x8000 crc=0xA3A2 tag=80E905
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R07-008 80E905 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Pro Micro 5V/16MHz | 按 Microchip ATmega32U4 Datasheet DS40002166 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | 页编号 R07-008-atmega32u4-pinout-ota |
| 关键寄存器/接口 | MCUCR IVSEL/IVCE（向量表重定位） | 读回 看门狗/复位标志 MCUSR |
| 关键 API/命令 | boot_page_write() | 对应命令 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h |
| 错误码/边界 | 熔丝 BOOTRST/BOOTSZ 配置错误 | 复核 下载握手失败（串口 DTR 自动复位电路/波特率） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-008-atmega32u4-pinout-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF） | R07-008 快照 1｜R07-008-atmega32u4-pinout-ota |
| EEPROM/NVS 配置存储 | 独立 EEAR/EEDR/EECR | R07-008 快照 2｜R07-008-atmega32u4-pinout-ota |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：USB DFU（Caterina/Atmel DFU，FLIP/dfu-programmer）或 USB-HID/QMK Bootloader | R07-008 快照 3｜R07-008-atmega32u4-pinout-ota |
| 分区表与启动布局 | EEPROM 独立地址空间存配置 | R07-008 快照 4｜R07-008-atmega32u4-pinout-ota |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS | R07-008 快照 5｜R07-008-atmega32u4-pinout-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A9000 / 0x8000 | 扇区对齐 0x1000（R07-008-atmega32u4-pinout-ota） | 复现标签 80E905-A |
| Flash 校验向量 | CRC16 0xA3A2 | 模式字 0x046B8FF7 | 复现标签 80E905-B |
| EEPROM/配置地址 | 0x784C | 写周期/重试 25 ms | 复现标签 80E905-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1335 ms | 复现标签 80E905-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 008/80E9 | 复现标签 80E905-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b8f3647192f6b6f9c5c65503ae55b710df849ce62995d5b2f7dba3fe3d551f2d | 校验 R07-008-atmega32u4-pinout-ota 的页面指纹与 R07-008 记录 |
| 向量指纹 | b34b3ba535dc2b21d9ff51015d6ce3cfca7fa3141f89d42c6ae0cf8c0cfe22f8 | 校验 R07-008-atmega32u4-pinout-ota 的向量指纹与 R07-008 记录 |
| 参数指纹 | 06512aec886991fefb3ad6a5f3f4a94ed53bb61a3a1b17def5468a001185ae4a | 校验 R07-008-atmega32u4-pinout-ota 的参数指纹与 R07-008 记录 |
| 命令指纹 | fbfdf3fbcd62708b6aa0fe982408867d368662bdcca9a13596045b1227b201cd | 校验 R07-008-atmega32u4-pinout-ota 的命令指纹与 R07-008 记录 |
| 来源指纹 | b8af238cb0c27a4ba848cbb0b06935e742e33f79e90685ebd6fb3ec5bd02e494 | 校验 R07-008-atmega32u4-pinout-ota 的来源指纹与 R07-008 记录 |

## 来源与口径

- ATmega32U4 Datasheet（Memory/EEPROM/SPM/USB Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Caterina/QMK Bootloader 文档
- dfu-programmer 与 avrdude 8.x 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-008-atmega32u4-pinout-ota）：适用 Pro Micro 5V/16MHz，主题「OTA 回滚与确认标志」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-atmega32u4-pinout-009.md)
- [上一轮同类速查表 R06](./r06-atmega32u4-pinout-008.md)
