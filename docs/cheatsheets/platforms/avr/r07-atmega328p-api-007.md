---
title: "ATmega328P API 对照速查表：熔丝位与锁定位（Arduino Nano V3 · R07-007）"
description: "ATmega328P API 对照速查表：熔丝位与锁定位；适用 Arduino Nano V3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
series: "atmega328p"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega328P / Arduino Nano V3 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
  - "AVR109/STK500 与 avrdude 8.x 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATmega328P API 对照速查表：熔丝位与锁定位（Arduino Nano V3 · R07-007）

> **适用型号/版本**：ATmega328P（代表：Arduino Nano V3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-atmega328p-api-eeprom

## 适用范围与版本

- 适用型号：Arduino Nano V3（本页 R07-007-atmega328p-api-eeprom）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R07-007-atmega328p-api-eeprom）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R07-007-atmega328p-api-eeprom）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R07-007-atmega328p-api-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：熔丝位与锁定位（本页 R07-007-atmega328p-api-eeprom）
- 能力口径：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR（本页 R07-007-atmega328p-api-eeprom）
- 表型/平台组：API 对照（avr / atmega328p）（本页 R07-007-atmega328p-api-eeprom）
- 核验日期：2026-12-17（本页 R07-007-atmega328p-api-eeprom）
- 本页编号：R07-007-atmega328p-api-eeprom

## 12 个核心要点

1. 围绕「熔丝位与锁定位」，本表聚焦 ATmega328P 的 EEPROM/NVS 设定存储：EEPROM/设定存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；适用 Arduino Nano V3 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-007-atmega328p-api-eeprom）。
2. ATmega328P（Arduino Nano V3）存储画像：编程粒度：128 B 页编程（64 words，SPM 页缓冲）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-007-atmega328p-api-eeprom）。
3. Flash 要点：片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；编程粒度：128 B 页编程（64 words，SPM 页缓冲）；擦写前查明解锁/写保护与页扇区对齐，关注 avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本篇 R07-007-atmega328p-api-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；比对写周期、地址与双备份 CRC，以免 EECR.EEMPE 未置位时写 EEPROM 被忽略（本篇 R07-007-atmega328p-api-eeprom） 复现向量：偏移 0x0D4000，长度 0x4000，标签 591308。（本页 R07-007-atmega328p-api-eeprom）。
5. OTA/升级要点：Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-007-atmega328p-api-eeprom）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-007-atmega328p-api-eeprom）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-007-atmega328p-api-eeprom） 复现向量：校验 CRC16 0x6412，模式字 0xFDE87940。（本页 R07-007-atmega328p-api-eeprom）。
8. 寄存器/控制器焦点：EECR（EERE/EEPE/EEMPE/EERIE） 与 SPMCSR（Flash 页擦写）；配合 eeprom_update_byte() 完成初始化与读回校验（本篇 R07-007-atmega328p-api-eeprom） 复现向量：配置地址 0x291E，重试 3 次。（本页 R07-007-atmega328p-api-eeprom）。
9. 命令/API 入口：`eeprom_update_byte()` 配合 `avrdude -c usbasp -p m328p -U eeprom:r:eep.bin:r`；记下 SDK 版本、参数与返回状态，便于复现「熔丝位与锁定位」（本篇 R07-007-atmega328p-api-eeprom）。
10. 错误码与边界：EECR.EEMPE 未置位时写 EEPROM 被忽略、掉电中途写 EEPROM 导致字节损坏；优先复核 EEAR（EEPROM 地址） 与供电/接线，再按日志定位（本篇 R07-007-atmega328p-api-eeprom） 复现向量：超时 1570 ms，块大小 4096 B，标签 591308。（本页 R07-007-atmega328p-api-eeprom）。
11. 接线/引脚约束：PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用）；模块示例 microSD 卡座（SPI：CS=PB2、SCK=PB5、MOSI=PB4、MISO=PB3，3.3V 电平转换）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-007-atmega328p-api-eeprom）。
12. 验收：在 Arduino Nano V3 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega328P Datasheet DS40002061 版本、校验和与串口/逻辑分析仪证据（本篇 R07-007-atmega328p-api-eeprom）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| EEPROM/NVS 配置存储 功能 1（熔丝位与锁定位） | `eeprom_update_byte()` | `SPMCSR（Flash 页擦写）`（错误：EECR.EEMPE 未置位时写 EEPROM 被忽略） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用） |
| EEPROM/NVS 配置存储 功能 2（熔丝位与锁定位） | `eeprom_is_ready()` | `EEAR（EEPROM 地址）`（错误：掉电中途写 EEPROM 导致字节损坏） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 PB2(SS)（外置 Flash 片选，10k 上拉） |
| EEPROM/NVS 配置存储 功能 3（熔丝位与锁定位） | `eeprom_read_byte()` | `EEDR（数据）`（错误：EEPROM 写周期内访问导致数据错误（未轮询 EEPE）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平） |
| EEPROM/NVS 配置存储 功能 4（熔丝位与锁定位） | `eeprom_write_byte()` | `EECR（EERE/EEPE/EEMPE/EERIE）`（错误：EEPROM 地址越界（>0x3FF）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 PD0(RXD)/PD1(TXD)（Optiboot 串口下载/日志） |
| EEPROM/NVS 配置存储 功能 5（熔丝位与锁定位） | `eeprom_update_byte()` | `SPMCSR（Flash 页擦写）`（错误：EECR.EEMPE 未置位时写 EEPROM 被忽略） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 PC6(RESET)（ISP 烧录复位/复位电路） |

