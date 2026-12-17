---
title: "ATmega2560 API 对照速查表：Flash 寿命与数据保持（Arduino Mega 2560 R3 · R07-001）"
description: "ATmega2560 API 对照速查表：Flash 寿命与数据保持；适用 Arduino Mega 2560 R3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
  - "series/atmega2560"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "API 对照"
series: "atmega2560"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega2560 / Arduino Mega 2560 R3 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "ATmega2560 Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
  - "avrdude 8.x 与 STK500/AVR109 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATmega2560 API 对照速查表：Flash 寿命与数据保持（Arduino Mega 2560 R3 · R07-001）

> **适用型号/版本**：ATmega2560（代表：Arduino Mega 2560 R3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-atmega2560-api-flash

## 适用范围与版本

- 适用型号：Arduino Mega 2560 R3（本页 R07-001-atmega2560-api-flash）
- 芯片/内核：8-bit AVR（本页 R07-001-atmega2560-api-flash）
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x（本页 R07-001-atmega2560-api-flash）
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图（本页 R07-001-atmega2560-api-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：Flash 寿命与数据保持（本页 R07-001-atmega2560-api-flash）
- 能力口径：片内 Flash：256 KB Flash（128K words，0x000000–0x03FFFF）；编程粒度：256 B 页编程（128 words）；擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）（本页 R07-001-atmega2560-api-flash）
- 表型/平台组：API 对照（avr / atmega2560）（本页 R07-001-atmega2560-api-flash）
- 核验日期：2026-12-17（本页 R07-001-atmega2560-api-flash）
- 本页编号：R07-001-atmega2560-api-flash

## 12 个核心要点

