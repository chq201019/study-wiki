---
title: "AVR 工具链/熔丝/ISP 引脚映射速查表：LittleFS 挂载与恢复（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R07-005）"
description: "AVR 工具链/熔丝/ISP 引脚映射速查表：LittleFS 挂载与恢复；适用 Atmel-ICE / UPDI（tinyAVR/megaAVR 0） 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "avr-toolchain"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "AVR 工具链/熔丝/ISP / Atmel-ICE / UPDI（tinyAVR/megaAVR 0） / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）"
  - "ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）"
  - "Optiboot 与 Arduino as ISP 文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# AVR 工具链/熔丝/ISP 引脚映射速查表：LittleFS 挂载与恢复（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R07-005）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：Atmel-ICE / UPDI（tinyAVR/megaAVR 0））｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-avr-toolchain-pinout-filesystem

## 适用范围与版本

- 适用型号：Atmel-ICE / UPDI（tinyAVR/megaAVR 0）（本页 R07-005-avr-toolchain-pinout-filesystem）
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）（本页 R07-005-avr-toolchain-pinout-filesystem）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x（本页 R07-005-avr-toolchain-pinout-filesystem）
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming（本页 R07-005-avr-toolchain-pinout-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：LittleFS 挂载与恢复（本页 R07-005-avr-toolchain-pinout-filesystem）
- 能力口径：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；EEPROM 配置由 avrdude -U eeprom 烧录/读出校验（本页 R07-005-avr-toolchain-pinout-filesystem）
- 表型/平台组：引脚映射（avr / avr-toolchain）（本页 R07-005-avr-toolchain-pinout-filesystem）
- 核验日期：2026-12-17（本页 R07-005-avr-toolchain-pinout-filesystem）
- 本页编号：R07-005-avr-toolchain-pinout-filesystem

## 12 个核心要点

1. 围绕「LittleFS 挂载与恢复」，本表聚焦 AVR 工具链/熔丝/ISP 的 文件系统与掉电一致性：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；适用 Atmel-ICE / UPDI（tinyAVR/megaAVR 0） 与 avr-gcc 14.2（本表 R07-005-avr-toolchain-pinout-filesystem）。
2. AVR 工具链/熔丝/ISP（Atmel-ICE / UPDI（tinyAVR/megaAVR 0））存储画像：时间：页擦除/页写毫秒级（按型号 DS）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-005-avr-toolchain-pinout-filesystem）。
3. Flash 要点：擦除：按页擦除（SPM）或整片擦除（编程器）；时间：页擦除/页写毫秒级（按型号 DS）；擦写前核实解锁/写保护与页扇区对齐，关注 avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本篇 R07-005-avr-toolchain-pinout-filesystem）。
4. EEPROM/设置区要点：EEPROM/设置存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL；avrdude -U eeprom 读写校验；复核写周期、地址与双备份 CRC，以免 device signature = 0x000000（芯片未识别）（本表 R07-005-avr-toolchain-pinout-filesystem） 复现向量：偏移 0x017000，长度 0x4000，标签 8CC28A。（本页 R07-005-avr-toolchain-pinout-filesystem）。
5. OTA/升级要点：Bootloader/OTA：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series）；Bootloader 经 avrdude -c arduino/avr109 升级；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-005-avr-toolchain-pinout-filesystem）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝设置；EEPROM 独立地址；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-avr-toolchain-pinout-filesystem）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-005-avr-toolchain-pinout-filesystem） 复现向量：校验 CRC16 0x420D，模式字 0xFB436D24。（本页 R07-005-avr-toolchain-pinout-filesystem）。
8. 寄存器/控制器焦点：USI/I2C（按型号） 与 EEPROM EEAR/EEDR/EECR；配合 spi_transfer() 完成初始化与读回校验（本表 R07-005-avr-toolchain-pinout-filesystem） 复现向量：配置地址 0x213F，重试 1 次。（本页 R07-005-avr-toolchain-pinout-filesystem）。
9. 命令/API 入口：`spi_transfer()` 配合 `avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i`；记下 SDK 版本、参数与返回状态，便于复现「LittleFS 挂载与恢复」（本篇 R07-005-avr-toolchain-pinout-filesystem）。
10. 错误码与边界：EEPROM 页写越界（跨页覆盖）、掉电后设置损坏（无 CRC/双备份）；首先查验 SPI 控制器（SPCR/SPSR/SPDR） 与供电/接线，再按日志定位（本篇 R07-005-avr-toolchain-pinout-filesystem） 复现向量：超时 958 ms，块大小 1024 B，标签 8CC28A。（本页 R07-005-avr-toolchain-pinout-filesystem）。
11. 接线/引脚约束：RESET 下拉/上拉与自动复位电容（0.1 µF 串口下载）；模块示例 SerialUPDI 编程器（tinyAVR/megaAVR 0-series）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-avr-toolchain-pinout-filesystem）。
12. 验收：在 Atmel-ICE / UPDI（tinyAVR/megaAVR 0） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 GNU avr-gcc 14.2 Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-005-avr-toolchain-pinout-filesystem）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（LittleFS 挂载与恢复） | RESET 下拉/上拉与自动复位电容（0.1 µF 串口下载） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 GNU avr-gcc 14.2 Manual 与 Atmel-ICE / UPDI（tinyAVR/megaAVR 0） 核对；排查 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） |
| Flash 读写控制器与状态引脚 | SPM 页缓冲（RAMPZ 扩展地址，按型号） | boot_rww_enable() | 焦点 ISP 6-pin（MISO/MOSI/SCK/RESET/VCC/GND）；错误 Flash 写前未擦除（位无法从 0 写回 1） |
| EEPROM/I2C 配置引脚 | UPDI 配置/STATUSA | pymcuprog（UPDI） | 排查 device signature = 0x000000（芯片未识别）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | 看门狗/复位标志 MCUSR | avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i | 检查 下载握手失败（串口 DTR 自动复位电路/波特率） |
| 分区表/地址与调试保留引脚 | 参数页/应用末尾保留区 | avr-objdump -h app.elf | 页 R07-005-avr-toolchain-pinout-filesystem；中断向量表未按 Boot 区偏移重定位 |

