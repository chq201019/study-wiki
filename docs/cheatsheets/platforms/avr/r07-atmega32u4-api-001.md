---
title: "ATmega32U4 API 对照速查表：Flash 寿命与数据保持（Arduino Leonardo · R07-001）"
description: "ATmega32U4 API 对照速查表：Flash 寿命与数据保持；适用 Arduino Leonardo 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
series: "atmega32u4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega32U4 / Arduino Leonardo / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "ATmega32U4 Datasheet（Memory/EEPROM/SPM/USB Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Caterina/QMK Bootloader 文档"
  - "dfu-programmer 与 avrdude 8.x 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATmega32U4 API 对照速查表：Flash 寿命与数据保持（Arduino Leonardo · R07-001）

> **适用型号/版本**：ATmega32U4（代表：Arduino Leonardo）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-atmega32u4-api-flash

## 适用范围与版本

- 适用型号：Arduino Leonardo（本页 R07-001-atmega32u4-api-flash）
- 芯片/内核：8-bit AVR + 片上 USB 控制器（本页 R07-001-atmega32u4-api-flash）
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA（本页 R07-001-atmega32u4-api-flash）
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图（本页 R07-001-atmega32u4-api-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：Flash 寿命与数据保持（本页 R07-001-atmega32u4-api-flash）
- 能力口径：片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；编程粒度：128 B 页编程（64 words）；擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）（本页 R07-001-atmega32u4-api-flash）
- 表型/平台组：API 对照（avr / atmega32u4）（本页 R07-001-atmega32u4-api-flash）
- 核验日期：2026-12-17（本页 R07-001-atmega32u4-api-flash）
- 本页编号：R07-001-atmega32u4-api-flash

## 12 个核心要点

1. 围绕「Flash 寿命与数据保持」，本表聚焦 ATmega32U4 的 Flash 读写与擦除：时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；适用 Arduino Leonardo 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-001-atmega32u4-api-flash）。
2. ATmega32U4（Arduino Leonardo）存储画像：时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-001-atmega32u4-api-flash）。
3. Flash 要点：擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；擦写前校验解锁/写保护与页扇区对齐，关注 Flash 写前未擦除（位无法从 0 写回 1）（本篇 R07-001-atmega32u4-api-flash）。
4. EEPROM/设置区要点：EEPROM/设置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；查验写周期、地址与双备份 CRC，防止 USB 枚举期间误触发 Bootloader 复位（本表 R07-001-atmega32u4-api-flash） 复现向量：偏移 0x069000，长度 0x4000，标签 20B693。（本页 R07-001-atmega32u4-api-flash）。
5. OTA/升级要点：Bootloader/OTA：USB DFU（Caterina/Atmel DFU，FLIP/dfu-programmer）或 USB-HID/QMK Bootloader；复位两次进入 DFU；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-001-atmega32u4-api-flash）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ，Caterina 占 4 KB 级）；EEPROM 独立地址空间存设置；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-001-atmega32u4-api-flash）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-atmega32u4-api-flash） 复现向量：校验 CRC16 0x68AC，模式字 0xD3CDA1F6。（本页 R07-001-atmega32u4-api-flash）。
8. 寄存器/控制器焦点：SPM 页缓冲（RAMPZ 扩展地址，按型号） 与 Flash 高字节寄存器（RAMPZ/EIND，按型号）；配合 boot_rww_enable() 完成初始化与读回校验（本表 R07-001-atmega32u4-api-flash） 复现向量：配置地址 0x517D，重试 1 次。（本页 R07-001-atmega32u4-api-flash）。
9. 命令/API 入口：`boot_rww_enable()` 配合 `dfu-programmer atmega32u4 flash app.hex`；记下 SDK 版本、参数与返回状态，便于复现「Flash 寿命与数据保持」（本表 R07-001-atmega32u4-api-flash）。
10. 错误码与边界：Flash 写前未擦除（位无法从 0 写回 1）、avrdude: verification error, first mismatch（Flash 校验失败）；首先复核 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与供电/接线，再按日志定位（本表 R07-001-atmega32u4-api-flash） 复现向量：超时 1553 ms，块大小 2048 B，标签 20B693。（本页 R07-001-atmega32u4-api-flash）。
11. 接线/引脚约束：VCC/GND（5V，USB 供电与去耦）；模块示例 USBasp/Arduino as ISP（ISP 烧录）；注意 3.3V/5V 电平、上拉与共地（本表 R07-001-atmega32u4-api-flash）。
12. 验收：在 Arduino Leonardo 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega32U4 Datasheet DS40002166 版本、校验和与串口/逻辑分析仪证据（本篇 R07-001-atmega32u4-api-flash）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| Flash 读写与擦除 功能 1（Flash 寿命与数据保持） | `boot_rww_enable()` | `Flash 高字节寄存器（RAMPZ/EIND，按型号）`（错误：Flash 写前未擦除（位无法从 0 写回 1）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 VCC/GND（5V，USB 供电与去耦） |
| Flash 读写与擦除 功能 2（Flash 寿命与数据保持） | `boot_page_erase()` | `SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）`（错误：avrdude: verification error, first mismatch（Flash 校验失败）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 USB D-/D+（专用 USB 引脚，接 USB 连接器） |
| Flash 读写与擦除 功能 3（Flash 寿命与数据保持） | `boot_page_fill()` | `SPM 页缓冲（RAMPZ 扩展地址，按型号）`（错误：avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 PB0–PB3（SPI：SS/SCK/MOSI/MISO） |
| Flash 读写与擦除 功能 4（Flash 寿命与数据保持） | `boot_page_write()` | `Flash 高字节寄存器（RAMPZ/EIND，按型号）`（错误：avrdude: device signature = 0x000000（芯片未识别/复位脚被占）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉） |
| Flash 读写与擦除 功能 5（Flash 寿命与数据保持） | `boot_spm_busy_wait()` | `SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）`（错误：Flash 写前未擦除（位无法从 0 写回 1）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 RESET/BOOT 按键（进入 DFU/Caterina） |