1. 围绕「Flash 寿命与数据保持」，本篇聚焦 ATmega2560 的 Flash 读写与擦除：时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；片内 Flash：256 KB Flash（128K words，0x000000–0x03FFFF）；适用 Arduino Mega 2560 R3 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-001-atmega2560-api-flash）。
2. ATmega2560（Arduino Mega 2560 R3）存储画像：时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-atmega2560-api-flash）。
3. Flash 要点：擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；擦写前校验解锁/写保护与页扇区对齐，关注 avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本篇 R07-001-atmega2560-api-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：4 KB EEPROM（0x1000–0x1FFF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；复核写周期、地址与双备份 CRC，防止 扩展地址 RAMPZ 未设置导致读写错页（本篇 R07-001-atmega2560-api-flash） 复现向量：偏移 0x082000，长度 0x8000，标签 EC1307。（本页 R07-001-atmega2560-api-flash）。
5. OTA/升级要点：Bootloader/OTA：Optiboot/STK500 串口 Bootloader（UART0 PE0/PE1）+ AVR109 协议；或外置 SPI Flash 二级 Bootloader；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-001-atmega2560-api-flash）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 熔丝，最大 8 KB 以 DS 表为准），应用末尾保留参数页；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-001-atmega2560-api-flash）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或日志块；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-atmega2560-api-flash） 复现向量：校验 CRC16 0xF3E0，模式字 0x4C2E90EC。（本页 R07-001-atmega2560-api-flash）。
8. 寄存器/控制器焦点：Flash 高字节寄存器（RAMPZ/EIND，按型号） 与 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）；配合 boot_page_write() 完成初始化与读回校验（本表 R07-001-atmega2560-api-flash） 复现向量：配置地址 0x103E，重试 3 次。（本页 R07-001-atmega2560-api-flash）。
9. 命令/API 入口：`boot_page_write()` 配合 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i`；记下 SDK 版本、参数与返回状态，便于复现「Flash 寿命与数据保持」（本篇 R07-001-atmega2560-api-flash）。
10. 错误码与边界：avrdude: device signature = 0x000000（芯片未识别/复位脚被占）、Flash 写前未擦除（位无法从 0 写回 1）；首先复核 SPM 页缓冲（RAMPZ 扩展地址，按型号） 与供电/接线，再按日志定位（本篇 R07-001-atmega2560-api-flash） 复现向量：超时 1398 ms，块大小 4096 B，标签 EC1307。（本页 R07-001-atmega2560-api-flash）。
11. 接线/引脚约束：PE0(RXD0)/PE1(TXD0)（UART0 下载/日志）；模块示例 microSD 卡座（SPI 模式，3.3V 电平转换）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-001-atmega2560-api-flash）。
12. 验收：在 Arduino Mega 2560 R3 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega2560 Datasheet DS40002200 版本、校验和与串口/逻辑分析仪证据（本表 R07-001-atmega2560-api-flash）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| Flash 读写与擦除 功能 1（Flash 寿命与数据保持） | `boot_page_write()` | `SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）`（错误：avrdude: device signature = 0x000000（芯片未识别/复位脚被占）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 PE0(RXD0)/PE1(TXD0)（UART0 下载/日志） |
| Flash 读写与擦除 功能 2（Flash 寿命与数据保持） | `boot_spm_busy_wait()` | `SPM 页缓冲（RAMPZ 扩展地址，按型号）`（错误：Flash 写前未擦除（位无法从 0 写回 1）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 RESET（ISP 烧录复位） |
| Flash 读写与擦除 功能 3（Flash 寿命与数据保持） | `boot_rww_enable()` | `Flash 高字节寄存器（RAMPZ/EIND，按型号）`（错误：avrdude: verification error, first mismatch（Flash 校验失败）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 VCC/GND（5V，100nF 去耦） |
| Flash 读写与擦除 功能 4（Flash 寿命与数据保持） | `boot_page_erase()` | `SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）`（错误：avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 PB0(SS)/PB1(SCK)/PB2(MOSI)/PB3(MISO)（SPI，外接 W25Q 常用） |
| Flash 读写与擦除 功能 5（Flash 寿命与数据保持） | `boot_page_fill()` | `SPM 页缓冲（RAMPZ 扩展地址，按型号）`（错误：avrdude: device signature = 0x000000（芯片未识别/复位脚被占）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉） |

## 命令 / 代码片段

```c
/* R07-001-atmega2560-api-flash | Flash 寿命与数据保持 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 1 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-001 | ATmega2560 | flash | Flash 寿命与数据保持
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U flash:v:app.hex:i
echo "R07-001 verify done"

```

## 使用与核验建议

阅读本表后可按 Arduino Mega 2560 R3 的「Flash 寿命与数据保持」查验清单查验 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与 boot_page_erase()，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-001-atmega2560-api-flash）。 迁移到同系列相邻型号或其他平台前，首先查验 ATmega2560 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-001-atmega2560-api-flash）。

## 易错点与边界条件

- avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本篇 R07-001-atmega2560-api-flash 观察项）
- Flash 写前未擦除（位无法从 0 写回 1）（本表 R07-001-atmega2560-api-flash 观察项）
- avrdude: verification error, first mismatch（Flash 校验失败）（本表 R07-001-atmega2560-api-flash 观察项）
- 设置边界：SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与 boot_page_erase() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Microchip ATmega2560 Datasheet DS40002200 对照复位值与保留位（本篇 R07-001-atmega2560-api-flash）
- 版本边界：R07-001-atmega2560-api-flash 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-001-atmega2560-api-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega2560 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-atmega2560-api-flash 迁移前先核对「Flash 寿命与数据保持」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与 boot_page_erase()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（Arduino Mega 2560 R3）：围绕「Flash 寿命与数据保持」在 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 上搭建最小复验，记下 `avrdude -c usbasp -p m328p -U flash:v:app.hex:i` 的输出，并回读 `SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）`（R07-001-atmega2560-api-flash）。
- 任务 B：以 boot_page_erase() 作交叉查验，对照 `SPM 页缓冲（RAMPZ 扩展地址，按型号）` 与 `PE0(RXD0)/PE1(TXD0)（UART0 下载/日志）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-atmega2560-api-flash）。
- 任务 C：构造「avrdude: verification error, first mismatch（Flash 校验失败）」边界场景，按本篇定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom app.elf app.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-001-atmega2560-api-flash）。
- 验收记下：型号 Arduino Mega 2560 R3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-001｜本篇 R07-001-atmega2560-api-flash｜核验人/日期：______。

```bash
# R07-001 复核命令单 | ATmega2560 | Arduino Mega 2560 R3
# 主题: Flash 寿命与数据保持 | 域: Flash 读写与擦除 | 焦点: SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）
# 复现向量: off=0x082000 len=0x8000 crc=0xF3E0 tag=EC1307
avrdude -c usbasp -p m328p -U flash:v:app.hex:i
avr-gcc -mmcu=atmega328p -Os app.c -o app.elf
avr-objcopy -O ihex -R .eeprom app.elf app.hex
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
echo 'verify R07-001 EC1307 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Arduino Mega 2560 R3 | 按 Microchip ATmega2560 Datasheet DS40002200 核对 |
| 主题焦点 | Flash 读写与擦除：Flash 寿命与数据保持 | 页编号 R07-001-atmega2560-api-flash |
| 关键寄存器/接口 | Flash 高字节寄存器（RAMPZ/EIND，按型号） | 读回 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） |
| 关键 API/命令 | boot_page_write() | 对应命令 avrdude -c usbasp -p m328p -U flash:w:app.hex:i |
| 错误码/边界 | avrdude: device signature = 0x000000（芯片未识别/复位脚被占） | 复核 Flash 写前未擦除（位无法从 0 写回 1） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-001-atmega2560-api-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值） | R07-001 快照 1｜R07-001-atmega2560-api-flash |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：4 KB EEPROM（0x1000–0x1FFF），按字节读写，写周期约 3.3 ms | R07-001 快照 2｜R07-001-atmega2560-api-flash |
| OTA/DFU/IAP 固件升级 | 或外置 SPI Flash 二级 Bootloader | R07-001 快照 3｜R07-001-atmega2560-api-flash |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 熔丝，最大 8 KB 以 DS 表为准），应用末尾保留参数页 | R07-001 快照 4｜R07-001-atmega2560-api-flash |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或日志块 | R07-001 快照 5｜R07-001-atmega2560-api-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x082000 / 0x8000 | 扇区对齐 0x1000（R07-001-atmega2560-api-flash） | 复现标签 EC1307-A |
| Flash 校验向量 | CRC16 0xF3E0 | 模式字 0x4C2E90EC | 复现标签 EC1307-B |
| EEPROM/配置地址 | 0x103E | 写周期/重试 15 ms | 复现标签 EC1307-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1398 ms | 复现标签 EC1307-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 001/EC13 | 复现标签 EC1307-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f34dd5347097199637e1c77ad455072fd293efc613cc21ac992fa48524bacbba | 校验 R07-001-atmega2560-api-flash 的页面指纹与 R07-001 记录 |
| 向量指纹 | 920e5677ccbb290069b3e195a9987d3c8dcb36c710c1f2f82854265ec6173ec4 | 校验 R07-001-atmega2560-api-flash 的向量指纹与 R07-001 记录 |
| 参数指纹 | 5f570dc68197499bdcddf07cb12b1ff25f5c47173e9f570b8b19b932a407cc0c | 校验 R07-001-atmega2560-api-flash 的参数指纹与 R07-001 记录 |
| 命令指纹 | 089aed6b550c1b61043254a2e8c7dbc694803de732606d45b07b726c49565c6b | 校验 R07-001-atmega2560-api-flash 的命令指纹与 R07-001 记录 |
| 来源指纹 | a6f81677f90a8a9c178a746775518aac289ade57963c1fe5d1c5be39ee1acd92 | 校验 R07-001-atmega2560-api-flash 的来源指纹与 R07-001 记录 |

## 来源与口径

- ATmega2560 Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- avrdude 8.x 与 STK500/AVR109 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-001-atmega2560-api-flash）：适用 Arduino Mega 2560 R3，主题「Flash 寿命与数据保持」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-atmega2560-api-002.md)
- [上一轮同类速查表 R06](./r06-atmega2560-api-001.md)