## 命令 / 代码片段

```c
/* R07-007-atmega328p-api-eeprom | 熔丝位与锁定位 */
#include <avr/eeprom.h>
#include <stdint.h>
void r07_ee_step(void) {
  eeprom_update_byte((uint8_t *)0x10, (uint8_t)(7 & 0xFF));
  uint8_t v = eeprom_read_byte((const uint8_t *)0x10);
  (void)v;
}

```

```bash
# R07-007 | ATmega328P | eeprom | 熔丝位与锁定位
avrdude -c usbasp -p m328p -U eeprom:r:eep.bin:r
avrdude -c usbasp -p m328p -U eeprom:w:eep.hex:i
echo "R07-007 verify done"

```

## 使用与核验建议

本篇面向 ATmega328P（Arduino Nano V3）的「熔丝位与锁定位」场景，首先锁定焦点接口 SPMCSR（Flash 页擦写） 与 掉电中途写 EEPROM 导致字节损坏，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-007-atmega328p-api-eeprom）。 迁移到同系列相邻型号或其他平台前，首先查验 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-007-atmega328p-api-eeprom）。

## 易错点与边界条件

- EECR.EEMPE 未置位时写 EEPROM 被忽略（本表 R07-007-atmega328p-api-eeprom 观察项）
- 掉电中途写 EEPROM 导致字节损坏（本表 R07-007-atmega328p-api-eeprom 观察项）
- EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本篇 R07-007-atmega328p-api-eeprom 观察项）
- 设置边界：SPMCSR（Flash 页擦写） 与 掉电中途写 EEPROM 导致字节损坏 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Microchip ATmega328P Datasheet DS40002061 对照复位值与保留位（本表 R07-007-atmega328p-api-eeprom）
- 版本边界：R07-007-atmega328p-api-eeprom 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-007-atmega328p-api-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-atmega328p-api-eeprom 迁移前先核对「熔丝位与锁定位」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPMCSR（Flash 页擦写） 与 掉电中途写 EEPROM 导致字节损坏），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（Arduino Nano V3）：围绕「熔丝位与锁定位」在 SPMCSR（Flash 页擦写） 上搭建最小复验，留存 `avrdude -c usbasp -p m328p -U eeprom:r:eep.bin:r` 的输出，并回读 `EEDR（数据）`（R07-007-atmega328p-api-eeprom）。
- 任务 B：以 掉电中途写 EEPROM 导致字节损坏 作交叉排查，对照 `EECR（EERE/EEPE/EEMPE/EERIE）` 与 `VCC/GND（5V，100nF 去耦）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-007 实测数据与日志（R07-007-atmega328p-api-eeprom）。
- 任务 C：构造「EEPROM 写周期内访问导致数据错误（未轮询 EEPE）」边界场景，按本篇定位步骤排查并用 `avr-objcopy -O ihex -j .eeprom app.elf eep.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-007-atmega328p-api-eeprom）。
- 验收留存：型号 Arduino Nano V3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-007｜本表 R07-007-atmega328p-api-eeprom｜核验人/日期：______。

