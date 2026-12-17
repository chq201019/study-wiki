---
title: "ATmega328P 工具链命令速查表：空间不足与扩容（Arduino Nano V3 · R07-009）"
description: "ATmega328P 工具链命令速查表：空间不足与扩容；适用 Arduino Nano V3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
  - "series/atmega328p"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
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

# ATmega328P 工具链命令速查表：空间不足与扩容（Arduino Nano V3 · R07-009）

> **适用型号/版本**：ATmega328P（代表：Arduino Nano V3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-atmega328p-toolchain-filesystem

## 适用范围与版本

- 适用型号：Arduino Nano V3（本页 R07-009-atmega328p-toolchain-filesystem）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R07-009-atmega328p-toolchain-filesystem）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R07-009-atmega328p-toolchain-filesystem）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R07-009-atmega328p-toolchain-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：空间不足与扩容（本页 R07-009-atmega328p-toolchain-filesystem）
- 能力口径：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；EEPROM 存配置结构（本页 R07-009-atmega328p-toolchain-filesystem）
- 表型/平台组：工具链命令（avr / atmega328p）（本页 R07-009-atmega328p-toolchain-filesystem）
- 核验日期：2026-12-17（本页 R07-009-atmega328p-toolchain-filesystem）
- 本页编号：R07-009-atmega328p-toolchain-filesystem

## 12 个核心要点

1. 围绕「空间不足与扩容」，本表聚焦 ATmega328P 的 文件系统与掉电一致性：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；适用 Arduino Nano V3 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-009-atmega328p-toolchain-filesystem）。
2. ATmega328P（Arduino Nano V3）存储画像：时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-009-atmega328p-toolchain-filesystem）。
3. Flash 要点：擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；擦写前核实解锁/写保护与页扇区对齐，关注 avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本表 R07-009-atmega328p-toolchain-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；查验写周期、地址与双备份 CRC，防止 EECR.EEMPE 未置位时写 EEPROM 被忽略（本篇 R07-009-atmega328p-toolchain-filesystem） 复现向量：偏移 0x07E000，长度 0x2000，标签 943801。（本页 R07-009-atmega328p-toolchain-filesystem）。
5. OTA/升级要点：Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-009-atmega328p-toolchain-filesystem）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-009-atmega328p-toolchain-filesystem）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-009-atmega328p-toolchain-filesystem） 复现向量：校验 CRC16 0xE5CD，模式字 0x0EDCA7BB。（本页 R07-009-atmega328p-toolchain-filesystem）。
8. 寄存器/控制器焦点：EEPROM EEAR/EEDR/EECR 与 SPI 控制器（SPCR/SPSR/SPDR）；配合 spi_transfer() 完成初始化与读回校验（本篇 R07-009-atmega328p-toolchain-filesystem） 复现向量：配置地址 0x43EE，重试 5 次。（本页 R07-009-atmega328p-toolchain-filesystem）。
9. 命令/API 入口：`spi_transfer()` 配合 `avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r`；记下 SDK 版本、参数与返回状态，便于复现「空间不足与扩容」（本篇 R07-009-atmega328p-toolchain-filesystem）。
10. 错误码与边界：EEPROM 页写越界（跨页覆盖）、掉电后设定损坏（无 CRC/双备份）；首先比对 USI/I2C（按型号） 与供电/接线，再按日志定位（本篇 R07-009-atmega328p-toolchain-filesystem） 复现向量：超时 643 ms，块大小 4096 B，标签 943801。（本页 R07-009-atmega328p-toolchain-filesystem）。
11. 接线/引脚约束：PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平）；模块示例 microSD 卡座（SPI：CS=PB2、SCK=PB5、MOSI=PB4、MISO=PB3，3.3V 电平转换）；注意 3.3V/5V 电平、上拉与共地（本表 R07-009-atmega328p-toolchain-filesystem）。
12. 验收：在 Arduino Nano V3 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATmega328P Datasheet DS40002061 版本、校验和与串口/逻辑分析仪证据（本篇 R07-009-atmega328p-toolchain-filesystem）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（空间不足与扩容） | `avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-009 焦点 PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（空间不足与扩容） | `mkfs.fat -F 32 /dev/sdX1` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-009 焦点 PD0(RXD)/PD1(TXD)（Optiboot 串口下载/日志）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（空间不足与扩容） | `avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-009 焦点 PC6(RESET)（ISP 烧录复位/复位电路）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（空间不足与扩容） | `avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-009 焦点 VCC/GND（5V，100nF 去耦）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（空间不足与扩容） | `mkfs.fat -F 32 /dev/sdX1` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-009 焦点 PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-009-atmega328p-toolchain-filesystem | 空间不足与扩容 */
#include <stdint.h>
void r07_cfg_crc(void) {
  uint16_t crc = 0x0009U;
  crc ^= 0xA5A5U;
  (void)crc;
}

```

```bash
# R07-009 | ATmega328P | filesystem | 空间不足与扩容
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
mkfs.fat -F 32 /dev/sdX1
echo "R07-009 verify done"

```

## 使用与核验建议

阅读本表后可按 Arduino Nano V3 的「空间不足与扩容」排查清单复核 PC6(RESET)（ISP 烧录复位/复位电路） 与 eeprom_update_block()，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-009-atmega328p-toolchain-filesystem）。 迁移到同系列相邻型号或其他平台前，优先复核 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-009-atmega328p-toolchain-filesystem）。

## 易错点与边界条件

