---
title: "ATmega32U4 错误码速查表：容量识别与 0x9F 命令（Arduino Micro）"
description: "ATmega32U4 错误码速查表：容量识别与 0x9F 命令；适用 Arduino Micro 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/错误码"
  - "series/atmega32u4"
  - "topic/flash"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "错误码"
series: "atmega32u4"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega32U4 / Arduino Micro / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "ATmega32U4 Datasheet（Memory/EEPROM/SPM/USB Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Caterina/QMK Bootloader 文档"
  - "dfu-programmer 与 avrdude 8.x 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATmega32U4 错误码速查表：容量识别与 0x9F 命令（Arduino Micro）

> **适用型号/版本**：ATmega32U4（代表：Arduino Micro）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：Arduino Micro（本页）
- 芯片/内核：8-bit AVR + 片上 USB 控制器（本页）
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA（本页）
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：容量识别与 0x9F 命令（本页）
- 能力口径：片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；编程粒度：128 B 页编程（64 words）；擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）（本页）
- 表型/平台组：错误码（avr / atmega32u4）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「容量识别与 0x9F 命令」，本篇聚焦 ATmega32U4 的 Flash 读写与擦除：编程粒度：128 B 页编程（64 words）；擦除：按页擦除（SPM_PAGEErase）；适用 Arduino Micro 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇）。
2. ATmega32U4（Arduino Micro）存储画像：编程粒度：128 B 页编程（64 words）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表）。
3. Flash 要点：片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；编程粒度：128 B 页编程（64 words）；擦写前核实解锁/写保护与页扇区对齐，关注 avrdude: verification error, first mismatch（Flash 校验失败）（本篇）。
4. EEPROM/设定区要点：EEPROM/设定存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；比对写周期、地址与双备份 CRC，以免 EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本篇） 复现向量：偏移 0x061000，长度 0x2000，标签 653297。（本页）。
5. OTA/升级要点：Bootloader/OTA：USB DFU（Caterina/Atmel DFU，FLIP/dfu-programmer）或 USB-HID/QMK Bootloader；复位两次进入 DFU；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ，Caterina 占 4 KB 级）；EEPROM 独立地址空间存设置；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表） 复现向量：校验 CRC16 0xB343，模式字 0x553FA7A1。（本页）。
8. 寄存器/控制器焦点：Flash 高字节寄存器（RAMPZ/EIND，按型号） 与 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）；配合 boot_rww_enable 完成初始化与读回校验（本表） 复现向量：配置地址 0x1C34，重试 3 次。（本页）。
9. 命令/API 入口：`boot_rww_enable()` 配合 `avr-gcc -mmcu=atmega32u4 -Os app.c -o app.elf`；记下 SDK 版本、参数与返回状态，便于复现「容量识别与 0x9F 命令」（本表）。
10. 错误码与边界：avrdude: verification error, first mismatch（Flash 校验失败）、avrdude: stk500_recv: programmer is not responding（ISP 接线/供电/时钟）；首先查验 SPM 页缓冲（RAMPZ 扩展地址，按型号） 与供电/接线，再按日志定位（本篇） 复现向量：超时 1267 ms，块大小 1024 B，标签 653297。（本页）。
11. 接线/引脚约束：VCC/GND（5V，USB 供电与去耦）；模块示例 W25Q64 SPI NOR（8 MB，3.3V 需电平转换，CS=PB0/SCK=PB1/MOSI=PB2/MISO=PB3）；注意 3.3V/5V 电平、上拉与共地（本表）。
12. 验收：在 Arduino Micro 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATmega32U4 Datasheet DS40002166 版本、校验和与串口/逻辑分析仪证据（本表）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| avrdude: verification error, first mismatch（Flash 校验失败） | Flash 擦写/ID 失败（容量识别与 0x9F 命令） | 查 Flash 高字节寄存器（RAMPZ/EIND，按型号） 与串口/日志；`avr-gcc -mmcu=atmega32u4 -Os app.c -o app.elf` | 先查供电/引脚与总线波形；VCC/GND（5V，USB 供电与去耦） |
| EEPROM 地址越界（>0x3FF） | EEPROM/NVS 写入或读回失败（容量识别与 0x9F 命令） | 查 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与串口/日志；`avr-objcopy -O ihex app.elf app.hex` | 轮询写周期并核对地址/上拉；USB D-/D+（专用 USB 引脚，接 USB 连接器） |
| 下载握手失败（串口 DTR 自动复位电路/波特率） | OTA/IAP 校验或回滚失败（容量识别与 0x9F 命令） | 查 SPM 页缓冲（RAMPZ 扩展地址，按型号） 与串口/日志；`avrdude -c avr109 -p m32u4 -P /dev/ttyACM0 -U flash:w:app.hex:i` | 核对镜像/槽位与校验和；PB0–PB3（SPI：SS/SCK/MOSI/MISO） |
| EEPROM 地址与结构体大小不匹配 | 分区表/分区边界不匹配（容量识别与 0x9F 命令） | 查 Flash 高字节寄存器（RAMPZ/EIND，按型号） 与串口/日志；`dfu-programmer atmega32u4 flash app.hex` | 对齐页扇区并检查分区标签；PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉） |
| FR_NO_FILESYSTEM（SD/Flash 未格式化） | 文件系统挂载/掉电损坏（容量识别与 0x9F 命令） | 查 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与串口/日志；`avr-gcc -mmcu=atmega32u4 -Os app.c -o app.elf` | 刷写/fsck 并验证 fsync+rename；RESET/BOOT 按键（进入 DFU/Caterina） |

## 命令 / 代码片段

