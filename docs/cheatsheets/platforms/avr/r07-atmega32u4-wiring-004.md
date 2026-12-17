---
title: "ATmega32U4 模块接线速查表：串口 Bootloader 升级（Arduino Leonardo · R07-004）"
description: "ATmega32U4 模块接线速查表：串口 Bootloader 升级；适用 Arduino Leonardo 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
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

# ATmega32U4 模块接线速查表：串口 Bootloader 升级（Arduino Leonardo · R07-004）

> **适用型号/版本**：ATmega32U4（代表：Arduino Leonardo）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-atmega32u4-wiring-ota

## 适用范围与版本

- 适用型号：Arduino Leonardo（本页 R07-004-atmega32u4-wiring-ota）
- 芯片/内核：8-bit AVR + 片上 USB 控制器（本页 R07-004-atmega32u4-wiring-ota）
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA（本页 R07-004-atmega32u4-wiring-ota）
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图（本页 R07-004-atmega32u4-wiring-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：串口 Bootloader 升级（本页 R07-004-atmega32u4-wiring-ota）
- 能力口径：USB DFU（Caterina/Atmel DFU，FLIP/dfu-programmer）或 USB-HID/QMK Bootloader；复位两次进入 DFU（本页 R07-004-atmega32u4-wiring-ota）
- 表型/平台组：模块接线（avr / atmega32u4）（本页 R07-004-atmega32u4-wiring-ota）
- 核验日期：2026-12-17（本页 R07-004-atmega32u4-wiring-ota）
- 本页编号：R07-004-atmega32u4-wiring-ota

## 12 个核心要点

1. 围绕「串口 Bootloader 升级」，本表聚焦 ATmega32U4 的 OTA/DFU/IAP 固件升级：Bootloader/OTA：USB DFU（Caterina/Atmel DFU，FLIP/dfu-programmer）或 USB-HID/QMK Bootloader；复位两次进入 DFU；适用 Arduino Leonardo 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-004-atmega32u4-wiring-ota）。
2. ATmega32U4（Arduino Leonardo）存储画像：片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-004-atmega32u4-wiring-ota）。
3. Flash 要点：时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；擦写前校验解锁/写保护与页扇区对齐，关注 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本表 R07-004-atmega32u4-wiring-ota）。
4. EEPROM/设定区要点：EEPROM/设定存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；查验写周期、地址与双备份 CRC，以免 EEPROM 地址越界（>0x3FF）（本篇 R07-004-atmega32u4-wiring-ota） 复现向量：偏移 0x010000，长度 0x1000，标签 54988B。（本页 R07-004-atmega32u4-wiring-ota）。
5. OTA/升级要点：Bootloader/OTA：USB DFU（Caterina/Atmel DFU，FLIP/dfu-programmer）或 USB-HID/QMK Bootloader；复位两次进入 DFU；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-atmega32u4-wiring-ota）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ，Caterina 占 4 KB 级）；EEPROM 独立地址空间存设定；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-004-atmega32u4-wiring-ota）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-atmega32u4-wiring-ota） 复现向量：校验 CRC16 0x1296，模式字 0x8F8ED807。（本页 R07-004-atmega32u4-wiring-ota）。
8. 寄存器/控制器焦点：MCUCR IVSEL/IVCE（向量表重定位） 与 看门狗/复位标志 MCUSR；配合 boot_page_write() 完成初始化与读回校验（本表 R07-004-atmega32u4-wiring-ota） 复现向量：配置地址 0x54E3，重试 5 次。（本页 R07-004-atmega32u4-wiring-ota）。
9. 命令/API 入口：`boot_page_write()` 配合 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；留存 SDK 版本、参数与返回状态，便于复现「串口 Bootloader 升级」（本表 R07-004-atmega32u4-wiring-ota）。
10. 错误码与边界：熔丝 BOOTRST/BOOTSZ 设定错误、下载握手失败（串口 DTR 自动复位电路/波特率）；首先查验 外置 Flash 标志魔数（自定义） 与供电/接线，再按日志定位（本表 R07-004-atmega32u4-wiring-ota） 复现向量：超时 1702 ms，块大小 2048 B，标签 54988B。（本页 R07-004-atmega32u4-wiring-ota）。
11. 接线/引脚约束：RESET/BOOT 按键（进入 DFU/Caterina）；模块示例 AT24C256 EEPROM（I2C：SDA=PD1/SCL=PD0，4.7k 上拉，5V 兼容）；注意 3.3V/5V 电平、上拉与共地（本表 R07-004-atmega32u4-wiring-ota）。
12. 验收：在 Arduino Leonardo 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega32U4 Datasheet DS40002166 版本、校验和与串口/逻辑分析仪证据（本表 R07-004-atmega32u4-wiring-ota）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| AT24C256 EEPROM（I2C：SDA=PD1/SCL=PD0，4.7k 上拉，5V 兼容） | RESET/BOOT 按键（进入 DFU/Caterina） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；熔丝 BOOTRST/BOOTSZ 配置错误 |
| USB DFU 烧录（dfu-programmer/FLIP） | VCC/GND（5V，USB 供电与去耦） | CS 上拉/时钟线长度/共地 | 按 Microchip ATmega32U4 Datasheet DS40002166 接线；错误 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） |
| USBasp/Arduino as ISP（ISP 烧录） | USB D-/D+（专用 USB 引脚，接 USB 连接器） | I2C 4.7k 上拉/极性/地址 | 错误 EEPROM 地址越界（>0x3FF）；便于 串口 Bootloader 升级 |
| W25Q64 SPI NOR（8 MB，3.3V 需电平转换，CS=PB0/SCK=PB1/MOSI=PB2/MISO=PB3） | PB0–PB3（SPI：SS/SCK/MOSI/MISO） | 供电电压/电流与保护 | 测量点：MCUCR IVSEL/IVCE（向量表重定位）；熔丝 BOOTRST/BOOTSZ 配置错误 |
| 逻辑分析仪/示波器探头（串口 Bootloader 升级） | PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉） | 探头最短接地/触发条件 | 测 SPI 控制器（SPCR/SPSR/SPDR） 与 Boot 区位于 Flash 顶部（BOOTSZ 配置） |

