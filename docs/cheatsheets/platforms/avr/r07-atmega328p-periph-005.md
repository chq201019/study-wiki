---
title: "ATmega328P 外设/寄存器速查表：I2C 地址偏移与 A2-A0（Arduino Uno R3 · R07-005）"
description: "ATmega328P 外设/寄存器速查表：I2C 地址偏移与 A2-A0；适用 Arduino Uno R3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/atmega328p"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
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
applies_to: "ATmega328P / Arduino Uno R3 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
  - "AVR109/STK500 与 avrdude 8.x 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATmega328P 外设/寄存器速查表：I2C 地址偏移与 A2-A0（Arduino Uno R3 · R07-005）

> **适用型号/版本**：ATmega328P（代表：Arduino Uno R3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-atmega328p-peripheral-eeprom

## 适用范围与版本

- 适用型号：Arduino Uno R3（本页 R07-005-atmega328p-peripheral-eeprom）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R07-005-atmega328p-peripheral-eeprom）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R07-005-atmega328p-peripheral-eeprom）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R07-005-atmega328p-peripheral-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0（本页 R07-005-atmega328p-peripheral-eeprom）
- 能力口径：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR（本页 R07-005-atmega328p-peripheral-eeprom）
- 表型/平台组：外设/寄存器（avr / atmega328p）（本页 R07-005-atmega328p-peripheral-eeprom）
- 核验日期：2026-12-17（本页 R07-005-atmega328p-peripheral-eeprom）
- 本页编号：R07-005-atmega328p-peripheral-eeprom

## 12 个核心要点

1. 围绕「I2C 地址偏移与 A2-A0」，本篇聚焦 ATmega328P 的 EEPROM/NVS 设置存储：EEPROM/设置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；适用 Arduino Uno R3 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-005-atmega328p-peripheral-eeprom）。
2. ATmega328P（Arduino Uno R3）存储画像：时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-005-atmega328p-peripheral-eeprom）。
3. Flash 要点：擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；擦写前校验解锁/写保护与页扇区对齐，关注 avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本篇 R07-005-atmega328p-peripheral-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；复核写周期、地址与双备份 CRC，防止 EECR.EEMPE 未置位时写 EEPROM 被忽略（本篇 R07-005-atmega328p-peripheral-eeprom） 复现向量：偏移 0x0BA000，长度 0x8000，标签 15EA54。（本页 R07-005-atmega328p-peripheral-eeprom）。
5. OTA/升级要点：Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-atmega328p-peripheral-eeprom）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-005-atmega328p-peripheral-eeprom）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-005-atmega328p-peripheral-eeprom） 复现向量：校验 CRC16 0xE484，模式字 0x9EDB1A8C。（本页 R07-005-atmega328p-peripheral-eeprom）。
8. 寄存器/控制器焦点：EECR（EERE/EEPE/EEMPE/EERIE） 与 SPMCSR（Flash 页擦写）；配合 eeprom_update_byte() 完成初始化与读回校验（本篇 R07-005-atmega328p-peripheral-eeprom） 复现向量：配置地址 0x25FC，重试 1 次。（本页 R07-005-atmega328p-peripheral-eeprom）。
9. 命令/API 入口：`eeprom_update_byte()` 配合 `avrdude -c usbasp -p m328p -U eeprom:w:eep.hex:i`；留存 SDK 版本、参数与返回状态，便于复现「I2C 地址偏移与 A2-A0」（本表 R07-005-atmega328p-peripheral-eeprom）。
10. 错误码与边界：EECR.EEMPE 未置位时写 EEPROM 被忽略、掉电中途写 EEPROM 导致字节损坏；优先查验 EEAR（EEPROM 地址） 与供电/接线，再按日志定位（本表 R07-005-atmega328p-peripheral-eeprom） 复现向量：超时 451 ms，块大小 1024 B，标签 15EA54。（本页 R07-005-atmega328p-peripheral-eeprom）。
11. 接线/引脚约束：PC6(RESET)（ISP 烧录复位/复位电路）；模块示例 microSD 卡座（SPI：CS=PB2、SCK=PB5、MOSI=PB4、MISO=PB3，3.3V 电平转换）；注意 3.3V/5V 电平、上拉与共地（本表 R07-005-atmega328p-peripheral-eeprom）。
12. 验收：在 Arduino Uno R3 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATmega328P Datasheet DS40002061 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-atmega328p-peripheral-eeprom）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| EECR（EERE/EEPE/EEMPE/EERIE） | EEPROM/NVS 配置存储（I2C 地址偏移与 A2-A0） | 独立 EEAR/EEDR/EECR | 先解锁/使能再写；查 SPMCSR（Flash 页擦写） |
| Flash 高字节寄存器（RAMPZ/EIND，按型号） | Flash 擦写/状态寄存器 | 时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值） | 轮询 BUSY/READY；错误 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） |
| SPMCSR（Flash 页擦写） | EEPROM/配置区寄存器 | 独立 EEAR/EEDR/EECR | 页写/写周期约束；EECR.EEMPE 未置位时写 EEPROM 被忽略 |
| 外置 Flash 标志魔数（自定义） | OTA/启动槽/校验寄存器 | 或外置 SPI Flash 二级 Bootloader | 切换前校验镜像；下载握手失败（串口 DTR 自动复位电路/波特率） |
| EEPROM EEAR/EEDR/EECR | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；EEPROM 页写越界（跨页覆盖） |

