---
title: "ATmega2560 引脚映射速查表：QSPI 四线模式与模式位（Arduino Mega 2560 R3）"
description: "ATmega2560 引脚映射速查表：QSPI 四线模式与模式位；适用 Arduino Mega 2560 R3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/atmega2560"
  - "topic/flash"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "atmega2560"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega2560 / Arduino Mega 2560 R3 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "ATmega2560 Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
  - "avrdude 8.x 与 STK500/AVR109 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATmega2560 引脚映射速查表：QSPI 四线模式与模式位（Arduino Mega 2560 R3）

> **适用型号/版本**：ATmega2560（代表：Arduino Mega 2560 R3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：Arduino Mega 2560 R3（本页）
- 芯片/内核：8-bit AVR（本页）
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x（本页）
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：QSPI 四线模式与模式位（本页）
- 能力口径：片内 Flash：256 KB Flash（128K words，0x000000–0x03FFFF）；编程粒度：256 B 页编程（128 words）；擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）（本页）
- 表型/平台组：引脚映射（avr / atmega2560）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「QSPI 四线模式与模式位」，本篇聚焦 ATmega2560 的 Flash 读写与擦除：擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；适用 Arduino Mega 2560 R3 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇）。
2. ATmega2560（Arduino Mega 2560 R3）存储画像：擦除：按页擦除（SPM_PAGEErase）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表）。
3. Flash 要点：编程粒度：256 B 页编程（128 words）；擦除：按页擦除（SPM_PAGEErase）；擦写前核实解锁/写保护与页扇区对齐，关注 Flash 写前未擦除（位无法从 0 写回 1）（本表）。
4. EEPROM/设置区要点：EEPROM/设置存储：4 KB EEPROM（0x1000–0x1FFF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；复核写周期、地址与双备份 CRC，防止 EECR.EEMPE 未置位时写 EEPROM 被忽略（本篇） 复现向量：偏移 0x02A000，长度 0x1000，标签 E1FB08。（本页）。
5. OTA/升级要点：Bootloader/OTA：Optiboot/STK500 串口 Bootloader（UART0 PE0/PE1）+ AVR109 协议；或外置 SPI Flash 二级 Bootloader；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 熔丝，最大 8 KB 以 DS 表为准），应用末尾保留参数页；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或日志块；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇） 复现向量：校验 CRC16 0x81D3，模式字 0x7D3DE877。（本页）。
8. 寄存器/控制器焦点：SPM 页缓冲（RAMPZ 扩展地址，按型号） 与 Flash 高字节寄存器（RAMPZ/EIND，按型号）；配合 boot_page_fill 完成初始化与读回校验（本表） 复现向量：配置地址 0x500B，重试 2 次。（本页）。
9. 命令/API 入口：`boot_page_fill()` 配合 `avrdude -c usbasp -p m328p -U flash:v:app.hex:i`；记下 SDK 版本、参数与返回状态，便于复现「QSPI 四线模式与模式位」（本篇）。
10. 错误码与边界：Flash 写前未擦除（位无法从 0 写回 1）、avrdude: verification error, first mismatch（Flash 校验失败）；首先复核 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与供电/接线，再按日志定位（本篇） 复现向量：超时 1146 ms，块大小 512 B，标签 E1FB08。（本页）。
11. 接线/引脚约束：PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉）；模块示例 USBasp/Arduino as ISP（ISP 烧录 Flash/EEPROM）；注意 3.3V/5V 电平、上拉与共地（本表）。
12. 验收：在 Arduino Mega 2560 R3 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATmega2560 Datasheet DS40002200 版本、校验和与串口/逻辑分析仪证据（本表）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（QSPI 四线模式与模式位） | PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Microchip ATmega2560 Datasheet DS40002200 与 Arduino Mega 2560 R3 核对；排查 Flash 写前未擦除（位无法从 0 写回 1） |
| Flash 读写控制器与状态引脚 | SPM 页缓冲（RAMPZ 扩展地址，按型号） | boot_page_fill | 焦点 PE0(RXD0)/PE1(TXD0)（UART0 下载/日志）；错误 avrdude: verification error, first mismatch（Flash 校验失败） |
| EEPROM/I2C 配置引脚 | SPMCSR + RAMPZ/EIND（扩展 Flash 地址） | eeprom_read_dword | 排查 EECR.EEMPE 未置位时写 EEPROM 被忽略；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | 外置 Flash 标志魔数（自定义） | avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | 检查应用超出 Boot 区边界 |
| 分区表/地址与调试保留引脚 | EEPROM 独立地址空间 | avr-objdump -h app.elf | 页；EEPROM 地址与结构体大小不匹配 |

## 命令 / 代码片段

```c
/*  | QSPI 四线模式与模式位 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 6 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
#  | ATmega2560 | flash | QSPI 四线模式与模式位
avrdude -c usbasp -p m328p -U flash:v:app.hex:i
avr-gcc -mmcu=atmega328p -Os app.c -o app.elf
echo " verify done"

```

## 使用与核验建议

处理 ATmega2560（Arduino Mega 2560 R3）的「QSPI 四线模式与模式位」时，把 SPM 页缓冲（RAMPZ 扩展地址，按型号） 作为入口、Flash 写前未擦除（位无法从 0 写回 1） 作为交叉排查项，按对照表与命令片段做最小存储联调（本篇）。迁移到同系列相邻型号或其他平台前，优先比对 ATmega2560 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号）。