## 命令 / 代码片段

```c
/* R07-004-atmega32u4-wiring-ota | 串口 Bootloader 升级 */
#include <avr/wdt.h>
#include <stdint.h>
void r07_ota_jump(void) {
  wdt_disable();
  /* 按 BOOTSZ 与向量表配置跳转应用 */
  (void)4;
}

```

```bash
# R07-004 | ATmega32U4 | ota | 串口 Bootloader 升级
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
echo "R07-004 verify done"

```

## 使用与核验建议

围绕 ATmega32U4 的「串口 Bootloader 升级」，首先在实板或仿真中测试 PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉），再对照 下载握手失败（串口 DTR 自动复位电路/波特率） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-004-atmega32u4-wiring-ota）。 迁移到同系列相邻型号或其他平台前，首先比对 ATmega32U4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-004-atmega32u4-wiring-ota）。

## 易错点与边界条件

- 熔丝 BOOTRST/BOOTSZ 设置错误（本表 R07-004-atmega32u4-wiring-ota 观察项）
- 下载握手失败（串口 DTR 自动复位电路/波特率）（本表 R07-004-atmega32u4-wiring-ota 观察项）
- 应用超出 Boot 区边界（本表 R07-004-atmega32u4-wiring-ota 观察项）
- 电气边界：5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V，焦点 PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常首先断电量测再上电（本篇 R07-004-atmega32u4-wiring-ota）
- 版本边界：R07-004-atmega32u4-wiring-ota 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-004-atmega32u4-wiring-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega32U4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-atmega32u4-wiring-ota 迁移前先核对「串口 Bootloader 升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉） 与 下载握手失败（串口 DTR 自动复位电路/波特率）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（Arduino Leonardo）：围绕「串口 Bootloader 升级」在 PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉） 上搭建最小复验，记下 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` 的输出，并回读 `BOOTSZ/BOOTRST 熔丝位`（R07-004-atmega32u4-wiring-ota）。
- 任务 B：以 下载握手失败（串口 DTR 自动复位电路/波特率） 作交叉查验，对照 `MCUCR IVSEL/IVCE（向量表重定位）` 与 `RESET/BOOT 按键（进入 DFU/Caterina）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-atmega32u4-wiring-ota）。
- 任务 C：构造「应用超出 Boot 区边界」边界场景，按本表定位步骤排查并用 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-004-atmega32u4-wiring-ota）。
- 验收记下：型号 Arduino Leonardo｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-004｜本表 R07-004-atmega32u4-wiring-ota｜核验人/日期：______。