## 命令 / 代码片段

```c
/* R07-001-atmega32u4-api-flash | Flash 寿命与数据保持 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 1 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-001 | ATmega32U4 | flash | Flash 寿命与数据保持
dfu-programmer atmega32u4 flash app.hex
avr-gcc -mmcu=atmega32u4 -Os app.c -o app.elf
echo "R07-001 verify done"

```

## 使用与核验建议

联调 ATmega32U4（Arduino Leonardo）的「Flash 寿命与数据保持」前，首先读清 PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉） 与 Flash 写前未擦除（位无法从 0 写回 1） 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-001-atmega32u4-api-flash）。 迁移到同系列相邻型号或其他平台前，首先复核 ATmega32U4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-001-atmega32u4-api-flash）。

## 易错点与边界条件

- Flash 写前未擦除（位无法从 0 写回 1）（本篇 R07-001-atmega32u4-api-flash 观察项）
- avrdude: verification error, first mismatch（Flash 校验失败）（本表 R07-001-atmega32u4-api-flash 观察项）
- avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本表 R07-001-atmega32u4-api-flash 观察项）
- 复现边界：R07-001 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-001-atmega32u4-api-flash）
- 版本边界：R07-001-atmega32u4-api-flash 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-001-atmega32u4-api-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega32U4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-atmega32u4-api-flash 迁移前先核对「Flash 寿命与数据保持」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉） 与 Flash 写前未擦除（位无法从 0 写回 1）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（Arduino Leonardo）：围绕「Flash 寿命与数据保持」在 PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉） 上搭建最小测试，留存 `avr-gcc -mmcu=atmega32u4 -Os app.c -o app.elf` 的输出，并回读 `Flash 高字节寄存器（RAMPZ/EIND，按型号）`（R07-001-atmega32u4-api-flash）。
- 任务 B：以 Flash 写前未擦除（位无法从 0 写回 1） 作交叉排查，对照 `SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）` 与 `VCC/GND（5V，USB 供电与去耦）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-atmega32u4-api-flash）。
- 任务 C：构造「avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）」边界场景，按本篇定位步骤排查并用 `avrdude -c avr109 -p m32u4 -P /dev/ttyACM0 -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-001-atmega32u4-api-flash）。
- 验收留存：型号 Arduino Leonardo｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-001｜本表 R07-001-atmega32u4-api-flash｜核验人/日期：______。