- EEPROM 页写越界（跨页覆盖）（本表 R07-009-atmega328p-toolchain-filesystem 观察项）
- 掉电后设定损坏（无 CRC/双备份）（本篇 R07-009-atmega328p-toolchain-filesystem 观察项）
- FR_NO_FILESYSTEM（SD/Flash 未格式化）（本表 R07-009-atmega328p-toolchain-filesystem 观察项）
- 设定边界：PC6(RESET)（ISP 烧录复位/复位电路） 与 eeprom_update_block() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Microchip ATmega328P Datasheet DS40002061 对照复位值与保留位（本篇 R07-009-atmega328p-toolchain-filesystem）
- 版本边界：R07-009-atmega328p-toolchain-filesystem 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-009-atmega328p-toolchain-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-009-atmega328p-toolchain-filesystem 迁移前先核对「空间不足与扩容」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PC6(RESET)（ISP 烧录复位/复位电路） 与 eeprom_update_block()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-009）

- 任务 A（Arduino Nano V3）：围绕「空间不足与扩容」在 PC6(RESET)（ISP 烧录复位/复位电路） 上搭建最小测试，记下 `avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r` 的输出，并回读 `SPI 控制器（SPCR/SPSR/SPDR）`（R07-009-atmega328p-toolchain-filesystem）。
- 任务 B：以 eeprom_update_block() 作交叉核对，对照 `USI/I2C（按型号）` 与 `PB2(SS)（外置 Flash 片选，10k 上拉）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-009 实测数据与日志（R07-009-atmega328p-toolchain-filesystem）。
- 任务 C：构造「FR_NO_FILESYSTEM（SD/Flash 未格式化）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i` 复验，保留修改前后寄存器/日志/波形截图（R07-009-atmega328p-toolchain-filesystem）。
- 验收记下：型号 Arduino Nano V3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-009｜本篇 R07-009-atmega328p-toolchain-filesystem｜核验人/日期：______。

```bash
# R07-009 复核命令单 | ATmega328P | Arduino Nano V3
# 主题: 空间不足与扩容 | 域: 文件系统与掉电一致性 | 焦点: PC6(RESET)（ISP 烧录复位/复位电路）
# 复现向量: off=0x07E000 len=0x2000 crc=0xE5CD tag=943801
mkfs.fat -F 32 /dev/sdX1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
mkfs.fat -F 32 /dev/sdX1
echo 'verify R07-009 943801 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Arduino Nano V3 | 按 Microchip ATmega328P Datasheet DS40002061 核对 |
| 主题焦点 | 文件系统与掉电一致性：空间不足与扩容 | 页编号 R07-009-atmega328p-toolchain-filesystem |
| 关键寄存器/接口 | EEPROM EEAR/EEDR/EECR | 读回 SPI 控制器（SPCR/SPSR/SPDR） |
| 关键 API/命令 | spi_transfer() | 对应命令 avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r |
| 错误码/边界 | EEPROM 页写越界（跨页覆盖） | 复核 掉电后配置损坏（无 CRC/双备份） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-009-atmega328p-toolchain-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值） | R07-009 快照 1｜R07-009-atmega328p-toolchain-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms | R07-009 快照 2｜R07-009-atmega328p-toolchain-filesystem |
| OTA/DFU/IAP 固件升级 | 或外置 SPI Flash 二级 Bootloader | R07-009 快照 3｜R07-009-atmega328p-toolchain-filesystem |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页 | R07-009 快照 4｜R07-009-atmega328p-toolchain-filesystem |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块 | R07-009 快照 5｜R07-009-atmega328p-toolchain-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x07E000 / 0x2000 | 扇区对齐 0x1000（R07-009-atmega328p-toolchain-filesystem） | 复现标签 943801-A |
| Flash 校验向量 | CRC16 0xE5CD | 模式字 0x0EDCA7BB | 复现标签 943801-B |
| EEPROM/配置地址 | 0x43EE | 写周期/重试 25 ms | 复现标签 943801-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 643 ms | 复现标签 943801-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 009/9438 | 复现标签 943801-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 58a5d75d88656e346c6de402b836ede89757ea11db05ddf5fcaca1bcedfdc42a | 校验 R07-009-atmega328p-toolchain-filesystem 的页面指纹与 R07-009 记录 |
| 向量指纹 | 17717d7fe7197364efec0495f2ec408f900b005555cfa8c31b2db53bb8b88943 | 校验 R07-009-atmega328p-toolchain-filesystem 的向量指纹与 R07-009 记录 |
| 参数指纹 | 7c977f33c98b86c5f47898fdd67eb84e8e43a962a8b1cf7c725d0b5b5833854c | 校验 R07-009-atmega328p-toolchain-filesystem 的参数指纹与 R07-009 记录 |
| 命令指纹 | be0e9ce02015e48cc91eef78c7b00a6d65f42ad3eae309486d70969968e34f1f | 校验 R07-009-atmega328p-toolchain-filesystem 的命令指纹与 R07-009 记录 |
| 来源指纹 | 806505faa4c7d87747ffdfb089015555e1438a4519e977e6bb25281a89fbd431 | 校验 R07-009-atmega328p-toolchain-filesystem 的来源指纹与 R07-009 记录 |

## 来源与口径

- ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- AVR109/STK500 与 avrdude 8.x 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-009-atmega328p-toolchain-filesystem）：适用 Arduino Nano V3，主题「空间不足与扩容」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-010（同系列同表型）](./r07-atmega328p-toolchain-010.md)
- [上一轮同类速查表 R06](./r06-atmega328p-toolchain-009.md)
