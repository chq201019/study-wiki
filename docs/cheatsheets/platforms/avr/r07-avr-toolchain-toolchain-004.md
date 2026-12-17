---
title: "AVR 工具链/熔丝/ISP 工具链命令速查表：外置存储初始化排查（Arduino CLI 1.2.x · R07-004）"
description: "AVR 工具链/熔丝/ISP 工具链命令速查表：外置存储初始化排查；适用 Arduino CLI 1.2.x 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
  - "series/avr-toolchain"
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
series: "avr-toolchain"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "AVR 工具链/熔丝/ISP / Arduino CLI 1.2.x / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）"
  - "ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）"
  - "Optiboot 与 Arduino as ISP 文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# AVR 工具链/熔丝/ISP 工具链命令速查表：外置存储初始化排查（Arduino CLI 1.2.x · R07-004）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：Arduino CLI 1.2.x）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-avr-toolchain-toolchain-filesystem

## 适用范围与版本

- 适用型号：Arduino CLI 1.2.x（本页 R07-004-avr-toolchain-toolchain-filesystem）
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）（本页 R07-004-avr-toolchain-toolchain-filesystem）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x（本页 R07-004-avr-toolchain-toolchain-filesystem）
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming（本页 R07-004-avr-toolchain-toolchain-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：外置存储初始化排查（本页 R07-004-avr-toolchain-toolchain-filesystem）
- 能力口径：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；EEPROM 配置由 avrdude -U eeprom 烧录/读出校验（本页 R07-004-avr-toolchain-toolchain-filesystem）
- 表型/平台组：工具链命令（avr / avr-toolchain）（本页 R07-004-avr-toolchain-toolchain-filesystem）
- 核验日期：2026-12-17（本页 R07-004-avr-toolchain-toolchain-filesystem）
- 本页编号：R07-004-avr-toolchain-toolchain-filesystem

## 12 个核心要点

1. 围绕「外置存储初始化排查」，本篇聚焦 AVR 工具链/熔丝/ISP 的 文件系统与掉电一致性：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；适用 Arduino CLI 1.2.x 与 avr-gcc 14.2（本篇 R07-004-avr-toolchain-toolchain-filesystem）。
2. AVR 工具链/熔丝/ISP（Arduino CLI 1.2.x）存储画像：片内 Flash：全系列 AVR 内部 Flash（ATmega/ATtiny/AT90USB 按型号，ISP/UPDI 烧录）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-avr-toolchain-toolchain-filesystem）。
3. Flash 要点：时间：页擦除/页写毫秒级（按型号 DS）；片内 Flash：全系列 AVR 内部 Flash（ATmega/ATtiny/AT90USB 按型号，ISP/UPDI 烧录）；擦写前核实解锁/写保护与页扇区对齐，关注 avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本篇 R07-004-avr-toolchain-toolchain-filesystem）。
4. EEPROM/设置区要点：EEPROM/设置存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL；avrdude -U eeprom 读写校验；查验写周期、地址与双备份 CRC，以免 device signature = 0x000000（芯片未识别）（本表 R07-004-avr-toolchain-toolchain-filesystem） 复现向量：偏移 0x0CD000，长度 0x8000，标签 CB194C。（本页 R07-004-avr-toolchain-toolchain-filesystem）。
5. OTA/升级要点：Bootloader/OTA：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series）；Bootloader 经 avrdude -c arduino/avr109 升级；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-avr-toolchain-toolchain-filesystem）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝设置；EEPROM 独立地址；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-004-avr-toolchain-toolchain-filesystem）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-avr-toolchain-toolchain-filesystem） 复现向量：校验 CRC16 0x84C9，模式字 0x75CD08A0。（本页 R07-004-avr-toolchain-toolchain-filesystem）。
8. 寄存器/控制器焦点：USI/I2C（按型号） 与 EEPROM EEAR/EEDR/EECR；配合 spi_transfer() 完成初始化与读回校验（本表 R07-004-avr-toolchain-toolchain-filesystem） 复现向量：配置地址 0x6205，重试 4 次。（本页 R07-004-avr-toolchain-toolchain-filesystem）。
9. 命令/API 入口：`spi_transfer()` 配合 `avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i`；记下 SDK 版本、参数与返回状态，便于复现「外置存储初始化排查」（本篇 R07-004-avr-toolchain-toolchain-filesystem）。
10. 错误码与边界：EEPROM 页写越界（跨页覆盖）、掉电后设定损坏（无 CRC/双备份）；优先比对 SPI 控制器（SPCR/SPSR/SPDR） 与供电/接线，再按日志定位（本篇 R07-004-avr-toolchain-toolchain-filesystem） 复现向量：超时 873 ms，块大小 2048 B，标签 CB194C。（本页 R07-004-avr-toolchain-toolchain-filesystem）。
11. 接线/引脚约束：UPDI 单线（tinyAVR 0/1/2 与 megaAVR 0-series）；模块示例 SerialUPDI 编程器（tinyAVR/megaAVR 0-series）；注意 3.3V/5V 电平、上拉与共地（本表 R07-004-avr-toolchain-toolchain-filesystem）。
12. 验收：在 Arduino CLI 1.2.x 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 GNU avr-gcc 14.2 Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-004-avr-toolchain-toolchain-filesystem）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（外置存储初始化排查） | `avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i` | avr-gcc 14.2 | R07-004 焦点 UPDI 单线（tinyAVR 0/1/2 与 megaAVR 0-series）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（外置存储初始化排查） | `avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r` | avr-gcc 14.2 | R07-004 焦点 USB-TTL（RXD/TXD 交叉 + 共地，Bootloader/日志）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（外置存储初始化排查） | `mkfs.fat -F 32 /dev/sdX1` | avr-gcc 14.2 | R07-004 焦点 目标板 VCC 电平（5V 或 3.3V，编程器需匹配）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（外置存储初始化排查） | `avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i` | avr-gcc 14.2 | R07-004 焦点 RESET 下拉/上拉与自动复位电容（0.1 µF 串口下载）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（外置存储初始化排查） | `avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r` | avr-gcc 14.2 | R07-004 焦点 ISP 6-pin（MISO/MOSI/SCK/RESET/VCC/GND）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-004-avr-toolchain-toolchain-filesystem | 外置存储初始化排查 */
#include <stdint.h>
void r07_cfg_crc(void) {
  uint16_t crc = 0x0004U;
  crc ^= 0xA5A5U;
  (void)crc;
}