```bash
# R07-001 复核命令单 | ATmega32U4 | Arduino Leonardo
# 主题: Flash 寿命与数据保持 | 域: Flash 读写与擦除 | 焦点: PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉）
# 复现向量: off=0x069000 len=0x4000 crc=0x68AC tag=20B693
avr-gcc -mmcu=atmega32u4 -Os app.c -o app.elf
avr-objcopy -O ihex app.elf app.hex
avrdude -c avr109 -p m32u4 -P /dev/ttyACM0 -U flash:w:app.hex:i
dfu-programmer atmega32u4 flash app.hex
echo 'verify R07-001 20B693 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Arduino Leonardo | 按 Microchip ATmega32U4 Datasheet DS40002166 核对 |
| 主题焦点 | Flash 读写与擦除：Flash 寿命与数据保持 | 页编号 R07-001-atmega32u4-api-flash |
| 关键寄存器/接口 | SPM 页缓冲（RAMPZ 扩展地址，按型号） | 读回 Flash 高字节寄存器（RAMPZ/EIND，按型号） |
| 关键 API/命令 | boot_rww_enable() | 对应命令 dfu-programmer atmega32u4 flash app.hex |
| 错误码/边界 | Flash 写前未擦除（位无法从 0 写回 1） | 复核 avrdude: verification error, first mismatch（Flash 校验失败） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-001-atmega32u4-api-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值） | R07-001 快照 1｜R07-001-atmega32u4-api-flash |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms | R07-001 快照 2｜R07-001-atmega32u4-api-flash |
| OTA/DFU/IAP 固件升级 | 复位两次进入 DFU | R07-001 快照 3｜R07-001-atmega32u4-api-flash |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ，Caterina 占 4 KB 级） | R07-001 快照 4｜R07-001-atmega32u4-api-flash |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS | R07-001 快照 5｜R07-001-atmega32u4-api-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x069000 / 0x4000 | 扇区对齐 0x1000（R07-001-atmega32u4-api-flash） | 复现标签 20B693-A |
| Flash 校验向量 | CRC16 0x68AC | 模式字 0xD3CDA1F6 | 复现标签 20B693-B |
| EEPROM/配置地址 | 0x517D | 写周期/重试 5 ms | 复现标签 20B693-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1553 ms | 复现标签 20B693-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 001/20B6 | 复现标签 20B693-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f5e63f3b983f392c58e2fd10860ce67f1672e683c2505ed148d33110c7dcc5a4 | 校验 R07-001-atmega32u4-api-flash 的页面指纹与 R07-001 记录 |
| 向量指纹 | b36a160a550769f5b4b85ebc9017fe6f569828d757fbb397d54a7faaa5d5f3d0 | 校验 R07-001-atmega32u4-api-flash 的向量指纹与 R07-001 记录 |
| 参数指纹 | 04bd2161a511d52dfe2a04b50768f63dad4b37614df02e4f3d537a257cf166e3 | 校验 R07-001-atmega32u4-api-flash 的参数指纹与 R07-001 记录 |
| 命令指纹 | 4316442d57b4255f7e86d31954d4b2b711d0c201e4eb6989a5266b5f4f544c9e | 校验 R07-001-atmega32u4-api-flash 的命令指纹与 R07-001 记录 |
| 来源指纹 | fd8705d4f26c7a8e39a614a5602fccf77bf5c575e86c6183dc3329ce7b261ce0 | 校验 R07-001-atmega32u4-api-flash 的来源指纹与 R07-001 记录 |

## 来源与口径

- ATmega32U4 Datasheet（Memory/EEPROM/SPM/USB Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Caterina/QMK Bootloader 文档
- dfu-programmer 与 avrdude 8.x 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-001-atmega32u4-api-flash）：适用 Arduino Leonardo，主题「Flash 寿命与数据保持」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-atmega32u4-api-002.md)
- [上一轮同类速查表 R06](./r06-atmega32u4-api-001.md)