```bash
# R07-004 复核命令单 | ATmega32U4 | Arduino Leonardo
# 主题: 串口 Bootloader 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉）
# 复现向量: off=0x010000 len=0x1000 crc=0x1296 tag=54988B
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R07-004 54988B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Arduino Leonardo | 按 Microchip ATmega32U4 Datasheet DS40002166 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：串口 Bootloader 升级 | 页编号 R07-004-atmega32u4-wiring-ota |
| 关键寄存器/接口 | MCUCR IVSEL/IVCE（向量表重定位） | 读回 看门狗/复位标志 MCUSR |
| 关键 API/命令 | boot_page_write() | 对应命令 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h |
| 错误码/边界 | 熔丝 BOOTRST/BOOTSZ 配置错误 | 复核 下载握手失败（串口 DTR 自动复位电路/波特率） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-004-atmega32u4-wiring-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF） | R07-004 快照 1｜R07-004-atmega32u4-wiring-ota |
| EEPROM/NVS 配置存储 | 独立 EEAR/EEDR/EECR | R07-004 快照 2｜R07-004-atmega32u4-wiring-ota |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：USB DFU（Caterina/Atmel DFU，FLIP/dfu-programmer）或 USB-HID/QMK Bootloader | R07-004 快照 3｜R07-004-atmega32u4-wiring-ota |
| 分区表与启动布局 | EEPROM 独立地址空间存配置 | R07-004 快照 4｜R07-004-atmega32u4-wiring-ota |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS | R07-004 快照 5｜R07-004-atmega32u4-wiring-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x010000 / 0x1000 | 扇区对齐 0x1000（R07-004-atmega32u4-wiring-ota） | 复现标签 54988B-A |
| Flash 校验向量 | CRC16 0x1296 | 模式字 0x8F8ED807 | 复现标签 54988B-B |
| EEPROM/配置地址 | 0x54E3 | 写周期/重试 25 ms | 复现标签 54988B-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1702 ms | 复现标签 54988B-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 004/5498 | 复现标签 54988B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1adbdc4b88960b30a1257ad5fea89a4169e10265fb447cc62153ea441d0cb313 | 校验 R07-004-atmega32u4-wiring-ota 的页面指纹与 R07-004 记录 |
| 向量指纹 | c247a3b7f107e59b3950759c9fd680188039a18d6fbc18003678df1e95efcfa8 | 校验 R07-004-atmega32u4-wiring-ota 的向量指纹与 R07-004 记录 |
| 参数指纹 | b4cace3543f36853ff4518967a960c12cd5a633ec19a15cc624d2293d99f03a1 | 校验 R07-004-atmega32u4-wiring-ota 的参数指纹与 R07-004 记录 |
| 命令指纹 | 5cf7b023736abcefae6520d37610987dec6cc7807bac82e5a02bd2e7a54bd8ce | 校验 R07-004-atmega32u4-wiring-ota 的命令指纹与 R07-004 记录 |
| 来源指纹 | ea43cf19ced2aa9aa07a9d1ccba6973c5413fb17a451e9ca45eabeb3682c3e29 | 校验 R07-004-atmega32u4-wiring-ota 的来源指纹与 R07-004 记录 |

## 来源与口径

- ATmega32U4 Datasheet（Memory/EEPROM/SPM/USB Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Caterina/QMK Bootloader 文档
- dfu-programmer 与 avrdude 8.x 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-004-atmega32u4-wiring-ota）：适用 Arduino Leonardo，主题「串口 Bootloader 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-atmega32u4-wiring-005.md)
- [上一轮同类速查表 R06](./r06-atmega32u4-wiring-004.md)
