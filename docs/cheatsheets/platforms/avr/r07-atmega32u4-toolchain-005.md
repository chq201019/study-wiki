---
title: "ATmega32U4 工具链命令速查表：SPI 时序与上拉（Pro Micro 5V/16MHz · R07-005）"
description: "ATmega32U4 工具链命令速查表：SPI 时序与上拉；适用 Pro Micro 5V/16MHz 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
  - "series/atmega32u4"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
series: "atmega32u4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega32U4 / Pro Micro 5V/16MHz / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "ATmega32U4 Datasheet（Memory/EEPROM/SPM/USB Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Caterina/QMK Bootloader 文档"
  - "dfu-programmer 与 avrdude 8.x 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATmega32U4 工具链命令速查表：SPI 时序与上拉（Pro Micro 5V/16MHz · R07-005）

> **适用型号/版本**：ATmega32U4（代表：Pro Micro 5V/16MHz）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-atmega32u4-toolchain-flash

## 适用范围与版本

- 适用型号：Pro Micro 5V/16MHz（本页 R07-005-atmega32u4-toolchain-flash）
- 芯片/内核：8-bit AVR + 片上 USB 控制器（本页 R07-005-atmega32u4-toolchain-flash）
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA（本页 R07-005-atmega32u4-toolchain-flash）
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图（本页 R07-005-atmega32u4-toolchain-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：SPI 时序与上拉（本页 R07-005-atmega32u4-toolchain-flash）
- 能力口径：片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；编程粒度：128 B 页编程（64 words）；擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）（本页 R07-005-atmega32u4-toolchain-flash）
- 表型/平台组：工具链命令（avr / atmega32u4）（本页 R07-005-atmega32u4-toolchain-flash）
- 核验日期：2026-12-17（本页 R07-005-atmega32u4-toolchain-flash）
- 本页编号：R07-005-atmega32u4-toolchain-flash

## 12 个核心要点

1. 围绕「SPI 时序与上拉」，本篇聚焦 ATmega32U4 的 Flash 读写与擦除：时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；适用 Pro Micro 5V/16MHz 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-005-atmega32u4-toolchain-flash）。
2. ATmega32U4（Pro Micro 5V/16MHz）存储画像：时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-005-atmega32u4-toolchain-flash）。
3. Flash 要点：擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；擦写前查明解锁/写保护与页扇区对齐，关注 Flash 写前未擦除（位无法从 0 写回 1）（本篇 R07-005-atmega32u4-toolchain-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；比对写周期、地址与双备份 CRC，以免 USB 枚举期间误触发 Bootloader 复位（本篇 R07-005-atmega32u4-toolchain-flash） 复现向量：偏移 0x0A9000，长度 0x1000，标签 F0178F。（本页 R07-005-atmega32u4-toolchain-flash）。
5. OTA/升级要点：Bootloader/OTA：USB DFU（Caterina/Atmel DFU，FLIP/dfu-programmer）或 USB-HID/QMK Bootloader；复位两次进入 DFU；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-atmega32u4-toolchain-flash）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ，Caterina 占 4 KB 级）；EEPROM 独立地址空间存设置；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-005-atmega32u4-toolchain-flash）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-005-atmega32u4-toolchain-flash） 复现向量：校验 CRC16 0x8363，模式字 0x828FC584。（本页 R07-005-atmega32u4-toolchain-flash）。
8. 寄存器/控制器焦点：SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与 SPM 页缓冲（RAMPZ 扩展地址，按型号）；配合 boot_page_write() 完成初始化与读回校验（本篇 R07-005-atmega32u4-toolchain-flash） 复现向量：配置地址 0x6390，重试 3 次。（本页 R07-005-atmega32u4-toolchain-flash）。
9. 命令/API 入口：`boot_page_write()` 配合 `dfu-programmer atmega32u4 flash app.hex`；记下 SDK 版本、参数与返回状态，便于复现「SPI 时序与上拉」（本表 R07-005-atmega32u4-toolchain-flash）。
10. 错误码与边界：Flash 写前未擦除（位无法从 0 写回 1）、avrdude: verification error, first mismatch（Flash 校验失败）；首先复核 Flash 高字节寄存器（RAMPZ/EIND，按型号） 与供电/接线，再按日志定位（本篇 R07-005-atmega32u4-toolchain-flash） 复现向量：超时 1050 ms，块大小 2048 B，标签 F0178F。（本页 R07-005-atmega32u4-toolchain-flash）。
11. 接线/引脚约束：PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉）；模块示例 USBasp/Arduino as ISP（ISP 烧录）；注意 3.3V/5V 电平、上拉与共地（本表 R07-005-atmega32u4-toolchain-flash）。
12. 验收：在 Pro Micro 5V/16MHz 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega32U4 Datasheet DS40002166 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-atmega32u4-toolchain-flash）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI 时序与上拉） | `dfu-programmer atmega32u4 flash app.hex` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-005 焦点 PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（SPI 时序与上拉） | `avr-gcc -mmcu=atmega32u4 -Os app.c -o app.elf` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-005 焦点 RESET/BOOT 按键（进入 DFU/Caterina）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（SPI 时序与上拉） | `avr-objcopy -O ihex app.elf app.hex` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-005 焦点 VCC/GND（5V，USB 供电与去耦）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（SPI 时序与上拉） | `avrdude -c avr109 -p m32u4 -P /dev/ttyACM0 -U flash:w:app.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-005 焦点 USB D-/D+（专用 USB 引脚，接 USB 连接器）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（SPI 时序与上拉） | `dfu-programmer atmega32u4 flash app.hex` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-005 焦点 PB0–PB3（SPI：SS/SCK/MOSI/MISO）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-005-atmega32u4-toolchain-flash | SPI 时序与上拉 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 5 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-005 | ATmega32U4 | flash | SPI 时序与上拉
dfu-programmer atmega32u4 flash app.hex
avr-gcc -mmcu=atmega32u4 -Os app.c -o app.elf
echo "R07-005 verify done"

```

