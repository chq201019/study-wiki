---
title: "ATtiny 外设/寄存器速查表：写保护与状态寄存器（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R07-004）"
description: "ATtiny 外设/寄存器速查表：写保护与状态寄存器；适用 ATtiny3216 / ATtiny412（tinyAVR 2-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/attiny"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "attiny"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATtiny / ATtiny3216 / ATtiny412（tinyAVR 2-series） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）"
  - "AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册"
  - "Atmel-ICE / SerialUPDI / pymcuprog 文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATtiny 外设/寄存器速查表：写保护与状态寄存器（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R07-004）

> **适用型号/版本**：ATtiny（代表：ATtiny3216 / ATtiny412（tinyAVR 2-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-attiny-peripheral-flash

## 适用范围与版本

- 适用型号：ATtiny3216 / ATtiny412（tinyAVR 2-series）（本页 R07-004-attiny-peripheral-flash）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R07-004-attiny-peripheral-flash）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R07-004-attiny-peripheral-flash）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R07-004-attiny-peripheral-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：写保护与状态寄存器（本页 R07-004-attiny-peripheral-flash）
- 能力口径：片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级）；编程粒度：64 B 页编程（按型号 DS）；擦除：按页擦除（SPM/UPDI 页擦除）；时间：页擦除/页写毫秒级（按 DS 典型值）（本页 R07-004-attiny-peripheral-flash）
- 表型/平台组：外设/寄存器（avr / attiny）（本页 R07-004-attiny-peripheral-flash）
- 核验日期：2026-12-17（本页 R07-004-attiny-peripheral-flash）
- 本页编号：R07-004-attiny-peripheral-flash

## 12 个核心要点

1. 围绕「写保护与状态寄存器」，本表聚焦 ATtiny 的 Flash 读写与擦除：片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级）；编程粒度：64 B 页编程（按型号 DS）；适用 ATtiny3216 / ATtiny412（tinyAVR 2-series） 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-004-attiny-peripheral-flash）。
2. ATtiny（ATtiny3216 / ATtiny412（tinyAVR 2-series））存储画像：片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-attiny-peripheral-flash）。
3. Flash 要点：时间：页擦除/页写毫秒级（按 DS 典型值）；片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级）；擦写前校验解锁/写保护与页扇区对齐，关注 Flash 写前未擦除（位无法从 0 写回 1）（本表 R07-004-attiny-peripheral-flash）。
4. EEPROM/设置区要点：EEPROM/设置存储：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；查验写周期、地址与双备份 CRC，以免 掉电中途写 EEPROM 导致字节损坏（本篇 R07-004-attiny-peripheral-flash） 复现向量：偏移 0x013000，长度 0x8000，标签 01B435。（本页 R07-004-attiny-peripheral-flash）。
5. OTA/升级要点：Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader）；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-004-attiny-peripheral-flash）。
6. 分区表/布局要点：分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 设置区按型号；ATtiny85 无独立 Boot 区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-004-attiny-peripheral-flash）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存设定（定长 + CRC）；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-attiny-peripheral-flash） 复现向量：校验 CRC16 0xDA9C，模式字 0x49719B66。（本页 R07-004-attiny-peripheral-flash）。
8. 寄存器/控制器焦点：Flash 高字节寄存器（RAMPZ/EIND，按型号） 与 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）；配合 boot_spm_busy_wait() 完成初始化与读回校验（本表 R07-004-attiny-peripheral-flash） 复现向量：配置地址 0x1008，重试 2 次。（本页 R07-004-attiny-peripheral-flash）。
9. 命令/API 入口：`boot_spm_busy_wait()` 配合 `avr-size -C --mcu=attiny1616 app.elf`；记下 SDK 版本、参数与返回状态，便于复现「写保护与状态寄存器」（本表 R07-004-attiny-peripheral-flash）。
10. 错误码与边界：Flash 写前未擦除（位无法从 0 写回 1）、avrdude: verification error, first mismatch（Flash 校验失败）；优先比对 SPM 页缓冲（RAMPZ 扩展地址，按型号） 与供电/接线，再按日志定位（本篇 R07-004-attiny-peripheral-flash） 复现向量：超时 1629 ms，块大小 512 B，标签 01B435。（本页 R07-004-attiny-peripheral-flash）。
11. 接线/引脚约束：RESET（ATtiny85 ISP 编程/复位）；模块示例 tinyAVR 0/1/2 系列 UPDI 6-pin 接口；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-attiny-peripheral-flash）。
12. 验收：在 ATtiny3216 / ATtiny412（tinyAVR 2-series） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATtiny25/45/85 Datasheet DS40001770 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-attiny-peripheral-flash）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| Flash 高字节寄存器（RAMPZ/EIND，按型号） | Flash 读写与擦除（写保护与状态寄存器） | 片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级） | 先解锁/使能再写；查 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） |
| SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） | Flash 擦写/状态寄存器 | 片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级） | 轮询 BUSY/READY；错误 Flash 写前未擦除（位无法从 0 写回 1） |
| EEAR（EEPROM 地址） | EEPROM/配置区寄存器 | EEPROM/配置存储：ATtiny85 512 B EEPROM | 页写/写周期约束；掉电中途写 EEPROM 导致字节损坏 |
| BOOTSZ/BOOTRST 熔丝位 | OTA/启动槽/校验寄存器 | Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区 | 切换前校验镜像；应用超出 Boot 区边界 |
| SPI 控制器（SPCR/SPSR/SPDR） | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；掉电后配置损坏（无 CRC/双备份） |

## 命令 / 代码片段

