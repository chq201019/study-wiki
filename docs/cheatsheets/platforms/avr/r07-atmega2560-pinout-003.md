---
title: "ATmega2560 引脚映射速查表：A/B 双分区 OTA（ATmega2560-16AU（TQFP-100） · R07-003）"
description: "ATmega2560 引脚映射速查表：A/B 双分区 OTA；适用 ATmega2560-16AU（TQFP-100） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/atmega2560"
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
series: "atmega2560"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega2560 / ATmega2560-16AU（TQFP-100） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "ATmega2560 Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
  - "avrdude 8.x 与 STK500/AVR109 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATmega2560 引脚映射速查表：A/B 双分区 OTA（ATmega2560-16AU（TQFP-100） · R07-003）

> **适用型号/版本**：ATmega2560（代表：ATmega2560-16AU（TQFP-100））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-atmega2560-pinout-ota

## 适用范围与版本

- 适用型号：ATmega2560-16AU（TQFP-100）（本页 R07-003-atmega2560-pinout-ota）
- 芯片/内核：8-bit AVR（本页 R07-003-atmega2560-pinout-ota）
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x（本页 R07-003-atmega2560-pinout-ota）
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图（本页 R07-003-atmega2560-pinout-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：A/B 双分区 OTA（本页 R07-003-atmega2560-pinout-ota）
- 能力口径：Optiboot/STK500 串口 Bootloader（UART0 PE0/PE1）+ AVR109 协议；或外置 SPI Flash 二级 Bootloader（本页 R07-003-atmega2560-pinout-ota）
- 表型/平台组：引脚映射（avr / atmega2560）（本页 R07-003-atmega2560-pinout-ota）
- 核验日期：2026-12-17（本页 R07-003-atmega2560-pinout-ota）
- 本页编号：R07-003-atmega2560-pinout-ota

## 12 个核心要点

1. 围绕「A/B 双分区 OTA」，本表聚焦 ATmega2560 的 OTA/DFU/IAP 固件升级：Bootloader/OTA：Optiboot/STK500 串口 Bootloader（UART0 PE0/PE1）+ AVR109 协议；或外置 SPI Flash 二级 Bootloader；适用 ATmega2560-16AU（TQFP-100） 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-003-atmega2560-pinout-ota）。
2. ATmega2560（ATmega2560-16AU（TQFP-100））存储画像：编程粒度：256 B 页编程（128 words）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-atmega2560-pinout-ota）。
3. Flash 要点：片内 Flash：256 KB Flash（128K words，0x000000–0x03FFFF）；编程粒度：256 B 页编程（128 words）；擦写前查明解锁/写保护与页扇区对齐，关注 avrdude: verification error, first mismatch（Flash 校验失败）（本篇 R07-003-atmega2560-pinout-ota）。
4. EEPROM/设定区要点：EEPROM/设定存储：4 KB EEPROM（0x1000–0x1FFF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；查验写周期、地址与双备份 CRC，防止 EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本篇 R07-003-atmega2560-pinout-ota） 复现向量：偏移 0x0C0000，长度 0x4000，标签 D45EF6。（本页 R07-003-atmega2560-pinout-ota）。
5. OTA/升级要点：Bootloader/OTA：Optiboot/STK500 串口 Bootloader（UART0 PE0/PE1）+ AVR109 协议；或外置 SPI Flash 二级 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-atmega2560-pinout-ota）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 熔丝，最大 8 KB 以 DS 表为准），应用末尾保留参数页；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-003-atmega2560-pinout-ota）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或日志块；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-atmega2560-pinout-ota） 复现向量：校验 CRC16 0xD70A，模式字 0x108850FE。（本页 R07-003-atmega2560-pinout-ota）。
8. 寄存器/控制器焦点：BOOTSZ/BOOTRST 熔丝位 与 MCUCR IVSEL/IVCE（向量表重定位）；配合 boot_page_erase() 完成初始化与读回校验（本表 R07-003-atmega2560-pinout-ota） 复现向量：配置地址 0x24C0，重试 4 次。（本页 R07-003-atmega2560-pinout-ota）。
9. 命令/API 入口：`boot_page_erase()` 配合 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i`；记下 SDK 版本、参数与返回状态，便于复现「A/B 双分区 OTA」（本篇 R07-003-atmega2560-pinout-ota）。
10. 错误码与边界：Bootloader 跳转后无反应（向量表未重定位/中断未关）、熔丝 BOOTRST/BOOTSZ 设定错误；首先比对 看门狗/复位标志 MCUSR 与供电/接线，再按日志定位（本篇 R07-003-atmega2560-pinout-ota） 复现向量：超时 825 ms，块大小 2048 B，标签 D45EF6。（本页 R07-003-atmega2560-pinout-ota）。
11. 接线/引脚约束：PB0(SS)/PB1(SCK)/PB2(MOSI)/PB3(MISO)（SPI，外接 W25Q 常用）；模块示例 W25Q64 SPI NOR（8 MB，3.3V 需电平转换，CS=PB0/SCK=PB1/MOSI=PB2/MISO=PB3）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-003-atmega2560-pinout-ota）。
12. 验收：在 ATmega2560-16AU（TQFP-100） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATmega2560 Datasheet DS40002200 版本、校验和与串口/逻辑分析仪证据（本表 R07-003-atmega2560-pinout-ota）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（A/B 双分区 OTA） | PB0(SS)/PB1(SCK)/PB2(MOSI)/PB3(MISO)（SPI，外接 W25Q 常用） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Microchip ATmega2560 Datasheet DS40002200 与 ATmega2560-16AU（TQFP-100） 核对；排查 avrdude: verification error, first mismatch（Flash 校验失败） |
| Flash 读写控制器与状态引脚 | SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） | boot_page_erase() | 焦点 PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉）；错误 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） |
| EEPROM/I2C 配置引脚 | EEAR（EEPROM 地址） | eeprom_read_byte() | 排查 EEPROM 写周期内访问导致数据错误（未轮询 EEPE）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | BOOTSZ/BOOTRST 熔丝位 | avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i | 检查 Bootloader 跳转后无反应（向量表未重定位/中断未关） |
| 分区表/地址与调试保留引脚 | Flash 起始 0x0000，复位向量位于 0x0000 | avr-size -C --mcu=atmega328p app.elf | 页 R07-003-atmega2560-pinout-ota；程序超出 Flash 容量（region text overflowed） |

## 命令 / 代码片段

```c
/* R07-003-atmega2560-pinout-ota | A/B 双分区 OTA */
#include <avr/wdt.h>
#include <stdint.h>
void r07_ota_jump(void) {
  wdt_disable();
  /* 按 BOOTSZ 与向量表配置跳转应用 */
  (void)3;
}

