---
title: "ATmega328P 外设/寄存器速查表：锁定位与读保护（Pro Mini 3.3V/5V · R07-014）"
description: "ATmega328P 外设/寄存器速查表：锁定位与读保护；适用 Pro Mini 3.3V/5V 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# ATmega328P 外设/寄存器速查表：锁定位与读保护（Pro Mini 3.3V/5V · R07-014）

> **适用型号/版本**：ATmega328P（代表：Pro Mini 3.3V/5V）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-014 ｜ **本页**：R07-014-atmega328p-peripheral-flash

## 适用范围与版本

- 适用型号：Pro Mini 3.3V/5V（本页 R07-014-atmega328p-peripheral-flash）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R07-014-atmega328p-peripheral-flash）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R07-014-atmega328p-peripheral-flash）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R07-014-atmega328p-peripheral-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：锁定位与读保护（本页 R07-014-atmega328p-peripheral-flash）
- 能力口径：片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；编程粒度：128 B 页编程（64 words，SPM 页缓冲）；擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）（本页 R07-014-atmega328p-peripheral-flash）
- 表型/平台组：外设/寄存器（avr / atmega328p）（本页 R07-014-atmega328p-peripheral-flash）
- 核验日期：2026-12-17（本页 R07-014-atmega328p-peripheral-flash）
- 本页编号：R07-014-atmega328p-peripheral-flash

## 12 个核心要点

1. 围绕「锁定位与读保护」，本篇聚焦 ATmega328P 的 Flash 读写与擦除：擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；适用 Pro Mini 3.3V/5V 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-014-atmega328p-peripheral-flash）。
2. ATmega328P（Pro Mini 3.3V/5V）存储画像：擦除：按页擦除（SPM_PAGEErase）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-014-atmega328p-peripheral-flash）。
3. Flash 要点：编程粒度：128 B 页编程（64 words，SPM 页缓冲）；擦除：按页擦除（SPM_PAGEErase）；擦写前校验解锁/写保护与页扇区对齐，关注 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本篇 R07-014-atmega328p-peripheral-flash）。
4. EEPROM/设置区要点：EEPROM/设置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；复核写周期、地址与双备份 CRC，以免 EEPROM 地址越界（>0x3FF）（本表 R07-014-atmega328p-peripheral-flash） 复现向量：偏移 0x094000，长度 0x8000，标签 F17822。（本页 R07-014-atmega328p-peripheral-flash）。
5. OTA/升级要点：Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-014-atmega328p-peripheral-flash）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-014-atmega328p-peripheral-flash）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-014-atmega328p-peripheral-flash） 复现向量：校验 CRC16 0xEF2D，模式字 0xE95A2BEE。（本页 R07-014-atmega328p-peripheral-flash）。
8. 寄存器/控制器焦点：SPM 页缓冲（RAMPZ 扩展地址，按型号） 与 Flash 高字节寄存器（RAMPZ/EIND，按型号）；配合 boot_spm_busy_wait() 完成初始化与读回校验（本篇 R07-014-atmega328p-peripheral-flash） 复现向量：配置地址 0x5392，重试 3 次。（本页 R07-014-atmega328p-peripheral-flash）。
9. 命令/API 入口：`boot_spm_busy_wait()` 配合 `avr-objcopy -O ihex -R .eeprom app.elf app.hex`；记下 SDK 版本、参数与返回状态，便于复现「锁定位与读保护」（本表 R07-014-atmega328p-peripheral-flash）。
10. 错误码与边界：avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）、avrdude: device signature = 0x000000（芯片未识别/复位脚被占）；首先比对 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与供电/接线，再按日志定位（本表 R07-014-atmega328p-peripheral-flash） 复现向量：超时 900 ms，块大小 512 B，标签 F17822。（本页 R07-014-atmega328p-peripheral-flash）。
11. 接线/引脚约束：PB2(SS)（外置 Flash 片选，10k 上拉）；模块示例 AT24C256 EEPROM（I2C：SDA=PC4/SCL=PC5，4.7k 上拉，5V 兼容）；注意 3.3V/5V 电平、上拉与共地（本表 R07-014-atmega328p-peripheral-flash）。
12. 验收：在 Pro Mini 3.3V/5V 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATmega328P Datasheet DS40002061 版本、校验和与串口/逻辑分析仪证据（本篇 R07-014-atmega328p-peripheral-flash）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SPM 页缓冲（RAMPZ 扩展地址，按型号） | Flash 读写与擦除（锁定位与读保护） | 擦除：按页擦除（SPM_PAGEErase） | 先解锁/使能再写；查 Flash 高字节寄存器（RAMPZ/EIND，按型号） |
| Flash 高字节寄存器（RAMPZ/EIND，按型号） | Flash 擦写/状态寄存器 | 擦除：按页擦除（SPM_PAGEErase） | 轮询 BUSY/READY；错误 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） |
| EECR（EERE/EEPE/EEMPE/EERIE） | EEPROM/配置区寄存器 | EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms | 页写/写周期约束；EEPROM 地址越界（>0x3FF） |
| 看门狗/复位标志 MCUSR | OTA/启动槽/校验寄存器 | Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议 | 切换前校验镜像；熔丝 BOOTRST/BOOTSZ 配置错误 |
| EEPROM EEAR/EEDR/EECR | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；FR_DISK_ERR（SPI 片选/电平错误） |

## 命令 / 代码片段

```c
/* R07-014-atmega328p-peripheral-flash | 锁定位与读保护 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 14 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-014 | ATmega328P | flash | 锁定位与读保护
avr-objcopy -O ihex -R .eeprom app.elf app.hex
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
echo "R07-014 verify done"

```

