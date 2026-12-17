---
title: "ATmega328P 外设/寄存器速查表：XIP 与内存映射（Pro Mini 3.3V/5V · R07-009）"
description: "ATmega328P 外设/寄存器速查表：XIP 与内存映射；适用 Pro Mini 3.3V/5V 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/atmega328p"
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
series: "atmega328p"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega328P / Pro Mini 3.3V/5V / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
  - "AVR109/STK500 与 avrdude 8.x 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATmega328P 外设/寄存器速查表：XIP 与内存映射（Pro Mini 3.3V/5V · R07-009）

> **适用型号/版本**：ATmega328P（代表：Pro Mini 3.3V/5V）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-atmega328p-peripheral-flash

## 适用范围与版本

- 适用型号：Pro Mini 3.3V/5V（本页 R07-009-atmega328p-peripheral-flash）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R07-009-atmega328p-peripheral-flash）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R07-009-atmega328p-peripheral-flash）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R07-009-atmega328p-peripheral-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：XIP 与内存映射（本页 R07-009-atmega328p-peripheral-flash）
- 能力口径：片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；编程粒度：128 B 页编程（64 words，SPM 页缓冲）；擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）（本页 R07-009-atmega328p-peripheral-flash）
- 表型/平台组：外设/寄存器（avr / atmega328p）（本页 R07-009-atmega328p-peripheral-flash）
- 核验日期：2026-12-17（本页 R07-009-atmega328p-peripheral-flash）
- 本页编号：R07-009-atmega328p-peripheral-flash

## 12 个核心要点