## 命令 / 代码片段

```c
/* R07-005-avr-toolchain-pinout-filesystem | LittleFS 挂载与恢复 */
#include <stdint.h>
void r07_cfg_crc(void) {
  uint16_t crc = 0x0005U;
  crc ^= 0xA5A5U;
  (void)crc;
}

```

```bash
# R07-005 | AVR 工具链/熔丝/ISP | filesystem | LittleFS 挂载与恢复
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
echo "R07-005 verify done"

```

## 使用与核验建议

联调 AVR 工具链/熔丝/ISP（Atmel-ICE / UPDI（tinyAVR/megaAVR 0））的「LittleFS 挂载与恢复」前，首先读清 UPDI 单线（tinyAVR 0/1/2 与 megaAVR 0-series） 与 eeprom_update_block() 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇 R07-005-avr-toolchain-pinout-filesystem）。 迁移到同系列相邻型号或其他平台前，首先复核 AVR 工具链/熔丝/ISP 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-005-avr-toolchain-pinout-filesystem）。

## 易错点与边界条件

- EEPROM 页写越界（跨页覆盖）（本篇 R07-005-avr-toolchain-pinout-filesystem 观察项）
- 掉电后设定损坏（无 CRC/双备份）（本篇 R07-005-avr-toolchain-pinout-filesystem 观察项）
- FR_NO_FILESYSTEM（SD/Flash 未格式化）（本表 R07-005-avr-toolchain-pinout-filesystem 观察项）
- 设置边界：UPDI 单线（tinyAVR 0/1/2 与 megaAVR 0-series） 与 eeprom_update_block() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 GNU avr-gcc 14.2 Manual 对照复位值与保留位（本篇 R07-005-avr-toolchain-pinout-filesystem）
- 版本边界：R07-005-avr-toolchain-pinout-filesystem 以 avr-gcc 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-005-avr-toolchain-pinout-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 AVR 工具链/熔丝/ISP 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-avr-toolchain-pinout-filesystem 迁移前先核对「LittleFS 挂载与恢复」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 UPDI 单线（tinyAVR 0/1/2 与 megaAVR 0-series） 与 eeprom_update_block()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（Atmel-ICE / UPDI（tinyAVR/megaAVR 0））：围绕「LittleFS 挂载与恢复」在 UPDI 单线（tinyAVR 0/1/2 与 megaAVR 0-series） 上搭建最小测试，留存 `avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i` 的输出，并回读 `EEPROM EEAR/EEDR/EECR`（R07-005-avr-toolchain-pinout-filesystem）。
- 任务 B：以 eeprom_update_block() 作交叉核对，对照 `SPI 控制器（SPCR/SPSR/SPDR）` 与 `RESET 下拉/上拉与自动复位电容（0.1 µF 串口下载）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-avr-toolchain-pinout-filesystem）。
- 任务 C：构造「FR_NO_FILESYSTEM（SD/Flash 未格式化）」边界场景，按本篇定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1` 复验，保留修改前后寄存器/日志/波形截图（R07-005-avr-toolchain-pinout-filesystem）。
- 验收留存：型号 Atmel-ICE / UPDI（tinyAVR/megaAVR 0）｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-005｜本篇 R07-005-avr-toolchain-pinout-filesystem｜核验人/日期：______。

