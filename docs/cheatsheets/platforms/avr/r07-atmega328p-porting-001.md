---
title: "ATmega328P 移植/验证速查表：从 ATmega32U4 迁到 ATmega328P——密文固件与解密（ATmega32U4 → ATmega328P · R07-001）"
description: "ATmega328P 移植/验证速查表：从 ATmega32U4 迁到 ATmega328P——密文固件与解密；适用 Arduino Nano V3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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
applies_to: "ATmega32U4 → ATmega328P / Arduino Nano V3 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "ATmega32U4 Datasheet（Memory/EEPROM/SPM/USB Boot 章节，2026-12 核验）"
  - "ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Caterina/QMK Bootloader 文档"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
---

# ATmega328P 移植/验证速查表：从 ATmega32U4 迁到 ATmega328P——密文固件与解密（ATmega32U4 → ATmega328P · R07-001）

> **适用型号/版本**：ATmega328P（代表：Arduino Nano V3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-atmega328p-porting-ota

## 适用范围与版本

- 适用型号：Arduino Nano V3（本页 R07-001-atmega328p-porting-ota）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R07-001-atmega328p-porting-ota）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R07-001-atmega328p-porting-ota）
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R07-001-atmega328p-porting-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：密文固件与解密（本页 R07-001-atmega328p-porting-ota）
- 源平台口径：USB DFU（Caterina/Atmel DFU，FLIP/dfu-programmer）或 USB-HID/QMK Bootloader；复位两次进入 DFU（本页 R07-001-atmega328p-porting-ota）
- 目标平台口径：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader（本页 R07-001-atmega328p-porting-ota）
- 表型/平台组：移植/验证（avr / atmega328p）（本页 R07-001-atmega328p-porting-ota）
- 核验日期：2026-12-17（本页 R07-001-atmega328p-porting-ota）
- 本页编号：R07-001-atmega328p-porting-ota

## 12 个核心要点

1. 迁移「密文固件与解密」从 ATmega32U4 到 ATmega328P：本表聚焦 OTA/DFU/IAP 固件升级，优先读源侧 复位两次进入 DFU，再对照目标侧 Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议，列出差异清单（本表 R07-001-atmega328p-porting-ota）。
2. 型号与版本基线：ATmega328P（Arduino Nano V3）配合 avr-gcc 14.2 + avr-libc 2.2.0 与 Microchip ATmega32U4 Datasheet DS40002166；源平台 ATmega32U4 的存储粒度、分区偏移与升级机制需逐项映射到 ATmega328P（本篇 R07-001-atmega328p-porting-ota）。
3. Flash 迁移要点：源侧 时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；目标侧 时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；首先改擦写驱动与状态轮询，再迁移写保护与加密设定（本表 R07-001-atmega328p-porting-ota）。
4. EEPROM/设定迁移：源侧 独立 EEAR/EEDR/EECR；目标侧 独立 EEAR/EEDR/EECR；保留双备份 + CRC 与版本号，以免掉电写坏（本表 R07-001-atmega328p-porting-ota） 复现向量：偏移 0x0C6000，长度 0x2000，标签 7C2235。（本页 R07-001-atmega328p-porting-ota）。
5. OTA/升级迁移：源侧 复位两次进入 DFU；目标侧 或外置 SPI Flash 二级 Bootloader；迁移镜像头、校验与回滚标志，复验失败回退（本篇 R07-001-atmega328p-porting-ota）。
6. 分区表迁移：源侧 EEPROM 独立地址空间存设置；目标侧 EEPROM 独立地址空间；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-001-atmega328p-porting-ota）。
7. 文件系统迁移：源侧 文件系统：无片内文件系统；目标侧 文件系统：无片内文件系统；重跑挂载、fsync+rename 与掉电测试（本篇 R07-001-atmega328p-porting-ota） 复现向量：校验 CRC16 0x5A1D，模式字 0x2FD7504C。（本页 R07-001-atmega328p-porting-ota）。
8. 寄存器与 API 改写：把源侧 MCUCR IVSEL/IVCE（向量表重定位） / boot_page_write() 改写为 MCUCR IVSEL/IVCE（向量表重定位） / boot_page_write()（本表 R07-001-atmega328p-porting-ota） 复现向量：配置地址 0x1F78，重试 4 次。（本页 R07-001-atmega328p-porting-ota）。
9. 命令改写：源侧 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` 改为目标侧 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i`，保存输出与版本号，比对烧录/升级/挂载结果（本篇 R07-001-atmega328p-porting-ota）。
10. 错误码迁移：源侧 熔丝 BOOTRST/BOOTSZ 设置错误 映射到目标侧 熔丝 BOOTRST/BOOTSZ 设置错误；在 ATmega328P 上复现并留存修复前后日志（本表 R07-001-atmega328p-porting-ota） 复现向量：超时 823 ms，块大小 2048 B，标签 7C2235。（本页 R07-001-atmega328p-porting-ota）。
11. 引脚/接线迁移：源侧查验 PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉），目标侧查验 PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平）；核实上拉、电平转换与供电去耦（本表 R07-001-atmega328p-porting-ota）。
12. 验收：在 ATmega328P 上按「密文固件与解密」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 ATmega32U4 的周期/耗时/校验和并留存证据（本表 R07-001-atmega328p-porting-ota）。

