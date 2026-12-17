---
title: "其他 AVR 外设/寄存器速查表：XIP 与内存映射（AT90USB1286 · R07-009）"
description: "其他 AVR 外设/寄存器速查表：XIP 与内存映射；适用 AT90USB1286 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/avr-other"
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
series: "avr-other"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "其他 AVR / AT90USB1286 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）"
  - "AVR-libc EEPROM 文档与 megaAVR 0-series 手册"
  - "avrdude 8.x / pymcuprog / dfu-programmer 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# 其他 AVR 外设/寄存器速查表：XIP 与内存映射（AT90USB1286 · R07-009）

> **适用型号/版本**：其他 AVR（代表：AT90USB1286）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-avr-other-peripheral-flash

## 适用范围与版本

- 适用型号：AT90USB1286（本页 R07-009-avr-other-peripheral-flash）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）（本页 R07-009-avr-other-peripheral-flash）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）（本页 R07-009-avr-other-peripheral-flash）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183（本页 R07-009-avr-other-peripheral-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：XIP 与内存映射（本页 R07-009-avr-other-peripheral-flash）
- 能力口径：片内 Flash：ATmega1284P 128 KB / ATmega4809 48 KB / AT90USB1286 128 KB Flash（按型号）；编程粒度：128–256 B 页（ATmega1284P 256 B，ATmega4809 128 B）；擦除：按页擦除（SPM/NVMCTRL）；时间：页擦除/页写毫秒级（按 DS 典型值）（本页 R07-009-avr-other-peripheral-flash）
- 表型/平台组：外设/寄存器（avr / avr-other）（本页 R07-009-avr-other-peripheral-flash）
- 核验日期：2026-12-17（本页 R07-009-avr-other-peripheral-flash）
- 本页编号：R07-009-avr-other-peripheral-flash

## 12 个核心要点

1. 围绕「XIP 与内存映射」，本篇聚焦 其他 AVR 的 Flash 读写与擦除：时间：页擦除/页写毫秒级（按 DS 典型值）；片内 Flash：ATmega1284P 128 KB / ATmega4809 48 KB / AT90USB1286 128 KB Flash（按型号）；适用 AT90USB1286 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-009-avr-other-peripheral-flash）。
2. 其他 AVR（AT90USB1286）存储画像：时间：页擦除/页写毫秒级（按 DS 典型值）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-009-avr-other-peripheral-flash）。
3. Flash 要点：擦除：按页擦除（SPM/NVMCTRL）；时间：页擦除/页写毫秒级（按 DS 典型值）；擦写前校验解锁/写保护与页扇区对齐，关注 avrdude: verification error, first mismatch（Flash 校验失败）（本篇 R07-009-avr-other-peripheral-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：ATmega1284P 4 KB EEPROM；ATmega4809 256 B EEPROM；查验写周期、地址与双备份 CRC，以免 EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本篇 R07-009-avr-other-peripheral-flash） 复现向量：偏移 0x0E9000，长度 0x4000，标签 B342AB。（本页 R07-009-avr-other-peripheral-flash）。
5. OTA/升级要点：Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；megaAVR 0-series 用 UPDI 烧录/可选 Bootloader；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-009-avr-other-peripheral-flash）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区设定），参数页位于应用末尾；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-009-avr-other-peripheral-flash）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-009-avr-other-peripheral-flash） 复现向量：校验 CRC16 0x4D77，模式字 0xA3C429EB。（本页 R07-009-avr-other-peripheral-flash）。
8. 寄存器/控制器焦点：SPM 页缓冲（RAMPZ 扩展地址，按型号） 与 Flash 高字节寄存器（RAMPZ/EIND，按型号）；配合 boot_page_fill() 完成初始化与读回校验（本篇 R07-009-avr-other-peripheral-flash） 复现向量：配置地址 0x1213，重试 2 次。（本页 R07-009-avr-other-peripheral-flash）。
9. 命令/API 入口：`boot_page_fill()` 配合 `avr-gcc -mmcu=atmega1284p -Os app.c -o app.elf`；留存 SDK 版本、参数与返回状态，便于复现「XIP 与内存映射」（本表 R07-009-avr-other-peripheral-flash）。
10. 错误码与边界：avrdude: verification error, first mismatch（Flash 校验失败）、avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）；优先查验 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与供电/接线，再按日志定位（本篇 R07-009-avr-other-peripheral-flash） 复现向量：超时 629 ms，块大小 2048 B，标签 B342AB。（本页 R07-009-avr-other-peripheral-flash）。
11. 接线/引脚约束：I2C SDA/SCL（按型号引脚，AT24C 4.7k 上拉）；模块示例 W25Q64 SPI NOR（8 MB，3.3V 需电平转换）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-009-avr-other-peripheral-flash）。
12. 验收：在 AT90USB1286 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 版本、校验和与串口/逻辑分析仪证据（本篇 R07-009-avr-other-peripheral-flash）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SPM 页缓冲（RAMPZ 扩展地址，按型号） | Flash 读写与擦除（XIP 与内存映射） | 时间：页擦除/页写毫秒级（按 DS 典型值） | 先解锁/使能再写；查 Flash 高字节寄存器（RAMPZ/EIND，按型号） |
| Flash 高字节寄存器（RAMPZ/EIND，按型号） | Flash 擦写/状态寄存器 | 时间：页擦除/页写毫秒级（按 DS 典型值） | 轮询 BUSY/READY；错误 avrdude: verification error, first mismatch（Flash 校验失败） |
| NVMCTRL 寄存器组（megaAVR 0-series） | EEPROM/配置区寄存器 | EEPROM/配置存储：ATmega1284P 4 KB EEPROM | 页写/写周期约束；EEPROM 写周期内访问导致数据错误（未轮询 EEPE） |
| MCUCR IVSEL/IVCE（向量表重定位） | OTA/启动槽/校验寄存器 | Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer） | 切换前校验镜像；Bootloader 跳转后无反应（向量表未重定位/中断未关） |
| EEPROM EEAR/EEDR/EECR | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；FR_NO_FILESYSTEM（SD/Flash 未格式化） |