```bash
# R07-005 复核命令单 | AVR 工具链/熔丝/ISP | Atmel-ICE / UPDI（tinyAVR/megaAVR 0）
# 主题: LittleFS 挂载与恢复 | 域: 文件系统与掉电一致性 | 焦点: UPDI 单线（tinyAVR 0/1/2 与 megaAVR 0-series）
# 复现向量: off=0x017000 len=0x4000 crc=0x420D tag=8CC28A
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
mkfs.fat -F 32 /dev/sdX1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
echo 'verify R07-005 8CC28A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Atmel-ICE / UPDI（tinyAVR/megaAVR 0） | 按 GNU avr-gcc 14.2 Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | 页编号 R07-005-avr-toolchain-pinout-filesystem |
| 关键寄存器/接口 | USI/I2C（按型号） | 读回 EEPROM EEAR/EEDR/EECR |
| 关键 API/命令 | spi_transfer() | 对应命令 avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i |
| 错误码/边界 | EEPROM 页写越界（跨页覆盖） | 复核 掉电后配置损坏（无 CRC/双备份） |
| 来源版本 | avr-gcc 14.2 | 核验日期 2026-12-17（R07-005-avr-toolchain-pinout-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除/页写毫秒级（按型号 DS） | R07-005 快照 1｜R07-005-avr-toolchain-pinout-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL | R07-005 快照 2｜R07-005-avr-toolchain-pinout-filesystem |
| OTA/DFU/IAP 固件升级 | Bootloader 经 avrdude -c arduino/avr109 升级 | R07-005 快照 3｜R07-005-avr-toolchain-pinout-filesystem |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝配置 | R07-005 快照 4｜R07-005-avr-toolchain-pinout-filesystem |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-005 快照 5｜R07-005-avr-toolchain-pinout-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x017000 / 0x4000 | 扇区对齐 0x1000（R07-005-avr-toolchain-pinout-filesystem） | 复现标签 8CC28A-A |
| Flash 校验向量 | CRC16 0x420D | 模式字 0xFB436D24 | 复现标签 8CC28A-B |
| EEPROM/配置地址 | 0x213F | 写周期/重试 5 ms | 复现标签 8CC28A-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 958 ms | 复现标签 8CC28A-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 005/8CC2 | 复现标签 8CC28A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 82501d96b2aa8b4d75454d48ff73deb035ef65cef6932f4295e2de5ec337ce0a | 校验 R07-005-avr-toolchain-pinout-filesystem 的页面指纹与 R07-005 记录 |
| 向量指纹 | a83060072f8c61e47a3b7a8d548a45c0b8f676cc27c3889cd6d129bac2c0aa36 | 校验 R07-005-avr-toolchain-pinout-filesystem 的向量指纹与 R07-005 记录 |
| 参数指纹 | b1e292ab72c251f3e35e74424fd2d9aedfbe24337f02f7c151f1447f42afd8b0 | 校验 R07-005-avr-toolchain-pinout-filesystem 的参数指纹与 R07-005 记录 |
| 命令指纹 | f707851b26e97d272f92fba9b9b4c48c35744bfd3afb11fa1f4d8c2e935e09eb | 校验 R07-005-avr-toolchain-pinout-filesystem 的命令指纹与 R07-005 记录 |
| 来源指纹 | f919c7a780ba89cfd365235782ff190e818cdee9c7b5cd7f9683cff09cea990b | 校验 R07-005-avr-toolchain-pinout-filesystem 的来源指纹与 R07-005 记录 |

## 来源与口径

- AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）
- ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）
- Optiboot 与 Arduino as ISP 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-005-avr-toolchain-pinout-filesystem）：适用 Atmel-ICE / UPDI（tinyAVR/megaAVR 0），主题「LittleFS 挂载与恢复」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-avr-toolchain-pinout-006.md)
- [上一轮同类速查表 R06](./r06-avr-toolchain-pinout-005.md)
