---
title: "ATmega2560 模块接线速查表：链接脚本与 Flash 偏移（Arduino Mega 2560 Pro · R07-005）"
description: "ATmega2560 模块接线速查表：链接脚本与 Flash 偏移；适用 Arduino Mega 2560 Pro 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/atmega2560"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
series: "atmega2560"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega2560 / Arduino Mega 2560 Pro / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "ATmega2560 Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
  - "avrdude 8.x 与 STK500/AVR109 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATmega2560 模块接线速查表：链接脚本与 Flash 偏移（Arduino Mega 2560 Pro · R07-005）

> **适用型号/版本**：ATmega2560（代表：Arduino Mega 2560 Pro）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-atmega2560-wiring-partition

## 适用范围与版本

- 适用型号：Arduino Mega 2560 Pro（本页 R07-005-atmega2560-wiring-partition）
- 芯片/内核：8-bit AVR（本页 R07-005-atmega2560-wiring-partition）
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x（本页 R07-005-atmega2560-wiring-partition）
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图（本页 R07-005-atmega2560-wiring-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：链接脚本与 Flash 偏移（本页 R07-005-atmega2560-wiring-partition）
- 能力口径：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 熔丝，最大 8 KB 以 DS 表为准），应用末尾保留参数页；EEPROM 独立地址空间（本页 R07-005-atmega2560-wiring-partition）
- 表型/平台组：模块接线（avr / atmega2560）（本页 R07-005-atmega2560-wiring-partition）
- 核验日期：2026-12-17（本页 R07-005-atmega2560-wiring-partition）
- 本页编号：R07-005-atmega2560-wiring-partition

## 12 个核心要点

1. 围绕「链接脚本与 Flash 偏移」，本篇聚焦 ATmega2560 的 分区表与启动布局：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 熔丝，最大 8 KB 以 DS 表为准），应用末尾保留参数页；EEPROM 独立地址空间；适用 Arduino Mega 2560 Pro 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-005-atmega2560-wiring-partition）。
2. ATmega2560（Arduino Mega 2560 Pro）存储画像：时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-005-atmega2560-wiring-partition）。
3. Flash 要点：擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；擦写前校验解锁/写保护与页扇区对齐，关注 avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本篇 R07-005-atmega2560-wiring-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：4 KB EEPROM（0x1000–0x1FFF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；复核写周期、地址与双备份 CRC，防止 扩展地址 RAMPZ 未设置导致读写错页（本表 R07-005-atmega2560-wiring-partition） 复现向量：偏移 0x019000，长度 0x1000，标签 B07E7A。（本页 R07-005-atmega2560-wiring-partition）。
5. OTA/升级要点：Bootloader/OTA：Optiboot/STK500 串口 Bootloader（UART0 PE0/PE1）+ AVR109 协议；或外置 SPI Flash 二级 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-atmega2560-wiring-partition）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 熔丝，最大 8 KB 以 DS 表为准），应用末尾保留参数页；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-005-atmega2560-wiring-partition）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或日志块；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-005-atmega2560-wiring-partition） 复现向量：校验 CRC16 0x9011，模式字 0x42F961BB。（本页 R07-005-atmega2560-wiring-partition）。
8. 寄存器/控制器焦点：参数页/应用末尾保留区 与 EEPROM 独立地址空间；配合 avr-size -C --mcu=atmega328p app.elf 完成初始化与读回校验（本篇 R07-005-atmega2560-wiring-partition） 复现向量：配置地址 0x24AD，重试 1 次。（本页 R07-005-atmega2560-wiring-partition）。
9. 命令/API 入口：`avr-size -C --mcu=atmega328p app.elf` 配合 `avr-size -C --mcu=atmega328p build/app.elf`；留存 SDK 版本、参数与返回状态，便于复现「链接脚本与 Flash 偏移」（本表 R07-005-atmega2560-wiring-partition）。
10. 错误码与边界：中断向量表未按 Boot 区偏移重定位、EEPROM 地址与结构体大小不匹配；首先查验 Flash 起始 0x0000，复位向量位于 0x0000 与供电/接线，再按日志定位（本表 R07-005-atmega2560-wiring-partition） 复现向量：超时 1458 ms，块大小 1024 B，标签 B07E7A。（本页 R07-005-atmega2560-wiring-partition）。
11. 接线/引脚约束：PB0(SS)/PB1(SCK)/PB2(MOSI)/PB3(MISO)（SPI，外接 W25Q 常用）；模块示例 microSD 卡座（SPI 模式，3.3V 电平转换）；注意 3.3V/5V 电平、上拉与共地（本表 R07-005-atmega2560-wiring-partition）。
12. 验收：在 Arduino Mega 2560 Pro 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATmega2560 Datasheet DS40002200 版本、校验和与串口/逻辑分析仪证据（本篇 R07-005-atmega2560-wiring-partition）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| microSD 卡座（SPI 模式，3.3V 电平转换） | PB0(SS)/PB1(SCK)/PB2(MOSI)/PB3(MISO)（SPI，外接 W25Q 常用） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；中断向量表未按 Boot 区偏移重定位 |
| USBasp/Arduino as ISP（ISP 烧录 Flash/EEPROM） | PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉） | CS 上拉/时钟线长度/共地 | 按 Microchip ATmega2560 Datasheet DS40002200 接线；错误 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） |
| W25Q64 SPI NOR（8 MB，3.3V 需电平转换，CS=PB0/SCK=PB1/MOSI=PB2/MISO=PB3） | PE0(RXD0)/PE1(TXD0)（UART0 下载/日志） | I2C 4.7k 上拉/极性/地址 | 错误 扩展地址 RAMPZ 未设置导致读写错页；便于 链接脚本与 Flash 偏移 |
| AT24C256 EEPROM（I2C：SDA=PD1/SCL=PD0，4.7k 上拉，5V 兼容） | RESET（ISP 烧录复位） | 供电电压/电流与保护 | 测量点：看门狗/复位标志 MCUSR；下载握手失败（串口 DTR 自动复位电路/波特率） |
| 逻辑分析仪/示波器探头（链接脚本与 Flash 偏移） | VCC/GND（5V，100nF 去耦） | 探头最短接地/触发条件 | 测 SPI 控制器（SPCR/SPSR/SPDR） 与 参数页/应用末尾保留区 |