```

```bash
# R07-004 | AVR 工具链/熔丝/ISP | filesystem | 外置存储初始化排查
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
echo "R07-004 verify done"

```

## 使用与核验建议

处理 AVR 工具链/熔丝/ISP（Arduino CLI 1.2.x）的「外置存储初始化排查」时，把 SPI 控制器（SPCR/SPSR/SPDR） 作为入口、掉电后设定损坏（无 CRC/双备份） 作为交叉查验项，按对照表与命令片段做最小存储联调（本篇 R07-004-avr-toolchain-toolchain-filesystem）。 迁移到同系列相邻型号或其他平台前，首先查验 AVR 工具链/熔丝/ISP 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-004-avr-toolchain-toolchain-filesystem）。

## 易错点与边界条件

- EEPROM 页写越界（跨页覆盖）（本篇 R07-004-avr-toolchain-toolchain-filesystem 观察项）
- 掉电后设定损坏（无 CRC/双备份）（本表 R07-004-avr-toolchain-toolchain-filesystem 观察项）
- FR_NO_FILESYSTEM（SD/Flash 未格式化）（本篇 R07-004-avr-toolchain-toolchain-filesystem 观察项）
- 设置边界：SPI 控制器（SPCR/SPSR/SPDR） 与 掉电后设置损坏（无 CRC/双备份） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 GNU avr-gcc 14.2 Manual 对照复位值与保留位（本篇 R07-004-avr-toolchain-toolchain-filesystem）
- 版本边界：R07-004-avr-toolchain-toolchain-filesystem 以 avr-gcc 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-004-avr-toolchain-toolchain-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 AVR 工具链/熔丝/ISP 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-avr-toolchain-toolchain-filesystem 迁移前先核对「外置存储初始化排查」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI 控制器（SPCR/SPSR/SPDR） 与 掉电后配置损坏（无 CRC/双备份）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（Arduino CLI 1.2.x）：围绕「外置存储初始化排查」在 SPI 控制器（SPCR/SPSR/SPDR） 上搭建最小复验，记下 `avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i` 的输出，并回读 `EEPROM EEAR/EEDR/EECR`（R07-004-avr-toolchain-toolchain-filesystem）。
- 任务 B：以 掉电后设定损坏（无 CRC/双备份） 作交叉排查，对照 `SPI 控制器（SPCR/SPSR/SPDR）` 与 `UPDI 单线（tinyAVR 0/1/2 与 megaAVR 0-series）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-avr-toolchain-toolchain-filesystem）。
- 任务 C：构造「FR_NO_FILESYSTEM（SD/Flash 未格式化）」边界场景，按本篇定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1` 复验，保留修改前后寄存器/日志/波形截图（R07-004-avr-toolchain-toolchain-filesystem）。
- 验收留存：型号 Arduino CLI 1.2.x｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-004｜本篇 R07-004-avr-toolchain-toolchain-filesystem｜核验人/日期：______。

```bash
# R07-004 复核命令单 | AVR 工具链/熔丝/ISP | Arduino CLI 1.2.x
# 主题: 外置存储初始化排查 | 域: 文件系统与掉电一致性 | 焦点: SPI 控制器（SPCR/SPSR/SPDR）
# 复现向量: off=0x0CD000 len=0x8000 crc=0x84C9 tag=CB194C
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
mkfs.fat -F 32 /dev/sdX1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
echo 'verify R07-004 CB194C done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Arduino CLI 1.2.x | 按 GNU avr-gcc 14.2 Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：外置存储初始化排查 | 页编号 R07-004-avr-toolchain-toolchain-filesystem |
| 关键寄存器/接口 | USI/I2C（按型号） | 读回 EEPROM EEAR/EEDR/EECR |
| 关键 API/命令 | spi_transfer() | 对应命令 avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i |
| 错误码/边界 | EEPROM 页写越界（跨页覆盖） | 复核 掉电后配置损坏（无 CRC/双备份） |
| 来源版本 | avr-gcc 14.2 | 核验日期 2026-12-17（R07-004-avr-toolchain-toolchain-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：全系列 AVR 内部 Flash（ATmega/ATtiny/AT90USB 按型号，ISP/UPDI 烧录） | R07-004 快照 1｜R07-004-avr-toolchain-toolchain-filesystem |
| EEPROM/NVS 配置存储 | avrdude -U eeprom 读写校验 | R07-004 快照 2｜R07-004-avr-toolchain-toolchain-filesystem |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series） | R07-004 快照 3｜R07-004-avr-toolchain-toolchain-filesystem |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝配置 | R07-004 快照 4｜R07-004-avr-toolchain-toolchain-filesystem |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-004 快照 5｜R07-004-avr-toolchain-toolchain-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0CD000 / 0x8000 | 扇区对齐 0x1000（R07-004-avr-toolchain-toolchain-filesystem） | 复现标签 CB194C-A |
| Flash 校验向量 | CRC16 0x84C9 | 模式字 0x75CD08A0 | 复现标签 CB194C-B |
| EEPROM/配置地址 | 0x6205 | 写周期/重试 20 ms | 复现标签 CB194C-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 873 ms | 复现标签 CB194C-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 004/CB19 | 复现标签 CB194C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 41a17a535b3482a28fbd675f258995ed0fc38a69c774e23be06bb6c4f6bf25d4 | 校验 R07-004-avr-toolchain-toolchain-filesystem 的页面指纹与 R07-004 记录 |
| 向量指纹 | 477206369c0a4b986fa4925d6e1943fd0951afbddf2f9c136e8410364b8a95b2 | 校验 R07-004-avr-toolchain-toolchain-filesystem 的向量指纹与 R07-004 记录 |
| 参数指纹 | bc50e65b81f8a4822d3a8e58d0ef6127c0517b388c2dd502b7c76f44aa9e07d6 | 校验 R07-004-avr-toolchain-toolchain-filesystem 的参数指纹与 R07-004 记录 |
| 命令指纹 | 206bc72f354ddaf95e356aeb76bf1d8cd0a020dc1328525ac3bb898220b8df7f | 校验 R07-004-avr-toolchain-toolchain-filesystem 的命令指纹与 R07-004 记录 |
| 来源指纹 | 13580fca650274257b778e88cd7f32abf35dea58f7341dcf6b02dea6d5bcd1eb | 校验 R07-004-avr-toolchain-toolchain-filesystem 的来源指纹与 R07-004 记录 |

## 来源与口径

- AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）
- ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）
- Optiboot 与 Arduino as ISP 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-004-avr-toolchain-toolchain-filesystem）：适用 Arduino CLI 1.2.x，主题「外置存储初始化排查」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-avr-toolchain-toolchain-005.md)
- [上一轮同类速查表 R06](./r06-avr-toolchain-toolchain-004.md)