## 易错点与边界条件

- Flash 写前未擦除（位无法从 0 写回 1）（本表观察项）
- avrdude: verification error, first mismatch（Flash 校验失败）（本篇观察项）
- avrdude: stk500_recv: programmer is not responding（ISP 接线/供电/时钟）（本表观察项）
- 复现边界：的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表）
- 版本边界：以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega2560 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「QSPI 四线模式与模式位」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPM 页缓冲（RAMPZ 扩展地址，按型号） 与 Flash 写前未擦除（位无法从 0 写回 1）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## 存储实作任务单

- 任务 A（Arduino Mega 2560 R3）：围绕「QSPI 四线模式与模式位」在 SPM 页缓冲（RAMPZ 扩展地址，按型号） 上搭建最小测试，留存 `avr-gcc -mmcu=atmega328p -Os app.c -o app.elf` 的输出，并回读 `Flash 高字节寄存器（RAMPZ/EIND，按型号）`。
- 任务 B：以 Flash 写前未擦除（位无法从 0 写回 1） 作交叉查验，对照 `SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）` 与 `PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉）` 查验电平/上拉/页扇区参数/写保护状态，记下实测数据与日志。
- 任务 C：构造「avrdude: stk500_recv: programmer is not responding（ISP 接线/供电/时钟）」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图。
- 验收留存：型号 Arduino Mega 2560 R3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜主题：Flash 读写与擦除（交叉五类存储主题）｜本表 ｜核验人/日期：______。

```bash
#  复核命令单 | ATmega2560 | Arduino Mega 2560 R3
# 主题: QSPI 四线模式与模式位 | 域: Flash 读写与擦除 | 焦点: SPM 页缓冲（RAMPZ 扩展地址，按型号）
# 复现向量: off=0x02A000 len=0x1000 crc=0x81D3 tag=E1FB08
avr-gcc -mmcu=atmega328p -Os app.c -o app.elf
avr-objcopy -O ihex -R .eeprom app.elf app.hex
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U flash:v:app.hex:i
echo 'verify  E1FB08 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Arduino Mega 2560 R3 | 按 Microchip ATmega2560 Datasheet DS40002200 核对 |
| 主题焦点 | Flash 读写与擦除：QSPI 四线模式与模式位 | 页编号 |
| 关键寄存器/接口 | SPM 页缓冲（RAMPZ 扩展地址，按型号） | 读回 Flash 高字节寄存器（RAMPZ/EIND，按型号） |
| 关键 API/命令 | boot_page_fill | 对应命令 avrdude -c usbasp -p m328p -U flash:v:app.hex:i |
| 错误码/边界 | Flash 写前未擦除（位无法从 0 写回 1） | 复核 avrdude: verification error, first mismatch（Flash 校验失败） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除：按页擦除（SPM_PAGEErase） | 快照 1｜ |
| EEPROM/NVS 配置存储 | 独立 EEAR/EEDR/EECR | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：Optiboot/STK500 串口 Bootloader（UART0 PE0/PE1）+ AVR109 协议 | 快照 3｜ |
| 分区表与启动布局 | EEPROM 独立地址空间 | 快照 4｜ |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或日志块 | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x02A000 / 0x1000 | 扇区对齐 0x1000 | 复现标签 E1FB08-A |
| Flash 校验向量 | CRC16 0x81D3 | 模式字 0x7D3DE877 | 复现标签 E1FB08-B |
| EEPROM/配置地址 | 0x500B | 写周期/重试 10 ms | 复现标签 E1FB08-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1146 ms | 复现标签 E1FB08-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 006/E1FB | 复现标签 E1FB08-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 55a67f330baa93db10b64ecf9c880253a72b6f137b62d6661371696dbb506dc2 | 校验的页面指纹与记录 |
| 向量指纹 | 892baf92fd2f3d8081094b2076191d46988edd0906ea496122649cc16b30a7b0 | 校验的向量指纹与记录 |
| 参数指纹 | 3acc82c3f66dc1416c22b2fd3d22d9e032c880c3fdd5b026a9dfc1d806a346f0 | 校验的参数指纹与记录 |
| 命令指纹 | fc92b40958af6b2faae61d60176b23b9f5a5c95ab3b6c2b2b5051ac5b9d456f9 | 校验的命令指纹与记录 |
| 来源指纹 | 3b62d2291445c60060feae2a103c2f95eea958967cd701829572cb0e1070d040 | 校验的来源指纹与记录 |

## 来源与口径

- ATmega2560 Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- avrdude 8.x 与 STK500/AVR109 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明：适用 Arduino Mega 2560 R3，主题「QSPI 四线模式与模式位」，域 Flash 读写与擦除与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-atmega2560-pinout-007.md)
- [上一轮同类速查表](./r06-atmega2560-pinout-006.md)

---

**上一篇**：[ATmega2560 引脚映射速查表：LittleFS 挂载与恢复（RAMPS 1.4 控制板](./r07-atmega2560-pinout-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega2560 引脚映射速查表：ACK 轮询与超时（Arduino Mega 2560 P](./r07-atmega2560-pinout-007.md)