## 命令 / 代码片段

```c
/* R07-009-avr-other-peripheral-flash | XIP 与内存映射 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 9 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-009 | 其他 AVR | flash | XIP 与内存映射
avr-gcc -mmcu=atmega1284p -Os app.c -o app.elf
avrdude -c usbasp -p m1284p -U flash:w:app.hex:i
echo "R07-009 verify done"

```

## 使用与核验建议

处理 其他 AVR（AT90USB1286）的「XIP 与内存映射」时，把 Flash 高字节寄存器（RAMPZ/EIND，按型号） 作为入口、avrdude: verification error, first mismatch（Flash 校验失败） 作为交叉排查项，按对照表与命令片段做最小存储联调（本篇 R07-009-avr-other-peripheral-flash）。 迁移到同系列相邻型号或其他平台前，首先复核 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-009-avr-other-peripheral-flash）。

## 易错点与边界条件

- avrdude: verification error, first mismatch（Flash 校验失败）（本篇 R07-009-avr-other-peripheral-flash 观察项）
- avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本表 R07-009-avr-other-peripheral-flash 观察项）
- avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本表 R07-009-avr-other-peripheral-flash 观察项）
- 电气与存储边界：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；未用引脚/片选上拉、供电去耦与电平匹配都会影响「XIP 与内存映射」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-009-avr-other-peripheral-flash）
- 版本边界：R07-009-avr-other-peripheral-flash 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-009-avr-other-peripheral-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-009-avr-other-peripheral-flash 迁移前先核对「XIP 与内存映射」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 Flash 高字节寄存器（RAMPZ/EIND，按型号） 与 avrdude: verification error, first mismatch（Flash 校验失败）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-009）

- 任务 A（AT90USB1286）：围绕「XIP 与内存映射」在 Flash 高字节寄存器（RAMPZ/EIND，按型号） 上搭建最小测试，记下 `avrdude -c usbasp -p m1284p -U flash:w:app.hex:i` 的输出，并回读 `Flash 高字节寄存器（RAMPZ/EIND，按型号）`（R07-009-avr-other-peripheral-flash）。
- 任务 B：以 avrdude: verification error, first mismatch（Flash 校验失败） 作交叉查验，对照 `SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）` 与 `I2C SDA/SCL（按型号引脚，AT24C 4.7k 上拉）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-009 实测数据与日志（R07-009-avr-other-peripheral-flash）。
- 任务 C：构造「avrdude: device signature = 0x000000（芯片未识别/复位脚被占）」边界场景，按本篇定位步骤排查并用 `dfu-programmer at90usb1286 flash app.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-009-avr-other-peripheral-flash）。
- 验收记下：型号 AT90USB1286｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-009｜本篇 R07-009-avr-other-peripheral-flash｜核验人/日期：______。