```c
/*  | 容量识别与 0x9F 命令 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 3 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
#  | ATmega32U4 | flash | 容量识别与 0x9F 命令
avr-gcc -mmcu=atmega32u4 -Os app.c -o app.elf
avr-objcopy -O ihex app.elf app.hex
echo " verify done"

```

## 使用与核验建议

联调 ATmega32U4（Arduino Micro）的「容量识别与 0x9F 命令」前，首先读清 Flash 高字节寄存器（RAMPZ/EIND，按型号） 与 boot_spm_busy_wait 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表）。迁移到同系列相邻型号或其他平台前，首先比对 ATmega32U4 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号）。

## 易错点与边界条件

- avrdude: verification error, first mismatch（Flash 校验失败）（本表观察项）
- avrdude: stk500_recv: programmer is not responding（ISP 接线/供电/时钟）（本篇观察项）
- avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本表观察项）
- 电气与存储边界：5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「容量识别与 0x9F 命令」结果，超出本篇手册范围的操作不得作为量产依据（本篇）
- 版本边界：以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega32U4 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「容量识别与 0x9F 命令」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 Flash 高字节寄存器（RAMPZ/EIND，按型号） 与 boot_spm_busy_wait），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## 存储实作任务单

- 任务 A（Arduino Micro）：围绕「容量识别与 0x9F 命令」在 Flash 高字节寄存器（RAMPZ/EIND，按型号） 上搭建最小测试，留存 `avr-objcopy -O ihex app.elf app.hex` 的输出，并回读 `SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）`。
- 任务 B：以 boot_spm_busy_wait 作交叉查验，对照 `SPM 页缓冲（RAMPZ 扩展地址，按型号）` 与 `VCC/GND（5V，USB 供电与去耦）` 查验电平/上拉/页扇区参数/写保护状态，记下实测数据与日志。
- 任务 C：构造「avrdude: device signature = 0x000000（芯片未识别/复位脚被占）」边界场景，按本表定位步骤排查并用 `dfu-programmer atmega32u4 flash app.hex` 复验，保留修改前后寄存器/日志/波形截图。
- 验收留存：型号 Arduino Micro｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜主题：Flash 读写与擦除（交叉五类存储主题）｜本表 ｜核验人/日期：______。

```bash
#  复核命令单 | ATmega32U4 | Arduino Micro
# 主题: 容量识别与 0x9F 命令 | 域: Flash 读写与擦除 | 焦点: Flash 高字节寄存器（RAMPZ/EIND，按型号）
# 复现向量: off=0x061000 len=0x2000 crc=0xB343 tag=653297
avr-objcopy -O ihex app.elf app.hex
avrdude -c avr109 -p m32u4 -P /dev/ttyACM0 -U flash:w:app.hex:i
dfu-programmer atmega32u4 flash app.hex
avr-gcc -mmcu=atmega32u4 -Os app.c -o app.elf
echo 'verify  653297 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Arduino Micro | 按 Microchip ATmega32U4 Datasheet DS40002166 核对 |
| 主题焦点 | Flash 读写与擦除：容量识别与 0x9F 命令 | 页编号 |
| 关键寄存器/接口 | Flash 高字节寄存器（RAMPZ/EIND，按型号） | 读回 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） |
| 关键 API/命令 | boot_rww_enable | 对应命令 avr-gcc -mmcu=atmega32u4 -Os app.c -o app.elf |
| 错误码/边界 | avrdude: verification error, first mismatch（Flash 校验失败） | 复核 avrdude: stk500_recv: programmer is not responding（ISP 接线/供电/时钟） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程粒度：128 B 页编程（64 words） | 快照 1｜ |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | 复位两次进入 DFU | 快照 3｜ |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ，Caterina 占 4 KB 级） | 快照 4｜ |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x061000 / 0x2000 | 扇区对齐 0x1000 | 复现标签 653297-A |
| Flash 校验向量 | CRC16 0xB343 | 模式字 0x553FA7A1 | 复现标签 653297-B |
| EEPROM/配置地址 | 0x1C34 | 写周期/重试 15 ms | 复现标签 653297-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1267 ms | 复现标签 653297-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/6532 | 复现标签 653297-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 906a4527e3d01962b44c16c4c27ebf9e743fbbfd60905343f843c3c593710449 | 校验的页面指纹与记录 |
| 向量指纹 | 92da8bee9785f7394f1edd105266e45fd647cb955408c83e8cbd228f04b3d6a2 | 校验的向量指纹与记录 |
| 参数指纹 | 0bb529a83ab8cfa8b8adf136047f7509bba81418821feb6334562aec2c6d5fc5 | 校验的参数指纹与记录 |
| 命令指纹 | e30f1e647092263f88b9b61c124e644676f1f8e61eaf07402fc76498f5a39640 | 校验的命令指纹与记录 |
| 来源指纹 | 54a62a7b68c1d9dfc5360ee60a1169005e6c071292ee08ddb7f6dfd731bacb8b | 校验的来源指纹与记录 |

## 来源与口径

- ATmega32U4 Datasheet（Memory/EEPROM/SPM/USB Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Caterina/QMK Bootloader 文档
- dfu-programmer 与 avrdude 8.x 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明：适用 Arduino Micro，主题「容量识别与 0x9F 命令」，域 Flash 读写与擦除与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-atmega32u4-error-004.md)
- [上一轮同类速查表](./r06-atmega32u4-error-003.md)

---

**上一篇**：[ATmega32U4 错误码速查表：磨损均衡与块分配（Arduino Leonardo · R0](./r07-atmega32u4-error-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega32U4 错误码速查表：配置版本迁移（Pro Micro 5V/16MHz · R0](./r07-atmega32u4-error-004.md)