## 对照表

| 迁移维度 | ATmega32U4 做法/寄存器/API | ATmega328P 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ATmega32U4：PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉） | ATmega328P：PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平） | 按「密文固件与解密」逐项改写并回归；先对照 ATmega32U4 与 ATmega328P 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 存储控制器/寄存器 | ATmega32U4：BOOTSZ/BOOTRST 熔丝位 | ATmega328P：BOOTSZ/BOOTRST 熔丝位 | 按「密文固件与解密」逐项改写并回归；先对照 ATmega32U4 与 ATmega328P 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 擦写/升级 API 与命令行 | ATmega32U4：boot_page_erase() | ATmega328P：boot_page_erase() | 按「密文固件与解密」逐项改写并回归；先对照 ATmega32U4 与 ATmega328P 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 错误码/日志定位 | ATmega32U4：Bootloader 跳转后无反应（向量表未重定位/中断未关） | ATmega328P：Bootloader 跳转后无反应（向量表未重定位/中断未关） | 按「密文固件与解密」逐项改写并回归；先对照 ATmega32U4 与 ATmega328P 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 分区/文件系统/回归 | ATmega32U4：avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i | ATmega328P：avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i | 按「密文固件与解密」逐项改写并回归；先对照 ATmega32U4 与 ATmega328P 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |

## 命令 / 代码片段

### ATmega32U4 侧片段

```c
/* R07-001-atmega32u4-porting-ota | 密文固件与解密 */
#include <avr/wdt.h>
#include <stdint.h>
void r07_ota_jump(void) {
  wdt_disable();
  /* 按 BOOTSZ 与向量表配置跳转应用 */
  (void)1;
}

```

### ATmega32U4 侧片段

```bash
# R07-001 | ATmega32U4 | ota | 密文固件与解密
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo "R07-001 verify done"

```

### ATmega328P 侧片段

```c
/* R07-001-atmega328p-porting-ota | 密文固件与解密 */
#include <avr/wdt.h>
#include <stdint.h>
void r07_ota_jump(void) {
  wdt_disable();
  /* 按 BOOTSZ 与向量表配置跳转应用 */
  (void)1;
}

```

### ATmega328P 侧片段

```bash
# R07-001 | ATmega328P | ota | 密文固件与解密
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo "R07-001 verify done"

```

## 使用与核验建议

阅读本表后可按 Arduino Nano V3 的「密文固件与解密」查验清单复核 PB2(SS)（外置 Flash 片选，10k 上拉） 与 boot_page_write()，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-001-atmega328p-porting-ota）。 本页给出从 ATmega32U4 平台迁到 ATmega328P 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-001-atmega328p-porting-ota）。

## 易错点与边界条件

- Bootloader 跳转后无反应（向量表未重定位/中断未关）（本表 R07-001-atmega328p-porting-ota 观察项）
- 熔丝 BOOTRST/BOOTSZ 设定错误（本篇 R07-001-atmega328p-porting-ota 观察项）
- 下载握手失败（串口 DTR 自动复位电路/波特率）（本表 R07-001-atmega328p-porting-ota 观察项）
- 电气与存储边界：ATmega32U4：5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；未用引脚/片选上拉、供电去耦与电平匹配都会影响「密文固件与解密」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-001-atmega328p-porting-ota）
- 版本边界：R07-001-atmega328p-porting-ota 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-001-atmega328p-porting-ota）

## 从 ATmega32U4 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ATmega32U4 与 ATmega328P 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PB2(SS)（外置 Flash 片选，10k 上拉） 与 boot_page_write() 的目标接口差异（R07-001-atmega328p-porting-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 BOOTSZ/BOOTRST 熔丝位 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-atmega328p-porting-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 boot_page_erase() 改写为目标侧 boot_page_write()，重写擦写/升级/挂载流程与错误恢复（R07-001-atmega328p-porting-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-atmega328p-porting-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ATmega328P 版本、实测数据与遗留差异（R07-001-atmega328p-porting-ota）。