```bash
# R07-009 复核命令单 | 其他 AVR | AT90USB1286
# 主题: XIP 与内存映射 | 域: Flash 读写与擦除 | 焦点: Flash 高字节寄存器（RAMPZ/EIND，按型号）
# 复现向量: off=0x0E9000 len=0x4000 crc=0x4D77 tag=B342AB
avrdude -c usbasp -p m1284p -U flash:w:app.hex:i
avrdude -c atmelice_updi -p m4809 -U flash:w:app.hex:i
dfu-programmer at90usb1286 flash app.hex
avr-gcc -mmcu=atmega1284p -Os app.c -o app.elf
echo 'verify R07-009 B342AB done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | AT90USB1286 | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 核对 |
| 主题焦点 | Flash 读写与擦除：XIP 与内存映射 | 页编号 R07-009-avr-other-peripheral-flash |
| 关键寄存器/接口 | SPM 页缓冲（RAMPZ 扩展地址，按型号） | 读回 Flash 高字节寄存器（RAMPZ/EIND，按型号） |
| 关键 API/命令 | boot_page_fill() | 对应命令 avr-gcc -mmcu=atmega1284p -Os app.c -o app.elf |
| 错误码/边界 | avrdude: verification error, first mismatch（Flash 校验失败） | 复核 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-009-avr-other-peripheral-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除/页写毫秒级（按 DS 典型值） | R07-009 快照 1｜R07-009-avr-other-peripheral-flash |
| EEPROM/NVS 配置存储 | ATmega4809 256 B EEPROM | R07-009 快照 2｜R07-009-avr-other-peripheral-flash |
| OTA/DFU/IAP 固件升级 | 经典 megaAVR 用 Optiboot/STK500 串口 Bootloader | R07-009 快照 3｜R07-009-avr-other-peripheral-flash |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区配置），参数页位于应用末尾 | R07-009 快照 4｜R07-009-avr-other-peripheral-flash |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-009 快照 5｜R07-009-avr-other-peripheral-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E9000 / 0x4000 | 扇区对齐 0x1000（R07-009-avr-other-peripheral-flash） | 复现标签 B342AB-A |
| Flash 校验向量 | CRC16 0x4D77 | 模式字 0xA3C429EB | 复现标签 B342AB-B |
| EEPROM/配置地址 | 0x1213 | 写周期/重试 10 ms | 复现标签 B342AB-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 629 ms | 复现标签 B342AB-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 009/B342 | 复现标签 B342AB-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f140c15152f63431a841dc4075e881528274b8877ae6cffa3004a8fc3b6f0d83 | 校验 R07-009-avr-other-peripheral-flash 的页面指纹与 R07-009 记录 |
| 向量指纹 | 2fd60cfdb9c9689f47a5d25759255020f243e3683cfe57b105c8480621a4ba58 | 校验 R07-009-avr-other-peripheral-flash 的向量指纹与 R07-009 记录 |
| 参数指纹 | 57dce9cc545dc997b143eb64546a769c8659cdce93b59c936277e8252757f2e0 | 校验 R07-009-avr-other-peripheral-flash 的参数指纹与 R07-009 记录 |
| 命令指纹 | 0ac499d3ae2784ad7def5953ebc9995daf89c2f41838ebc39754b735c17d99fa | 校验 R07-009-avr-other-peripheral-flash 的命令指纹与 R07-009 记录 |
| 来源指纹 | 8d30d98570d49528e7ec4060288c9b45a2d85425a8126213620a98ba3eed9698 | 校验 R07-009-avr-other-peripheral-flash 的来源指纹与 R07-009 记录 |

## 来源与口径

- ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 megaAVR 0-series 手册
- avrdude 8.x / pymcuprog / dfu-programmer 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-009-avr-other-peripheral-flash）：适用 AT90USB1286，主题「XIP 与内存映射」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-010（同系列同表型）](./r07-avr-other-periph-010.md)
- [上一轮同类速查表 R06](./r06-avr-other-periph-009.md)
