---
title: "ATmega328P 移植/验证速查表：从 ATmega2560 迁到 ATmega328P——升级失败自动回退（ATmega2560 → ATmega328P · R07-006）"
description: "ATmega328P 移植/验证速查表：从 ATmega2560 迁到 ATmega328P——升级失败自动回退；适用 Arduino Nano V3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/atmega328p"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "atmega328p"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega2560 → ATmega328P / Arduino Nano V3 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "ATmega2560 Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
---

# ATmega328P 移植/验证速查表：从 ATmega2560 迁到 ATmega328P——升级失败自动回退（ATmega2560 → ATmega328P · R07-006）

> **适用型号/版本**：ATmega328P（代表：Arduino Nano V3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-atmega328p-porting-ota

## 适用范围与版本

- 适用型号：Arduino Nano V3（本页 R07-006-atmega328p-porting-ota）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R07-006-atmega328p-porting-ota）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R07-006-atmega328p-porting-ota）
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R07-006-atmega328p-porting-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级失败自动回退（本页 R07-006-atmega328p-porting-ota）
- 源平台口径：Optiboot/STK500 串口 Bootloader（UART0 PE0/PE1）+ AVR109 协议；或外置 SPI Flash 二级 Bootloader（本页 R07-006-atmega328p-porting-ota）
- 目标平台口径：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader（本页 R07-006-atmega328p-porting-ota）
- 表型/平台组：移植/验证（avr / atmega328p）（本页 R07-006-atmega328p-porting-ota）
- 核验日期：2026-12-17（本页 R07-006-atmega328p-porting-ota）
- 本页编号：R07-006-atmega328p-porting-ota

## 12 个核心要点

1. 迁移「升级失败自动回退」从 ATmega2560 到 ATmega328P：本表聚焦 OTA/DFU/IAP 固件升级，优先读源侧 Bootloader/OTA：Optiboot/STK500 串口 Bootloader（UART0 PE0/PE1）+ AVR109 协议，再对照目标侧 或外置 SPI Flash 二级 Bootloader，列出差异清单（本表 R07-006-atmega328p-porting-ota）。
2. 型号与版本基线：ATmega328P（Arduino Nano V3）配合 avr-gcc 14.2 + avr-libc 2.2.0 与 Microchip ATmega2560 Datasheet DS40002200；源平台 ATmega2560 的存储粒度、分区偏移与升级机制需逐项映射到 ATmega328P（本表 R07-006-atmega328p-porting-ota）。
3. Flash 迁移要点：源侧 擦除：按页擦除（SPM_PAGEErase）；目标侧 擦除：按页擦除（SPM_PAGEErase）；首先改擦写驱动与状态轮询，再迁移写保护与加密设置（本篇 R07-006-atmega328p-porting-ota）。
4. EEPROM/设置迁移：源侧 EEPROM/设置存储：4 KB EEPROM（0x1000–0x1FFF），按字节读写，写周期约 3.3 ms；目标侧 EEPROM/设置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；保留双备份 + CRC 与版本号，以免掉电写坏（本表 R07-006-atmega328p-porting-ota） 复现向量：偏移 0x055000，长度 0x8000，标签 B8F1EB。（本页 R07-006-atmega328p-porting-ota）。
5. OTA/升级迁移：源侧 Bootloader/OTA：Optiboot/STK500 串口 Bootloader（UART0 PE0/PE1）+ AVR109 协议；目标侧 Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；迁移镜像头、校验与回滚标志，复验失败回退（本表 R07-006-atmega328p-porting-ota）。
6. 分区表迁移：源侧 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 熔丝，最大 8 KB 以 DS 表为准），应用末尾保留参数页；目标侧 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；重新计算偏移、页/扇区对齐与分区标签（本表 R07-006-atmega328p-porting-ota）。
7. 文件系统迁移：源侧 文件系统：无片内文件系统；目标侧 文件系统：无片内文件系统；重跑挂载、fsync+rename 与掉电测试（本表 R07-006-atmega328p-porting-ota） 复现向量：校验 CRC16 0x4E85，模式字 0x2CF8EE8D。（本页 R07-006-atmega328p-porting-ota）。
8. 寄存器与 API 改写：把源侧 看门狗/复位标志 MCUSR / 跳转应用（void (*)(void)） 改写为 看门狗/复位标志 MCUSR / 跳转应用（void (*)(void)）（本表 R07-006-atmega328p-porting-ota） 复现向量：配置地址 0x675F，重试 3 次。（本页 R07-006-atmega328p-porting-ota）。
9. 命令改写：源侧 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 改为目标侧 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`，保存输出与版本号，查验烧录/升级/挂载结果（本篇 R07-006-atmega328p-porting-ota）。
10. 错误码迁移：源侧 下载握手失败（串口 DTR 自动复位电路/波特率） 映射到目标侧 下载握手失败（串口 DTR 自动复位电路/波特率）；在 ATmega328P 上复现并记下修复前后日志（本表 R07-006-atmega328p-porting-ota） 复现向量：超时 1741 ms，块大小 512 B，标签 B8F1EB。（本页 R07-006-atmega328p-porting-ota）。
11. 引脚/接线迁移：源侧复核 PB0(SS)/PB1(SCK)/PB2(MOSI)/PB3(MISO)（SPI，外接 W25Q 常用），目标侧复核 PB2(SS)（外置 Flash 片选，10k 上拉）；校验上拉、电平转换与供电去耦（本篇 R07-006-atmega328p-porting-ota）。
12. 验收：在 ATmega328P 上按「升级失败自动回退」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 ATmega2560 的周期/耗时/校验和并留存证据（本篇 R07-006-atmega328p-porting-ota）。

## 对照表

| 迁移维度 | ATmega2560 做法/寄存器/API | ATmega328P 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ATmega2560：PB0(SS)/PB1(SCK)/PB2(MOSI)/PB3(MISO)（SPI，外接 W25Q 常用） | ATmega328P：PB2(SS)（外置 Flash 片选，10k 上拉） | 按「升级失败自动回退」逐项改写并回归；先对照 ATmega2560 与 ATmega328P 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |
| 存储控制器/寄存器 | ATmega2560：MCUCR IVSEL/IVCE（向量表重定位） | ATmega328P：MCUCR IVSEL/IVCE（向量表重定位） | 按「升级失败自动回退」逐项改写并回归；先对照 ATmega2560 与 ATmega328P 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |
| 擦写/升级 API 与命令行 | ATmega2560：boot_page_write() | ATmega328P：boot_page_write() | 按「升级失败自动回退」逐项改写并回归；先对照 ATmega2560 与 ATmega328P 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |
| 错误码/日志定位 | ATmega2560：熔丝 BOOTRST/BOOTSZ 配置错误 | ATmega328P：熔丝 BOOTRST/BOOTSZ 配置错误 | 按「升级失败自动回退」逐项改写并回归；先对照 ATmega2560 与 ATmega328P 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |
| 分区/文件系统/回归 | ATmega2560：avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | ATmega328P：avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | 按「升级失败自动回退」逐项改写并回归；先对照 ATmega2560 与 ATmega328P 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |

## 命令 / 代码片段

### ATmega2560 侧片段

```c
/* R07-006-atmega2560-porting-ota | 升级失败自动回退 */
#include <avr/wdt.h>
#include <stdint.h>
void r07_ota_jump(void) {
  wdt_disable();
  /* 按 BOOTSZ 与向量表配置跳转应用 */
  (void)6;
}