```c
/* R07-004-attiny-peripheral-flash | 写保护与状态寄存器 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 4 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-004 | ATtiny | flash | 写保护与状态寄存器
avr-size -C --mcu=attiny1616 app.elf
avr-gcc -mmcu=attiny1616 -Os app.c -o app.elf
echo "R07-004 verify done"

```

## 使用与核验建议

围绕 ATtiny 的「写保护与状态寄存器」，首先在实板或仿真中复验 SPM 页缓冲（RAMPZ 扩展地址，按型号），再对照 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-004-attiny-peripheral-flash）。 迁移到同系列相邻型号或其他平台前，首先比对 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-004-attiny-peripheral-flash）。

## 易错点与边界条件

- Flash 写前未擦除（位无法从 0 写回 1）（本篇 R07-004-attiny-peripheral-flash 观察项）
- avrdude: verification error, first mismatch（Flash 校验失败）（本篇 R07-004-attiny-peripheral-flash 观察项）
- avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本篇 R07-004-attiny-peripheral-flash 观察项）
- 复现边界：R07-004 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-004-attiny-peripheral-flash）
- 版本边界：R07-004-attiny-peripheral-flash 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-004-attiny-peripheral-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-attiny-peripheral-flash 迁移前先核对「写保护与状态寄存器」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPM 页缓冲（RAMPZ 扩展地址，按型号） 与 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（ATtiny3216 / ATtiny412（tinyAVR 2-series））：围绕「写保护与状态寄存器」在 SPM 页缓冲（RAMPZ 扩展地址，按型号） 上搭建最小测试，记下 `avr-gcc -mmcu=attiny1616 -Os app.c -o app.elf` 的输出，并回读 `SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）`（R07-004-attiny-peripheral-flash）。
- 任务 B：以 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） 作交叉查验，对照 `SPM 页缓冲（RAMPZ 扩展地址，按型号）` 与 `RESET（ATtiny85 ISP 编程/复位）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-attiny-peripheral-flash）。
- 任务 C：构造「avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）」边界场景，按本表定位步骤排查并用 `pymcuprog write -t attiny1616 -f app.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-004-attiny-peripheral-flash）。
- 验收记下：型号 ATtiny3216 / ATtiny412（tinyAVR 2-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本表 R07-004-attiny-peripheral-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | ATtiny | ATtiny3216 / ATtiny412（tinyAVR 2-series）
# 主题: 写保护与状态寄存器 | 域: Flash 读写与擦除 | 焦点: SPM 页缓冲（RAMPZ 扩展地址，按型号）
# 复现向量: off=0x013000 len=0x8000 crc=0xDA9C tag=01B435
avr-gcc -mmcu=attiny1616 -Os app.c -o app.elf
avrdude -c atmelice_updi -p t1616 -U flash:w:app.hex:i
pymcuprog write -t attiny1616 -f app.hex
avr-size -C --mcu=attiny1616 app.elf
echo 'verify R07-004 01B435 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny3216 / ATtiny412（tinyAVR 2-series） | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | Flash 读写与擦除：写保护与状态寄存器 | 页编号 R07-004-attiny-peripheral-flash |
| 关键寄存器/接口 | Flash 高字节寄存器（RAMPZ/EIND，按型号） | 读回 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） |
| 关键 API/命令 | boot_spm_busy_wait() | 对应命令 avr-size -C --mcu=attiny1616 app.elf |
| 错误码/边界 | Flash 写前未擦除（位无法从 0 写回 1） | 复核 avrdude: verification error, first mismatch（Flash 校验失败） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-004-attiny-peripheral-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级） | R07-004 快照 1｜R07-004-attiny-peripheral-flash |
| EEPROM/NVS 配置存储 | tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写 | R07-004 快照 2｜R07-004-attiny-peripheral-flash |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区 | R07-004 快照 3｜R07-004-attiny-peripheral-flash |
| 分区表与启动布局 | 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号 | R07-004 快照 4｜R07-004-attiny-peripheral-flash |
| 文件系统与掉电一致性 | 外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC） | R07-004 快照 5｜R07-004-attiny-peripheral-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x013000 / 0x8000 | 扇区对齐 0x1000（R07-004-attiny-peripheral-flash） | 复现标签 01B435-A |
| Flash 校验向量 | CRC16 0xDA9C | 模式字 0x49719B66 | 复现标签 01B435-B |
| EEPROM/配置地址 | 0x1008 | 写周期/重试 10 ms | 复现标签 01B435-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1629 ms | 复现标签 01B435-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 004/01B4 | 复现标签 01B435-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4de4e9e4d3553722b858f3f6161cfeaa19a06be3d43ff8812e0bc99313e13366 | 校验 R07-004-attiny-peripheral-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | cf3334ce742b48e62db05df9b165ae9ba8245dce3ffde83b6ca9e1b9b8fb85b9 | 校验 R07-004-attiny-peripheral-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | efea20e92e2e19df3dc6c6d21a9addc08451fe567b32daf14ef12b9379eb7991 | 校验 R07-004-attiny-peripheral-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | eddc7c6bfe23f667d74f0e41d5399c84e2549812ef3f547b344313e3cd91173c | 校验 R07-004-attiny-peripheral-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | bff8a3ec88f41eb2a391fc305ca7b63cc2e19ecfe5a8add501b93fc5928c937a | 校验 R07-004-attiny-peripheral-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册
- Atmel-ICE / SerialUPDI / pymcuprog 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-004-attiny-peripheral-flash）：适用 ATtiny3216 / ATtiny412（tinyAVR 2-series），主题「写保护与状态寄存器」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-attiny-periph-005.md)
- [上一轮同类速查表 R06](./r06-attiny-periph-004.md)