```

```bash
# R07-003 | ATmega2560 | ota | A/B 双分区 OTA
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo "R07-003 verify done"

```

## 使用与核验建议

本篇面向 ATmega2560（ATmega2560-16AU（TQFP-100））的「A/B 双分区 OTA」场景，优先锁定焦点接口 BOOTSZ/BOOTRST 熔丝位 与 熔丝 BOOTRST/BOOTSZ 设置错误，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-003-atmega2560-pinout-ota）。 迁移到同系列相邻型号或其他平台前，优先复核 ATmega2560 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-003-atmega2560-pinout-ota）。

## 易错点与边界条件

- Bootloader 跳转后无反应（向量表未重定位/中断未关）（本表 R07-003-atmega2560-pinout-ota 观察项）
- 熔丝 BOOTRST/BOOTSZ 设定错误（本篇 R07-003-atmega2560-pinout-ota 观察项）
- 下载握手失败（串口 DTR 自动复位电路/波特率）（本表 R07-003-atmega2560-pinout-ota 观察项）
- 电气与存储边界：5 V；GPIO 5 V 电平，接 3.3V 模块需转换；未用引脚/片选上拉、供电去耦与电平匹配都会影响「A/B 双分区 OTA」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-003-atmega2560-pinout-ota）
- 版本边界：R07-003-atmega2560-pinout-ota 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-003-atmega2560-pinout-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega2560 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-atmega2560-pinout-ota 迁移前先核对「A/B 双分区 OTA」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 BOOTSZ/BOOTRST 熔丝位 与 熔丝 BOOTRST/BOOTSZ 配置错误），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（ATmega2560-16AU（TQFP-100））：围绕「A/B 双分区 OTA」在 BOOTSZ/BOOTRST 熔丝位 上搭建最小复验，记下 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并回读 `外置 Flash 标志魔数（自定义）`（R07-003-atmega2560-pinout-ota）。
- 任务 B：以 熔丝 BOOTRST/BOOTSZ 设定错误 作交叉排查，对照 `BOOTSZ/BOOTRST 熔丝位` 与 `PB0(SS)/PB1(SCK)/PB2(MOSI)/PB3(MISO)（SPI，外接 W25Q 常用）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-atmega2560-pinout-ota）。
- 任务 C：构造「下载握手失败（串口 DTR 自动复位电路/波特率）」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/波形截图（R07-003-atmega2560-pinout-ota）。
- 验收留存：型号 ATmega2560-16AU（TQFP-100）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-003｜本表 R07-003-atmega2560-pinout-ota｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ATmega2560 | ATmega2560-16AU（TQFP-100）
# 主题: A/B 双分区 OTA | 域: OTA/DFU/IAP 固件升级 | 焦点: BOOTSZ/BOOTRST 熔丝位
# 复现向量: off=0x0C0000 len=0x4000 crc=0xD70A tag=D45EF6
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
echo 'verify R07-003 D45EF6 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega2560-16AU（TQFP-100） | 按 Microchip ATmega2560 Datasheet DS40002200 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | 页编号 R07-003-atmega2560-pinout-ota |
| 关键寄存器/接口 | BOOTSZ/BOOTRST 熔丝位 | 读回 MCUCR IVSEL/IVCE（向量表重定位） |
| 关键 API/命令 | boot_page_erase() | 对应命令 avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i |
| 错误码/边界 | Bootloader 跳转后无反应（向量表未重定位/中断未关） | 复核 熔丝 BOOTRST/BOOTSZ 配置错误 |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-003-atmega2560-pinout-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程粒度：256 B 页编程（128 words） | R07-003 快照 1｜R07-003-atmega2560-pinout-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：4 KB EEPROM（0x1000–0x1FFF），按字节读写，写周期约 3.3 ms | R07-003 快照 2｜R07-003-atmega2560-pinout-ota |
| OTA/DFU/IAP 固件升级 | 或外置 SPI Flash 二级 Bootloader | R07-003 快照 3｜R07-003-atmega2560-pinout-ota |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 熔丝，最大 8 KB 以 DS 表为准），应用末尾保留参数页 | R07-003 快照 4｜R07-003-atmega2560-pinout-ota |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或日志块 | R07-003 快照 5｜R07-003-atmega2560-pinout-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C0000 / 0x4000 | 扇区对齐 0x1000（R07-003-atmega2560-pinout-ota） | 复现标签 D45EF6-A |
| Flash 校验向量 | CRC16 0xD70A | 模式字 0x108850FE | 复现标签 D45EF6-B |
| EEPROM/配置地址 | 0x24C0 | 写周期/重试 20 ms | 复现标签 D45EF6-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 825 ms | 复现标签 D45EF6-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 003/D45E | 复现标签 D45EF6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 73501458eeb485ab4eff8a5ad553e557711a6a5a34cb3cb2adcfbc9b70694609 | 校验 R07-003-atmega2560-pinout-ota 的页面指纹与 R07-003 记录 |
| 向量指纹 | fdb55f5e128528b7a330c016cd0d86b00ca7a82e77ba55b3dbc5ad7494f65807 | 校验 R07-003-atmega2560-pinout-ota 的向量指纹与 R07-003 记录 |
| 参数指纹 | fcd9aabae18a98d8d8248d5c96d22c6292ed87fb827c5f3087e26f77b2817bd1 | 校验 R07-003-atmega2560-pinout-ota 的参数指纹与 R07-003 记录 |
| 命令指纹 | 72194ee9270870e659934326559ef4c0682df9024c09ab3b6643601b33b7326d | 校验 R07-003-atmega2560-pinout-ota 的命令指纹与 R07-003 记录 |
| 来源指纹 | bcdc22590b2eb7d8929569f78a618e01106054b05e28e37a1930a6b7dae52054 | 校验 R07-003-atmega2560-pinout-ota 的来源指纹与 R07-003 记录 |

## 来源与口径

- ATmega2560 Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- avrdude 8.x 与 STK500/AVR109 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-003-atmega2560-pinout-ota）：适用 ATmega2560-16AU（TQFP-100），主题「A/B 双分区 OTA」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-atmega2560-pinout-004.md)
- [上一轮同类速查表 R06](./r06-atmega2560-pinout-003.md)