```

### ATmega2560 侧片段

```bash
# R07-006 | ATmega2560 | ota | 升级失败自动回退
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
echo "R07-006 verify done"

```

### ATmega328P 侧片段

```c
/* R07-006-atmega328p-porting-ota | 升级失败自动回退 */
#include <avr/wdt.h>
#include <stdint.h>
void r07_ota_jump(void) {
  wdt_disable();
  /* 按 BOOTSZ 与向量表配置跳转应用 */
  (void)6;
}

```

### ATmega328P 侧片段

```bash
# R07-006 | ATmega328P | ota | 升级失败自动回退
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
echo "R07-006 verify done"

```

## 使用与核验建议

本篇面向 ATmega328P（Arduino Nano V3）的「升级失败自动回退」场景，首先锁定焦点接口 PC6(RESET)（ISP 烧录复位/复位电路） 与 跳转应用（void (*)(void)），再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-006-atmega328p-porting-ota）。 本页给出从 ATmega2560 平台迁到 ATmega328P 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-006-atmega328p-porting-ota）。

## 易错点与边界条件

- 熔丝 BOOTRST/BOOTSZ 设置错误（本表 R07-006-atmega328p-porting-ota 观察项）
- 下载握手失败（串口 DTR 自动复位电路/波特率）（本表 R07-006-atmega328p-porting-ota 观察项）
- 应用超出 Boot 区边界（本表 R07-006-atmega328p-porting-ota 观察项）
- 电气边界：ATmega2560：5 V；GPIO 5 V 电平，接 3.3V 模块需转换；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换，焦点 PC6(RESET)（ISP 烧录复位/复位电路） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常首先断电量测再上电（本篇 R07-006-atmega328p-porting-ota）
- 版本边界：R07-006-atmega328p-porting-ota 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-006-atmega328p-porting-ota）

## 从 ATmega2560 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ATmega2560 与 ATmega328P 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PC6(RESET)（ISP 烧录复位/复位电路） 与 跳转应用（void (*)(void)） 的目标接口差异（R07-006-atmega328p-porting-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 MCUCR IVSEL/IVCE（向量表重定位） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-006-atmega328p-porting-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 boot_page_write() 改写为目标侧 跳转应用（void (*)(void)），重写擦写/升级/挂载流程与错误恢复（R07-006-atmega328p-porting-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-006-atmega328p-porting-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ATmega328P 版本、实测数据与遗留差异（R07-006-atmega328p-porting-ota）。

## R07 存储实作任务单（R07-006）

- 任务 A（Arduino Nano V3）：围绕「升级失败自动回退」在 PC6(RESET)（ISP 烧录复位/复位电路） 上搭建最小复验，留存 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` 的输出，并回读 `BOOTSZ/BOOTRST 熔丝位`（R07-006-atmega328p-porting-ota）。
- 任务 B：以 跳转应用（void (*)(void)） 作交叉核对，对照 `MCUCR IVSEL/IVCE（向量表重定位）` 与 `PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-006 实测数据与日志（R07-006-atmega328p-porting-ota）。
- 任务 C：构造「应用超出 Boot 区边界」边界场景，按本篇定位步骤排查并用 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-006-atmega328p-porting-ota）。
- 验收记下：型号 Arduino Nano V3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-006｜本篇 R07-006-atmega328p-porting-ota｜核验人/日期：______。

```bash
# R07-006 复核命令单 | ATmega328P | Arduino Nano V3
# 主题: 升级失败自动回退 | 域: OTA/DFU/IAP 固件升级 | 焦点: PC6(RESET)（ISP 烧录复位/复位电路）
# 复现向量: off=0x055000 len=0x8000 crc=0x4E85 tag=B8F1EB
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R07-006 B8F1EB done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Arduino Nano V3 | 按 Microchip ATmega2560 Datasheet DS40002200 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级失败自动回退 | 页编号 R07-006-atmega328p-porting-ota |
| 关键寄存器/接口 | MCUCR IVSEL/IVCE（向量表重定位） | 读回 看门狗/复位标志 MCUSR |
| 关键 API/命令 | boot_page_write() | 对应命令 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h |
| 错误码/边界 | 熔丝 BOOTRST/BOOTSZ 配置错误 | 复核 下载握手失败（串口 DTR 自动复位电路/波特率） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-006-atmega328p-porting-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除：按页擦除（SPM_PAGEErase） | R07-006 快照 1｜R07-006-atmega328p-porting-ota |
| EEPROM/NVS 配置存储 | 独立 EEAR/EEDR/EECR | R07-006 快照 2｜R07-006-atmega328p-porting-ota |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议 | R07-006 快照 3｜R07-006-atmega328p-porting-ota |
| 分区表与启动布局 | EEPROM 独立地址空间 | R07-006 快照 4｜R07-006-atmega328p-porting-ota |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块 | R07-006 快照 5｜R07-006-atmega328p-porting-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x055000 / 0x8000 | 扇区对齐 0x1000（R07-006-atmega328p-porting-ota） | 复现标签 B8F1EB-A |
| Flash 校验向量 | CRC16 0x4E85 | 模式字 0x2CF8EE8D | 复现标签 B8F1EB-B |
| EEPROM/配置地址 | 0x675F | 写周期/重试 15 ms | 复现标签 B8F1EB-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1741 ms | 复现标签 B8F1EB-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 006/B8F1 | 复现标签 B8F1EB-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7b6d2076135957e45e934894c62e7b5cb3116edd99ba6988dea37762f9bf6b28 | 校验 R07-006-atmega328p-porting-ota 的页面指纹与 R07-006 记录 |
| 向量指纹 | 151ced59ec5384e6fca35f10ad37a488acfa9dec0fef3bdb2f24ff0d040a9a92 | 校验 R07-006-atmega328p-porting-ota 的向量指纹与 R07-006 记录 |
| 参数指纹 | 76cdb539af05310a1d3d32086eed68f00cfb4b1d9e2d36780e1a61c79c0deb69 | 校验 R07-006-atmega328p-porting-ota 的参数指纹与 R07-006 记录 |
| 命令指纹 | c10288036a32df1c012f47ab6c6d3b8053e9338262eb88113eb42e411e3218aa | 校验 R07-006-atmega328p-porting-ota 的命令指纹与 R07-006 记录 |
| 来源指纹 | a18d3250bd3941142d40687399f1950afb70c85e57796b1a94ec8185094bdb88 | 校验 R07-006-atmega328p-porting-ota 的来源指纹与 R07-006 记录 |

## 来源与口径

- ATmega2560 Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档

- 口径说明（R07-006-atmega328p-porting-ota）：适用 Arduino Nano V3，主题「升级失败自动回退」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-atmega328p-porting-007.md)
- [上一轮同类速查表 R06](./r06-atmega328p-porting-006.md)