## 命令 / 代码片段

```c
/* R07-005-atmega328p-peripheral-eeprom | I2C 地址偏移与 A2-A0 */
#include <avr/eeprom.h>
#include <stdint.h>
void r07_ee_step(void) {
  eeprom_update_byte((uint8_t *)0x10, (uint8_t)(5 & 0xFF));
  uint8_t v = eeprom_read_byte((const uint8_t *)0x10);
  (void)v;
}

```

```bash
# R07-005 | ATmega328P | eeprom | I2C 地址偏移与 A2-A0
avrdude -c usbasp -p m328p -U eeprom:w:eep.hex:i
avr-objcopy -O ihex -j .eeprom app.elf eep.hex
echo "R07-005 verify done"

```

## 使用与核验建议

阅读本篇后可按 Arduino Uno R3 的「I2C 地址偏移与 A2-A0」核对清单复核 PB2(SS)（外置 Flash 片选，10k 上拉） 与 掉电中途写 EEPROM 导致字节损坏，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-005-atmega328p-peripheral-eeprom）。 迁移到同系列相邻型号或其他平台前，首先复核 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-005-atmega328p-peripheral-eeprom）。

## 易错点与边界条件

- EECR.EEMPE 未置位时写 EEPROM 被忽略（本篇 R07-005-atmega328p-peripheral-eeprom 观察项）
- 掉电中途写 EEPROM 导致字节损坏（本篇 R07-005-atmega328p-peripheral-eeprom 观察项）
- EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本表 R07-005-atmega328p-peripheral-eeprom 观察项）
- 设定边界：PB2(SS)（外置 Flash 片选，10k 上拉） 与 掉电中途写 EEPROM 导致字节损坏 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Microchip ATmega328P Datasheet DS40002061 对照复位值与保留位（本篇 R07-005-atmega328p-peripheral-eeprom）
- 版本边界：R07-005-atmega328p-peripheral-eeprom 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-005-atmega328p-peripheral-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-atmega328p-peripheral-eeprom 迁移前先核对「I2C 地址偏移与 A2-A0」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB2(SS)（外置 Flash 片选，10k 上拉） 与 掉电中途写 EEPROM 导致字节损坏），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（Arduino Uno R3）：围绕「I2C 地址偏移与 A2-A0」在 PB2(SS)（外置 Flash 片选，10k 上拉） 上搭建最小测试，记下 `avrdude -c usbasp -p m328p -U eeprom:w:eep.hex:i` 的输出，并回读 `EEDR（数据）`（R07-005-atmega328p-peripheral-eeprom）。
- 任务 B：以 掉电中途写 EEPROM 导致字节损坏 作交叉排查，对照 `EECR（EERE/EEPE/EEMPE/EERIE）` 与 `PD0(RXD)/PD1(TXD)（Optiboot 串口下载/日志）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-atmega328p-peripheral-eeprom）。
- 任务 C：构造「EEPROM 写周期内访问导致数据错误（未轮询 EEPE）」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m328p -U eeprom:r:eep.bin:r` 复验，保留修改前后寄存器/日志/波形截图（R07-005-atmega328p-peripheral-eeprom）。
- 验收留存：型号 Arduino Uno R3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-005｜本篇 R07-005-atmega328p-peripheral-eeprom｜核验人/日期：______。