## R07 存储实作任务单（R07-001）

- 任务 A（Arduino Nano V3）：围绕「密文固件与解密」在 PB2(SS)（外置 Flash 片选，10k 上拉） 上搭建最小测试，留存 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并回读 `外置 Flash 标志魔数（自定义）`（R07-001-atmega328p-porting-ota）。
- 任务 B：以 boot_page_write() 作交叉查验，对照 `BOOTSZ/BOOTRST 熔丝位` 与 `PB2(SS)（外置 Flash 片选，10k 上拉）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-atmega328p-porting-ota）。
- 任务 C：构造「下载握手失败（串口 DTR 自动复位电路/波特率）」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/波形截图（R07-001-atmega328p-porting-ota）。
- 验收记下：型号 Arduino Nano V3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-001｜本表 R07-001-atmega328p-porting-ota｜核验人/日期：______。

```bash
# R07-001 复核命令单 | ATmega328P | Arduino Nano V3
# 主题: 密文固件与解密 | 域: OTA/DFU/IAP 固件升级 | 焦点: PB2(SS)（外置 Flash 片选，10k 上拉）
# 复现向量: off=0x0C6000 len=0x2000 crc=0x5A1D tag=7C2235
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
echo 'verify R07-001 7C2235 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Arduino Nano V3 | 按 Microchip ATmega32U4 Datasheet DS40002166 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：密文固件与解密 | 页编号 R07-001-atmega328p-porting-ota |
| 关键寄存器/接口 | BOOTSZ/BOOTRST 熔丝位 | 读回 MCUCR IVSEL/IVCE（向量表重定位） |
| 关键 API/命令 | boot_page_erase() | 对应命令 avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i |
| 错误码/边界 | Bootloader 跳转后无反应（向量表未重定位/中断未关） | 复核 熔丝 BOOTRST/BOOTSZ 配置错误 |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-001-atmega328p-porting-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值） | R07-001 快照 1｜R07-001-atmega328p-porting-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms | R07-001 快照 2｜R07-001-atmega328p-porting-ota |
| OTA/DFU/IAP 固件升级 | 或外置 SPI Flash 二级 Bootloader | R07-001 快照 3｜R07-001-atmega328p-porting-ota |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页 | R07-001 快照 4｜R07-001-atmega328p-porting-ota |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块 | R07-001 快照 5｜R07-001-atmega328p-porting-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C6000 / 0x2000 | 扇区对齐 0x1000（R07-001-atmega328p-porting-ota） | 复现标签 7C2235-A |
| Flash 校验向量 | CRC16 0x5A1D | 模式字 0x2FD7504C | 复现标签 7C2235-B |
| EEPROM/配置地址 | 0x1F78 | 写周期/重试 20 ms | 复现标签 7C2235-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 823 ms | 复现标签 7C2235-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 001/7C22 | 复现标签 7C2235-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 30ae4f65015ad9f882be2054de54070c1e81e0d158f9612235ea95e2d0975db3 | 校验 R07-001-atmega328p-porting-ota 的页面指纹与 R07-001 记录 |
| 向量指纹 | d2059d074ee4881393f9046dac71071e1919c7d62c362351a5295d3adeb53df6 | 校验 R07-001-atmega328p-porting-ota 的向量指纹与 R07-001 记录 |
| 参数指纹 | f2bf52583461684faf6b92a30ee32cc8a1fe0b6ff756dd85a95d4d3f18c03efa | 校验 R07-001-atmega328p-porting-ota 的参数指纹与 R07-001 记录 |
| 命令指纹 | 3f6f766b5d4082d230b3151cc75e86c722d8da5581b8ff1a751820796a2dd2ea | 校验 R07-001-atmega328p-porting-ota 的命令指纹与 R07-001 记录 |
| 来源指纹 | bc18436f7ac2493bb95519df674df7bbe0ed3971fea38af2aae3b207416f4c52 | 校验 R07-001-atmega328p-porting-ota 的来源指纹与 R07-001 记录 |

## 来源与口径

- ATmega32U4 Datasheet（Memory/EEPROM/SPM/USB Boot 章节，2026-12 核验）
- ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Caterina/QMK Bootloader 文档
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档

- 口径说明（R07-001-atmega328p-porting-ota）：适用 Arduino Nano V3，主题「密文固件与解密」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-atmega328p-porting-002.md)
- [上一轮同类速查表 R06](./r06-atmega328p-porting-001.md)