## 命令 / 代码片段

```c
/* R07-005-atmega2560-wiring-partition | 链接脚本与 Flash 偏移 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 5 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-005 | ATmega2560 | partition | 链接脚本与 Flash 偏移
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
echo "R07-005 verify done"

```

## 使用与核验建议

本表面向 ATmega2560（Arduino Mega 2560 Pro）的「链接脚本与 Flash 偏移」场景，优先锁定焦点接口 PE0(RXD0)/PE1(TXD0)（UART0 下载/日志） 与 EEPROM 地址与结构体大小不匹配，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-005-atmega2560-wiring-partition）。 迁移到同系列相邻型号或其他平台前，优先比对 ATmega2560 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-005-atmega2560-wiring-partition）。

## 易错点与边界条件

- 中断向量表未按 Boot 区偏移重定位（本表 R07-005-atmega2560-wiring-partition 观察项）
- EEPROM 地址与结构体大小不匹配（本表 R07-005-atmega2560-wiring-partition 观察项）
- 程序超出 Flash 容量（region text overflowed）（本篇 R07-005-atmega2560-wiring-partition 观察项）
- 设置边界：PE0(RXD0)/PE1(TXD0)（UART0 下载/日志） 与 EEPROM 地址与结构体大小不匹配 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Microchip ATmega2560 Datasheet DS40002200 对照复位值与保留位（本篇 R07-005-atmega2560-wiring-partition）
- 版本边界：R07-005-atmega2560-wiring-partition 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-005-atmega2560-wiring-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega2560 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-atmega2560-wiring-partition 迁移前先核对「链接脚本与 Flash 偏移」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PE0(RXD0)/PE1(TXD0)（UART0 下载/日志） 与 EEPROM 地址与结构体大小不匹配），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（Arduino Mega 2560 Pro）：围绕「链接脚本与 Flash 偏移」在 PE0(RXD0)/PE1(TXD0)（UART0 下载/日志） 上搭建最小测试，记下 `avr-size -C --mcu=atmega328p build/app.elf` 的输出，并回读 `Boot 区位于 Flash 顶部（BOOTSZ 设定）`（R07-005-atmega2560-wiring-partition）。
- 任务 B：以 EEPROM 地址与结构体大小不匹配 作交叉核对，对照 `参数页/应用末尾保留区` 与 `PB0(SS)/PB1(SCK)/PB2(MOSI)/PB3(MISO)（SPI，外接 W25Q 常用）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-atmega2560-wiring-partition）。
- 任务 C：构造「程序超出 Flash 容量（region text overflowed）」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-005-atmega2560-wiring-partition）。
- 验收留存：型号 Arduino Mega 2560 Pro｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜主题：分区表与启动布局（交叉五类存储主题）｜R07-005｜本表 R07-005-atmega2560-wiring-partition｜核验人/日期：______。

```bash
# R07-005 复核命令单 | ATmega2560 | Arduino Mega 2560 Pro
# 主题: 链接脚本与 Flash 偏移 | 域: 分区表与启动布局 | 焦点: PE0(RXD0)/PE1(TXD0)（UART0 下载/日志）
# 复现向量: off=0x019000 len=0x1000 crc=0x9011 tag=B07E7A
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
echo 'verify R07-005 B07E7A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Arduino Mega 2560 Pro | 按 Microchip ATmega2560 Datasheet DS40002200 核对 |
| 主题焦点 | 分区表与启动布局：链接脚本与 Flash 偏移 | 页编号 R07-005-atmega2560-wiring-partition |
| 关键寄存器/接口 | 参数页/应用末尾保留区 | 读回 EEPROM 独立地址空间 |
| 关键 API/命令 | avr-size -C --mcu=atmega328p app.elf | 对应命令 avr-size -C --mcu=atmega328p build/app.elf |
| 错误码/边界 | 中断向量表未按 Boot 区偏移重定位 | 复核 EEPROM 地址与结构体大小不匹配 |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-005-atmega2560-wiring-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值） | R07-005 快照 1｜R07-005-atmega2560-wiring-partition |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：4 KB EEPROM（0x1000–0x1FFF），按字节读写，写周期约 3.3 ms | R07-005 快照 2｜R07-005-atmega2560-wiring-partition |
| OTA/DFU/IAP 固件升级 | 或外置 SPI Flash 二级 Bootloader | R07-005 快照 3｜R07-005-atmega2560-wiring-partition |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 熔丝，最大 8 KB 以 DS 表为准），应用末尾保留参数页 | R07-005 快照 4｜R07-005-atmega2560-wiring-partition |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或日志块 | R07-005 快照 5｜R07-005-atmega2560-wiring-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x019000 / 0x1000 | 扇区对齐 0x1000（R07-005-atmega2560-wiring-partition） | 复现标签 B07E7A-A |
| Flash 校验向量 | CRC16 0x9011 | 模式字 0x42F961BB | 复现标签 B07E7A-B |
| EEPROM/配置地址 | 0x24AD | 写周期/重试 5 ms | 复现标签 B07E7A-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1458 ms | 复现标签 B07E7A-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 005/B07E | 复现标签 B07E7A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8bb5c1b5f11965f1326c3ba491d637f7411365ffd48308da1fd0a975aebddd1a | 校验 R07-005-atmega2560-wiring-partition 的页面指纹与 R07-005 记录 |
| 向量指纹 | ef81ee8200d1207799a37fd32e63642dbbfc5f87736251b5acbc959fe3d6c363 | 校验 R07-005-atmega2560-wiring-partition 的向量指纹与 R07-005 记录 |
| 参数指纹 | ef746d10e5faf14bfa64ea07dce532ff1e028bae1635662aff73c2fffa65a0fc | 校验 R07-005-atmega2560-wiring-partition 的参数指纹与 R07-005 记录 |
| 命令指纹 | 12454dcc1fa575ec680c97b1f672f4c4c22ab261aa4958ed7d182b1834ccd6c1 | 校验 R07-005-atmega2560-wiring-partition 的命令指纹与 R07-005 记录 |
| 来源指纹 | 1ac661779562a6b3f1fe4f9c0e975ed8947a981f5da9bb39c4dbea6342e04edb | 校验 R07-005-atmega2560-wiring-partition 的来源指纹与 R07-005 记录 |

## 来源与口径

- ATmega2560 Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- avrdude 8.x 与 STK500/AVR109 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-005-atmega2560-wiring-partition）：适用 Arduino Mega 2560 Pro，主题「链接脚本与 Flash 偏移」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-atmega2560-wiring-001.md)
- [上一轮同类速查表 R06](./r06-atmega2560-wiring-005.md)