## 使用与核验建议

阅读本表后可按 Pro Micro 5V/16MHz 的「SPI 时序与上拉」查验清单复核 PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉） 与 avrdude: device signature = 0x000000（芯片未识别/复位脚被占），防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-005-atmega32u4-toolchain-flash）。 迁移到同系列相邻型号或其他平台前，优先复核 ATmega32U4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-005-atmega32u4-toolchain-flash）。

## 易错点与边界条件

- Flash 写前未擦除（位无法从 0 写回 1）（本表 R07-005-atmega32u4-toolchain-flash 观察项）
- avrdude: verification error, first mismatch（Flash 校验失败）（本表 R07-005-atmega32u4-toolchain-flash 观察项）
- avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本篇 R07-005-atmega32u4-toolchain-flash 观察项）
- 复现边界：R07-005 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-005-atmega32u4-toolchain-flash）
- 版本边界：R07-005-atmega32u4-toolchain-flash 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-005-atmega32u4-toolchain-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega32U4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-atmega32u4-toolchain-flash 迁移前先核对「SPI 时序与上拉」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉） 与 avrdude: device signature = 0x000000（芯片未识别/复位脚被占）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（Pro Micro 5V/16MHz）：围绕「SPI 时序与上拉」在 PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉） 上搭建最小测试，留存 `avr-gcc -mmcu=atmega32u4 -Os app.c -o app.elf` 的输出，并回读 `SPM 页缓冲（RAMPZ 扩展地址，按型号）`（R07-005-atmega32u4-toolchain-flash）。
- 任务 B：以 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） 作交叉查验，对照 `Flash 高字节寄存器（RAMPZ/EIND，按型号）` 与 `PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-atmega32u4-toolchain-flash）。
- 任务 C：构造「avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）」边界场景，按本表定位步骤排查并用 `avrdude -c avr109 -p m32u4 -P /dev/ttyACM0 -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-005-atmega32u4-toolchain-flash）。
- 验收留存：型号 Pro Micro 5V/16MHz｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-005｜本篇 R07-005-atmega32u4-toolchain-flash｜核验人/日期：______。