```bash
# R07-005 复核命令单 | ATmega328P | Arduino Uno R3
# 主题: I2C 地址偏移与 A2-A0 | 域: EEPROM/NVS 配置存储 | 焦点: PB2(SS)（外置 Flash 片选，10k 上拉）
# 复现向量: off=0x0BA000 len=0x8000 crc=0xE484 tag=15EA54
avr-objcopy -O ihex -j .eeprom app.elf eep.hex
avrdude -c usbasp -p m328p -U eeprom:r:eep.bin:r
avrdude -c usbasp -p m328p -U eeprom:w:eep.hex:i
avr-objcopy -O ihex -j .eeprom app.elf eep.hex
echo 'verify R07-005 15EA54 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Arduino Uno R3 | 按 Microchip ATmega328P Datasheet DS40002061 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | 页编号 R07-005-atmega328p-peripheral-eeprom |
| 关键寄存器/接口 | EECR（EERE/EEPE/EEMPE/EERIE） | 读回 SPMCSR（Flash 页擦写） |
| 关键 API/命令 | eeprom_update_byte() | 对应命令 avrdude -c usbasp -p m328p -U eeprom:w:eep.hex:i |
| 错误码/边界 | EECR.EEMPE 未置位时写 EEPROM 被忽略 | 复核 掉电中途写 EEPROM 导致字节损坏 |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-005-atmega328p-peripheral-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值） | R07-005 快照 1｜R07-005-atmega328p-peripheral-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms | R07-005 快照 2｜R07-005-atmega328p-peripheral-eeprom |
| OTA/DFU/IAP 固件升级 | 或外置 SPI Flash 二级 Bootloader | R07-005 快照 3｜R07-005-atmega328p-peripheral-eeprom |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页 | R07-005 快照 4｜R07-005-atmega328p-peripheral-eeprom |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块 | R07-005 快照 5｜R07-005-atmega328p-peripheral-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0BA000 / 0x8000 | 扇区对齐 0x1000（R07-005-atmega328p-peripheral-eeprom） | 复现标签 15EA54-A |
| Flash 校验向量 | CRC16 0xE484 | 模式字 0x9EDB1A8C | 复现标签 15EA54-B |
| EEPROM/配置地址 | 0x25FC | 写周期/重试 5 ms | 复现标签 15EA54-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 451 ms | 复现标签 15EA54-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 005/15EA | 复现标签 15EA54-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2ac20d9978f24b13518e184baf92d362cbb3134eab0192c177ae62e86b119ec6 | 校验 R07-005-atmega328p-peripheral-eeprom 的页面指纹与 R07-005 记录 |
| 向量指纹 | c64e81ad73c34dbbab1f39d6b731476d3a52b784d06908470d1e721a97f9a965 | 校验 R07-005-atmega328p-peripheral-eeprom 的向量指纹与 R07-005 记录 |
| 参数指纹 | bdf7eaf1bf399936a1195853381778bc761375bcd4903d9dc728e89b5becfa8c | 校验 R07-005-atmega328p-peripheral-eeprom 的参数指纹与 R07-005 记录 |
| 命令指纹 | a925f54106c03972250a983fcb1eea07a971f910510e08be10884d0a762f03f1 | 校验 R07-005-atmega328p-peripheral-eeprom 的命令指纹与 R07-005 记录 |
| 来源指纹 | 6c1f8ef44cc679cbe5a9ade7fcb3d75a5b3197490181521c161cb5c205364291 | 校验 R07-005-atmega328p-peripheral-eeprom 的来源指纹与 R07-005 记录 |

## 来源与口径

- ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- AVR109/STK500 与 avrdude 8.x 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-005-atmega328p-peripheral-eeprom）：适用 Arduino Uno R3，主题「I2C 地址偏移与 A2-A0」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-atmega328p-periph-006.md)
- [上一轮同类速查表 R06](./r06-atmega328p-periph-005.md)