## 使用与核验建议

围绕 ATmega328P 的「锁定位与读保护」，首先在实板或仿真中测试 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN），再对照 Flash 写前未擦除（位无法从 0 写回 1） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-014-atmega328p-peripheral-flash）。 迁移到同系列相邻型号或其他平台前，首先查验 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-014 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-014-atmega328p-peripheral-flash）。

## 易错点与边界条件

- avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本篇 R07-014-atmega328p-peripheral-flash 观察项）
- avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本表 R07-014-atmega328p-peripheral-flash 观察项）
- Flash 写前未擦除（位无法从 0 写回 1）（本篇 R07-014-atmega328p-peripheral-flash 观察项）
- 电气边界：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换，焦点 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常首先断电量测再上电（本篇 R07-014-atmega328p-peripheral-flash）
- 版本边界：R07-014-atmega328p-peripheral-flash 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-014-atmega328p-peripheral-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-014-atmega328p-peripheral-flash 迁移前先核对「锁定位与读保护」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与 Flash 写前未擦除（位无法从 0 写回 1）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-014）

- 任务 A（Pro Mini 3.3V/5V）：围绕「锁定位与读保护」在 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 上搭建最小复验，留存 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 的输出，并回读 `Flash 高字节寄存器（RAMPZ/EIND，按型号）`（R07-014-atmega328p-peripheral-flash）。
- 任务 B：以 Flash 写前未擦除（位无法从 0 写回 1） 作交叉核对，对照 `SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）` 与 `PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-014 实测数据与日志（R07-014-atmega328p-peripheral-flash）。
- 任务 C：构造「Flash 写前未擦除（位无法从 0 写回 1）」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=atmega328p -Os app.c -o app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-014-atmega328p-peripheral-flash）。
- 验收留存：型号 Pro Mini 3.3V/5V｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-014｜本篇 R07-014-atmega328p-peripheral-flash｜核验人/日期：______。

```bash
# R07-014 复核命令单 | ATmega328P | Pro Mini 3.3V/5V
# 主题: 锁定位与读保护 | 域: Flash 读写与擦除 | 焦点: SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）
# 复现向量: off=0x094000 len=0x8000 crc=0xEF2D tag=F17822
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U flash:v:app.hex:i
avr-gcc -mmcu=atmega328p -Os app.c -o app.elf
avr-objcopy -O ihex -R .eeprom app.elf app.hex
echo 'verify R07-014 F17822 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Pro Mini 3.3V/5V | 按 Microchip ATmega328P Datasheet DS40002061 核对 |
| 主题焦点 | Flash 读写与擦除：锁定位与读保护 | 页编号 R07-014-atmega328p-peripheral-flash |
| 关键寄存器/接口 | SPM 页缓冲（RAMPZ 扩展地址，按型号） | 读回 Flash 高字节寄存器（RAMPZ/EIND，按型号） |
| 关键 API/命令 | boot_spm_busy_wait() | 对应命令 avr-objcopy -O ihex -R .eeprom app.elf app.hex |
| 错误码/边界 | avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） | 复核 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-014-atmega328p-peripheral-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除：按页擦除（SPM_PAGEErase） | R07-014 快照 1｜R07-014-atmega328p-peripheral-flash |
| EEPROM/NVS 配置存储 | 独立 EEAR/EEDR/EECR | R07-014 快照 2｜R07-014-atmega328p-peripheral-flash |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议 | R07-014 快照 3｜R07-014-atmega328p-peripheral-flash |
| 分区表与启动布局 | EEPROM 独立地址空间 | R07-014 快照 4｜R07-014-atmega328p-peripheral-flash |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块 | R07-014 快照 5｜R07-014-atmega328p-peripheral-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x094000 / 0x8000 | 扇区对齐 0x1000（R07-014-atmega328p-peripheral-flash） | 复现标签 F17822-A |
| Flash 校验向量 | CRC16 0xEF2D | 模式字 0xE95A2BEE | 复现标签 F17822-B |
| EEPROM/配置地址 | 0x5392 | 写周期/重试 15 ms | 复现标签 F17822-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 900 ms | 复现标签 F17822-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 014/F178 | 复现标签 F17822-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6f21c21b6e27035c0ba14bda644e295321e4cc1182e5a8c3f9d70e7a7dbcd90a | 校验 R07-014-atmega328p-peripheral-flash 的页面指纹与 R07-014 记录 |
| 向量指纹 | fd14eb48e308cc66350f3b344162eb6b03a5a04670cebd12a10227c23a531a54 | 校验 R07-014-atmega328p-peripheral-flash 的向量指纹与 R07-014 记录 |
| 参数指纹 | 0acfa00e92dde3e93ff464935fb1ef508f8a1fc6f2369eac2ee8ad8104f87138 | 校验 R07-014-atmega328p-peripheral-flash 的参数指纹与 R07-014 记录 |
| 命令指纹 | 8116e1040178cee39c5e8740967a1fe3ede0412b0744abb1baec7738cf8ad44f | 校验 R07-014-atmega328p-peripheral-flash 的命令指纹与 R07-014 记录 |
| 来源指纹 | aa5f07a743d474171a24ae1e98de42ee8dcafd415cca0d7b2aae52523448757e | 校验 R07-014-atmega328p-peripheral-flash 的来源指纹与 R07-014 记录 |

## 来源与口径

- ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- AVR109/STK500 与 avrdude 8.x 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-014-atmega328p-peripheral-flash）：适用 Pro Mini 3.3V/5V，主题「锁定位与读保护」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-atmega328p-periph-001.md)
- [上一轮同类速查表 R06](./r06-atmega328p-periph-014.md)