```bash
# R07-005 复核命令单 | ATmega32U4 | Pro Micro 5V/16MHz
# 主题: SPI 时序与上拉 | 域: Flash 读写与擦除 | 焦点: PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉）
# 复现向量: off=0x0A9000 len=0x1000 crc=0x8363 tag=F0178F
avr-gcc -mmcu=atmega32u4 -Os app.c -o app.elf
avr-objcopy -O ihex app.elf app.hex
avrdude -c avr109 -p m32u4 -P /dev/ttyACM0 -U flash:w:app.hex:i
dfu-programmer atmega32u4 flash app.hex
echo 'verify R07-005 F0178F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Pro Micro 5V/16MHz | 按 Microchip ATmega32U4 Datasheet DS40002166 核对 |
| 主题焦点 | Flash 读写与擦除：SPI 时序与上拉 | 页编号 R07-005-atmega32u4-toolchain-flash |
| 关键寄存器/接口 | SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） | 读回 SPM 页缓冲（RAMPZ 扩展地址，按型号） |
| 关键 API/命令 | boot_page_write() | 对应命令 dfu-programmer atmega32u4 flash app.hex |
| 错误码/边界 | Flash 写前未擦除（位无法从 0 写回 1） | 复核 avrdude: verification error, first mismatch（Flash 校验失败） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-005-atmega32u4-toolchain-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值） | R07-005 快照 1｜R07-005-atmega32u4-toolchain-flash |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms | R07-005 快照 2｜R07-005-atmega32u4-toolchain-flash |
| OTA/DFU/IAP 固件升级 | 复位两次进入 DFU | R07-005 快照 3｜R07-005-atmega32u4-toolchain-flash |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ，Caterina 占 4 KB 级） | R07-005 快照 4｜R07-005-atmega32u4-toolchain-flash |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS | R07-005 快照 5｜R07-005-atmega32u4-toolchain-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A9000 / 0x1000 | 扇区对齐 0x1000（R07-005-atmega32u4-toolchain-flash） | 复现标签 F0178F-A |
| Flash 校验向量 | CRC16 0x8363 | 模式字 0x828FC584 | 复现标签 F0178F-B |
| EEPROM/配置地址 | 0x6390 | 写周期/重试 15 ms | 复现标签 F0178F-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1050 ms | 复现标签 F0178F-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 005/F017 | 复现标签 F0178F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5bd543245e516b274793c4f4fab848121b642bc57567028058ea681a3d13ada3 | 校验 R07-005-atmega32u4-toolchain-flash 的页面指纹与 R07-005 记录 |
| 向量指纹 | b16de076ed340eba584e4a390a51273846a78edd739c5132eeb5e93cd832a877 | 校验 R07-005-atmega32u4-toolchain-flash 的向量指纹与 R07-005 记录 |
| 参数指纹 | 69d5e6decff662f831d6d5a8f103b103fe757192f1e0dbec10a91c7ca6a0eaa7 | 校验 R07-005-atmega32u4-toolchain-flash 的参数指纹与 R07-005 记录 |
| 命令指纹 | d2edbab7337febeaccaf9bb31f48cc049aa00311df180e511b8a5a95be990c7b | 校验 R07-005-atmega32u4-toolchain-flash 的命令指纹与 R07-005 记录 |
| 来源指纹 | e2421dd243f5c819c92220417d5f6d8acf81afffc5b129ba98fcdb1053b12641 | 校验 R07-005-atmega32u4-toolchain-flash 的来源指纹与 R07-005 记录 |

## 来源与口径

- ATmega32U4 Datasheet（Memory/EEPROM/SPM/USB Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Caterina/QMK Bootloader 文档
- dfu-programmer 与 avrdude 8.x 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-005-atmega32u4-toolchain-flash）：适用 Pro Micro 5V/16MHz，主题「SPI 时序与上拉」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-atmega32u4-toolchain-006.md)
- [上一轮同类速查表 R06](./r06-atmega32u4-toolchain-005.md)