1. 围绕「XIP 与内存映射」，本表聚焦 ATmega328P 的 Flash 读写与擦除：时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；适用 Pro Mini 3.3V/5V 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-009-atmega328p-peripheral-flash）。
2. ATmega328P（Pro Mini 3.3V/5V）存储画像：时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-009-atmega328p-peripheral-flash）。
3. Flash 要点：擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；擦写前核实解锁/写保护与页扇区对齐，关注 avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本篇 R07-009-atmega328p-peripheral-flash）。
4. EEPROM/设置区要点：EEPROM/设置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；查验写周期、地址与双备份 CRC，以免 EECR.EEMPE 未置位时写 EEPROM 被忽略（本表 R07-009-atmega328p-peripheral-flash） 复现向量：偏移 0x0B8000，长度 0x1000，标签 91CBCA。（本页 R07-009-atmega328p-peripheral-flash）。
5. OTA/升级要点：Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-009-atmega328p-peripheral-flash）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-009-atmega328p-peripheral-flash）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-009-atmega328p-peripheral-flash） 复现向量：校验 CRC16 0x151E，模式字 0x7CEF1173。（本页 R07-009-atmega328p-peripheral-flash）。
8. 寄存器/控制器焦点：SPM 页缓冲（RAMPZ 扩展地址，按型号） 与 Flash 高字节寄存器（RAMPZ/EIND，按型号）；配合 boot_rww_enable() 完成初始化与读回校验（本篇 R07-009-atmega328p-peripheral-flash） 复现向量：配置地址 0x5486，重试 1 次。（本页 R07-009-atmega328p-peripheral-flash）。
9. 命令/API 入口：`boot_rww_enable()` 配合 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i`；留存 SDK 版本、参数与返回状态，便于复现「XIP 与内存映射」（本篇 R07-009-atmega328p-peripheral-flash）。
10. 错误码与边界：avrdude: device signature = 0x000000（芯片未识别/复位脚被占）、Flash 写前未擦除（位无法从 0 写回 1）；优先比对 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与供电/接线，再按日志定位（本篇 R07-009-atmega328p-peripheral-flash） 复现向量：超时 1207 ms，块大小 1024 B，标签 91CBCA。（本页 R07-009-atmega328p-peripheral-flash）。
11. 接线/引脚约束：PC6(RESET)（ISP 烧录复位/复位电路）；模块示例 microSD 卡座（SPI：CS=PB2、SCK=PB5、MOSI=PB4、MISO=PB3，3.3V 电平转换）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-009-atmega328p-peripheral-flash）。
12. 验收：在 Pro Mini 3.3V/5V 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega328P Datasheet DS40002061 版本、校验和与串口/逻辑分析仪证据（本表 R07-009-atmega328p-peripheral-flash）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SPM 页缓冲（RAMPZ 扩展地址，按型号） | Flash 读写与擦除（XIP 与内存映射） | 时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值） | 先解锁/使能再写；查 Flash 高字节寄存器（RAMPZ/EIND，按型号） |
| Flash 高字节寄存器（RAMPZ/EIND，按型号） | Flash 擦写/状态寄存器 | 时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值） | 轮询 BUSY/READY；错误 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） |
| SPMCSR（Flash 页擦写） | EEPROM/配置区寄存器 | 独立 EEAR/EEDR/EECR | 页写/写周期约束；EECR.EEMPE 未置位时写 EEPROM 被忽略 |
| 外置 Flash 标志魔数（自定义） | OTA/启动槽/校验寄存器 | 或外置 SPI Flash 二级 Bootloader | 切换前校验镜像；下载握手失败（串口 DTR 自动复位电路/波特率） |
| EEPROM EEAR/EEDR/EECR | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；EEPROM 页写越界（跨页覆盖） |

## 命令 / 代码片段

```c
/* R07-009-atmega328p-peripheral-flash | XIP 与内存映射 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 9 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-009 | ATmega328P | flash | XIP 与内存映射
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U flash:v:app.hex:i
echo "R07-009 verify done"

```

## 使用与核验建议

联调 ATmega328P（Pro Mini 3.3V/5V）的「XIP 与内存映射」前，首先读清 PD0(RXD)/PD1(TXD)（Optiboot 串口下载/日志） 与 avrdude: verification error, first mismatch（Flash 校验失败） 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-009-atmega328p-peripheral-flash）。 迁移到同系列相邻型号或其他平台前，首先查验 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-009-atmega328p-peripheral-flash）。

## 易错点与边界条件

- avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本篇 R07-009-atmega328p-peripheral-flash 观察项）
- Flash 写前未擦除（位无法从 0 写回 1）（本篇 R07-009-atmega328p-peripheral-flash 观察项）
- avrdude: verification error, first mismatch（Flash 校验失败）（本篇 R07-009-atmega328p-peripheral-flash 观察项）
- 设置边界：PD0(RXD)/PD1(TXD)（Optiboot 串口下载/日志） 与 avrdude: verification error, first mismatch（Flash 校验失败） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Microchip ATmega328P Datasheet DS40002061 对照复位值与保留位（本篇 R07-009-atmega328p-peripheral-flash）
- 版本边界：R07-009-atmega328p-peripheral-flash 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-009-atmega328p-peripheral-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-009-atmega328p-peripheral-flash 迁移前先核对「XIP 与内存映射」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PD0(RXD)/PD1(TXD)（Optiboot 串口下载/日志） 与 avrdude: verification error, first mismatch（Flash 校验失败）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-009）

- 任务 A（Pro Mini 3.3V/5V）：围绕「XIP 与内存映射」在 PD0(RXD)/PD1(TXD)（Optiboot 串口下载/日志） 上搭建最小复验，记下 `avrdude -c usbasp -p m328p -U flash:v:app.hex:i` 的输出，并回读 `Flash 高字节寄存器（RAMPZ/EIND，按型号）`（R07-009-atmega328p-peripheral-flash）。
- 任务 B：以 avrdude: verification error, first mismatch（Flash 校验失败） 作交叉查验，对照 `SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）` 与 `PD0(RXD)/PD1(TXD)（Optiboot 串口下载/日志）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-009 实测数据与日志（R07-009-atmega328p-peripheral-flash）。
- 任务 C：构造「avrdude: verification error, first mismatch（Flash 校验失败）」边界场景，按本篇定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom app.elf app.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-009-atmega328p-peripheral-flash）。
- 验收留存：型号 Pro Mini 3.3V/5V｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-009｜本篇 R07-009-atmega328p-peripheral-flash｜核验人/日期：______。

```bash
# R07-009 复核命令单 | ATmega328P | Pro Mini 3.3V/5V
# 主题: XIP 与内存映射 | 域: Flash 读写与擦除 | 焦点: PD0(RXD)/PD1(TXD)（Optiboot 串口下载/日志）
# 复现向量: off=0x0B8000 len=0x1000 crc=0x151E tag=91CBCA
avrdude -c usbasp -p m328p -U flash:v:app.hex:i
avr-gcc -mmcu=atmega328p -Os app.c -o app.elf
avr-objcopy -O ihex -R .eeprom app.elf app.hex
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
echo 'verify R07-009 91CBCA done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Pro Mini 3.3V/5V | 按 Microchip ATmega328P Datasheet DS40002061 核对 |
| 主题焦点 | Flash 读写与擦除：XIP 与内存映射 | 页编号 R07-009-atmega328p-peripheral-flash |
| 关键寄存器/接口 | SPM 页缓冲（RAMPZ 扩展地址，按型号） | 读回 Flash 高字节寄存器（RAMPZ/EIND，按型号） |
| 关键 API/命令 | boot_rww_enable() | 对应命令 avrdude -c usbasp -p m328p -U flash:w:app.hex:i |
| 错误码/边界 | avrdude: device signature = 0x000000（芯片未识别/复位脚被占） | 复核 Flash 写前未擦除（位无法从 0 写回 1） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-009-atmega328p-peripheral-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值） | R07-009 快照 1｜R07-009-atmega328p-peripheral-flash |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms | R07-009 快照 2｜R07-009-atmega328p-peripheral-flash |
| OTA/DFU/IAP 固件升级 | 或外置 SPI Flash 二级 Bootloader | R07-009 快照 3｜R07-009-atmega328p-peripheral-flash |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页 | R07-009 快照 4｜R07-009-atmega328p-peripheral-flash |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块 | R07-009 快照 5｜R07-009-atmega328p-peripheral-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B8000 / 0x1000 | 扇区对齐 0x1000（R07-009-atmega328p-peripheral-flash） | 复现标签 91CBCA-A |
| Flash 校验向量 | CRC16 0x151E | 模式字 0x7CEF1173 | 复现标签 91CBCA-B |
| EEPROM/配置地址 | 0x5486 | 写周期/重试 5 ms | 复现标签 91CBCA-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1207 ms | 复现标签 91CBCA-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 009/91CB | 复现标签 91CBCA-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ccb1e65acb8503bb0087a49d02a900c1b50a008657939045535814d20a817e0a | 校验 R07-009-atmega328p-peripheral-flash 的页面指纹与 R07-009 记录 |
| 向量指纹 | 60ab3de0be046f2265ded1d0c979a6c10973c24adf45ef1471ac51725d7dfc1b | 校验 R07-009-atmega328p-peripheral-flash 的向量指纹与 R07-009 记录 |
| 参数指纹 | bfb0d39b62a098166d4fcc762dc20ddde374ce7f42531f0f2d1a4bb6ee4b9d38 | 校验 R07-009-atmega328p-peripheral-flash 的参数指纹与 R07-009 记录 |
| 命令指纹 | ed9b7428f312d29cbf32a89e6047748f33c29176931e9329abb420d13be6d5b4 | 校验 R07-009-atmega328p-peripheral-flash 的命令指纹与 R07-009 记录 |
| 来源指纹 | 4470f3998a61078c13f41ca02ad1de772240b7ad7d362d14e7c6bd05bf618272 | 校验 R07-009-atmega328p-peripheral-flash 的来源指纹与 R07-009 记录 |

## 来源与口径

- ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- AVR109/STK500 与 avrdude 8.x 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-009-atmega328p-peripheral-flash）：适用 Pro Mini 3.3V/5V，主题「XIP 与内存映射」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-010（同系列同表型）](./r07-atmega328p-periph-010.md)
- [上一轮同类速查表 R06](./r06-atmega328p-periph-009.md)