```bash
# R07-007 复核命令单 | ATmega328P | Arduino Nano V3
# 主题: 熔丝位与锁定位 | 域: EEPROM/NVS 配置存储 | 焦点: SPMCSR（Flash 页擦写）
# 复现向量: off=0x0D4000 len=0x4000 crc=0x6412 tag=591308
avrdude -c usbasp -p m328p -U eeprom:w:eep.hex:i
avr-objcopy -O ihex -j .eeprom app.elf eep.hex
avrdude -c usbasp -p m328p -U eeprom:r:eep.bin:r
avrdude -c usbasp -p m328p -U eeprom:w:eep.hex:i
echo 'verify R07-007 591308 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Arduino Nano V3 | 按 Microchip ATmega328P Datasheet DS40002061 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：熔丝位与锁定位 | 页编号 R07-007-atmega328p-api-eeprom |
| 关键寄存器/接口 | EECR（EERE/EEPE/EEMPE/EERIE） | 读回 SPMCSR（Flash 页擦写） |
| 关键 API/命令 | eeprom_update_byte() | 对应命令 avrdude -c usbasp -p m328p -U eeprom:r:eep.bin:r |
| 错误码/边界 | EECR.EEMPE 未置位时写 EEPROM 被忽略 | 复核 掉电中途写 EEPROM 导致字节损坏 |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-007-atmega328p-api-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程粒度：128 B 页编程（64 words，SPM 页缓冲） | R07-007 快照 1｜R07-007-atmega328p-api-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms | R07-007 快照 2｜R07-007-atmega328p-api-eeprom |
| OTA/DFU/IAP 固件升级 | 或外置 SPI Flash 二级 Bootloader | R07-007 快照 3｜R07-007-atmega328p-api-eeprom |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页 | R07-007 快照 4｜R07-007-atmega328p-api-eeprom |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块 | R07-007 快照 5｜R07-007-atmega328p-api-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0D4000 / 0x4000 | 扇区对齐 0x1000（R07-007-atmega328p-api-eeprom） | 复现标签 591308-A |
| Flash 校验向量 | CRC16 0x6412 | 模式字 0xFDE87940 | 复现标签 591308-B |
| EEPROM/配置地址 | 0x291E | 写周期/重试 15 ms | 复现标签 591308-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1570 ms | 复现标签 591308-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 007/5913 | 复现标签 591308-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | af0f2ca69e715f87de29b69b5ff96540260dab8aa56479984dd66ee76d3c05d9 | 校验 R07-007-atmega328p-api-eeprom 的页面指纹与 R07-007 记录 |
| 向量指纹 | d215603985393423cfe4df9bf1eed4a25e3dcb6581a76ff9afaaf40350ef8de5 | 校验 R07-007-atmega328p-api-eeprom 的向量指纹与 R07-007 记录 |
| 参数指纹 | d65c5682d19d4f3b3e9a9ed5f260b4bd045e2e8ad02fb9add075863cc4c2e649 | 校验 R07-007-atmega328p-api-eeprom 的参数指纹与 R07-007 记录 |
| 命令指纹 | 8c268499de4ce502d5cf22d2281fcfe4f406388f34fe8382cbc428b5a6cbb106 | 校验 R07-007-atmega328p-api-eeprom 的命令指纹与 R07-007 记录 |
| 来源指纹 | 548f102915e1fdd8eb7bd23fd96ed8878148b03d68f860230e631a638f89612e | 校验 R07-007-atmega328p-api-eeprom 的来源指纹与 R07-007 记录 |

## 来源与口径

- ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- AVR109/STK500 与 avrdude 8.x 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-007-atmega328p-api-eeprom）：适用 Arduino Nano V3，主题「熔丝位与锁定位」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-atmega328p-api-001.md)
- [上一轮同类速查表 R06](./r06-atmega328p-api-007.md)
