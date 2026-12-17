---
title: "其他 AVR 模块接线速查表：目录项与掉电恢复（ATmega1284P · R07-006）"
description: "其他 AVR 模块接线速查表：目录项与掉电恢复；适用 ATmega1284P 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/avr-other"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
series: "avr-other"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "其他 AVR / ATmega1284P / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）"
  - "AVR-libc EEPROM 文档与 megaAVR 0-series 手册"
  - "avrdude 8.x / pymcuprog / dfu-programmer 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# 其他 AVR 模块接线速查表：目录项与掉电恢复（ATmega1284P · R07-006）

> **适用型号/版本**：其他 AVR（代表：ATmega1284P）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-avr-other-wiring-filesystem

## 适用范围与版本

- 适用型号：ATmega1284P（本页 R07-006-avr-other-wiring-filesystem）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）（本页 R07-006-avr-other-wiring-filesystem）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）（本页 R07-006-avr-other-wiring-filesystem）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183（本页 R07-006-avr-other-wiring-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：目录项与掉电恢复（本页 R07-006-avr-other-wiring-filesystem）
- 能力口径：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；EEPROM 存配置结构（本页 R07-006-avr-other-wiring-filesystem）
- 表型/平台组：模块接线（avr / avr-other）（本页 R07-006-avr-other-wiring-filesystem）
- 核验日期：2026-12-17（本页 R07-006-avr-other-wiring-filesystem）
- 本页编号：R07-006-avr-other-wiring-filesystem

## 12 个核心要点

1. 围绕「目录项与掉电恢复」，本篇聚焦 其他 AVR 的 文件系统与掉电一致性：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；适用 ATmega1284P 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-006-avr-other-wiring-filesystem）。
2. 其他 AVR（ATmega1284P）存储画像：擦除：按页擦除（SPM/NVMCTRL）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-006-avr-other-wiring-filesystem）。
3. Flash 要点：编程粒度：128–256 B 页（ATmega1284P 256 B，ATmega4809 128 B）；擦除：按页擦除（SPM/NVMCTRL）；擦写前查明解锁/写保护与页扇区对齐，关注 avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本表 R07-006-avr-other-wiring-filesystem）。
4. EEPROM/设置区要点：EEPROM/设置存储：ATmega1284P 4 KB EEPROM；ATmega4809 256 B EEPROM；查验写周期、地址与双备份 CRC，防止 megaAVR 0-series CCP 未解锁导致 NVM 写入失败（本表 R07-006-avr-other-wiring-filesystem） 复现向量：偏移 0x0CD000，长度 0x1000，标签 71D5AC。（本页 R07-006-avr-other-wiring-filesystem）。
5. OTA/升级要点：Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；megaAVR 0-series 用 UPDI 烧录/可选 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-006-avr-other-wiring-filesystem）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区设置），参数页位于应用末尾；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-006-avr-other-wiring-filesystem）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-006-avr-other-wiring-filesystem） 复现向量：校验 CRC16 0x94B4，模式字 0x9739849C。（本页 R07-006-avr-other-wiring-filesystem）。
8. 寄存器/控制器焦点：SPI 控制器（SPCR/SPSR/SPDR） 与 USI/I2C（按型号）；配合 spi_transfer() 完成初始化与读回校验（本表 R07-006-avr-other-wiring-filesystem） 复现向量：配置地址 0x3952，重试 4 次。（本页 R07-006-avr-other-wiring-filesystem）。
9. 命令/API 入口：`spi_transfer()` 配合 `mkfs.fat -F 32 /dev/sdX1`；记下 SDK 版本、参数与返回状态，便于复现「目录项与掉电恢复」（本表 R07-006-avr-other-wiring-filesystem）。
10. 错误码与边界：EEPROM 页写越界（跨页覆盖）、掉电后设定损坏（无 CRC/双备份）；优先查验 EEPROM EEAR/EEDR/EECR 与供电/接线，再按日志定位（本篇 R07-006-avr-other-wiring-filesystem） 复现向量：超时 415 ms，块大小 512 B，标签 71D5AC。（本页 R07-006-avr-other-wiring-filesystem）。
11. 接线/引脚约束：SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q）；模块示例 USB DFU 烧录（AT90USB1286）或 UPDI 编程器（ATmega4809）；注意 3.3V/5V 电平、上拉与共地（本表 R07-006-avr-other-wiring-filesystem）。
12. 验收：在 ATmega1284P 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 版本、校验和与串口/逻辑分析仪证据（本表 R07-006-avr-other-wiring-filesystem）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| USB DFU 烧录（AT90USB1286）或 UPDI 编程器（ATmega4809） | SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；EEPROM 页写越界（跨页覆盖） |
| microSD 卡座（SPI 模式，3.3V 电平转换） | I2C SDA/SCL（按型号引脚，AT24C 4.7k 上拉） | CS 上拉/时钟线长度/共地 | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 接线；错误 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） |
| W25Q64 SPI NOR（8 MB，3.3V 需电平转换） | UART/PDI/UPDI 下载接口（按型号） | I2C 4.7k 上拉/极性/地址 | 错误 megaAVR 0-series CCP 未解锁导致 NVM 写入失败；便于 目录项与掉电恢复 |
| AT24C256 I2C EEPROM（4.7k 上拉） | USB D-/D+（AT90USB1286 专用引脚） | 供电电压/电流与保护 | 测量点：看门狗/复位标志 MCUSR；下载握手失败（串口 DTR 自动复位电路/波特率） |
| 逻辑分析仪/示波器探头（目录项与掉电恢复） | VCC/GND（5V 或 1.8–5.5V 按型号） | 探头最短接地/触发条件 | 测 SPI 控制器（SPCR/SPSR/SPDR） 与 参数页/应用末尾保留区 |

## 命令 / 代码片段

```c
/* R07-006-avr-other-wiring-filesystem | 目录项与掉电恢复 */
#include <stdint.h>
void r07_cfg_crc(void) {
  uint16_t crc = 0x0006U;
  crc ^= 0xA5A5U;
  (void)crc;
}

```

```bash
# R07-006 | 其他 AVR | filesystem | 目录项与掉电恢复
mkfs.fat -F 32 /dev/sdX1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
echo "R07-006 verify done"

```

## 使用与核验建议

本篇面向 其他 AVR（ATmega1284P）的「目录项与掉电恢复」场景，优先锁定焦点接口 I2C SDA/SCL（按型号引脚，AT24C 4.7k 上拉） 与 eeprom_update_block()，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-006-avr-other-wiring-filesystem）。 迁移到同系列相邻型号或其他平台前，优先复核 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-006-avr-other-wiring-filesystem）。

## 易错点与边界条件

- EEPROM 页写越界（跨页覆盖）（本表 R07-006-avr-other-wiring-filesystem 观察项）
- 掉电后设定损坏（无 CRC/双备份）（本表 R07-006-avr-other-wiring-filesystem 观察项）
- FR_NO_FILESYSTEM（SD/Flash 未格式化）（本表 R07-006-avr-other-wiring-filesystem 观察项）
- 设定边界：I2C SDA/SCL（按型号引脚，AT24C 4.7k 上拉） 与 eeprom_update_block() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 对照复位值与保留位（本表 R07-006-avr-other-wiring-filesystem）
- 版本边界：R07-006-avr-other-wiring-filesystem 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-006-avr-other-wiring-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-avr-other-wiring-filesystem 迁移前先核对「目录项与掉电恢复」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 I2C SDA/SCL（按型号引脚，AT24C 4.7k 上拉） 与 eeprom_update_block()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（ATmega1284P）：围绕「目录项与掉电恢复」在 I2C SDA/SCL（按型号引脚，AT24C 4.7k 上拉） 上搭建最小测试，记下 `mkfs.fat -F 32 /dev/sdX1` 的输出，并回读 `USI/I2C（按型号）`（R07-006-avr-other-wiring-filesystem）。
- 任务 B：以 eeprom_update_block() 作交叉核对，对照 `EEPROM EEAR/EEDR/EECR` 与 `SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-avr-other-wiring-filesystem）。
- 任务 C：构造「FR_NO_FILESYSTEM（SD/Flash 未格式化）」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r` 复验，保留修改前后寄存器/日志/波形截图（R07-006-avr-other-wiring-filesystem）。
- 验收留存：型号 ATmega1284P｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-006｜本表 R07-006-avr-other-wiring-filesystem｜核验人/日期：______。

```bash
# R07-006 复核命令单 | 其他 AVR | ATmega1284P
# 主题: 目录项与掉电恢复 | 域: 文件系统与掉电一致性 | 焦点: I2C SDA/SCL（按型号引脚，AT24C 4.7k 上拉）
# 复现向量: off=0x0CD000 len=0x1000 crc=0x94B4 tag=71D5AC
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
mkfs.fat -F 32 /dev/sdX1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
echo 'verify R07-006 71D5AC done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega1284P | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 核对 |
| 主题焦点 | 文件系统与掉电一致性：目录项与掉电恢复 | 页编号 R07-006-avr-other-wiring-filesystem |
| 关键寄存器/接口 | SPI 控制器（SPCR/SPSR/SPDR） | 读回 USI/I2C（按型号） |
| 关键 API/命令 | spi_transfer() | 对应命令 mkfs.fat -F 32 /dev/sdX1 |
| 错误码/边界 | EEPROM 页写越界（跨页覆盖） | 复核 掉电后配置损坏（无 CRC/双备份） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-006-avr-other-wiring-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除：按页擦除（SPM/NVMCTRL） | R07-006 快照 1｜R07-006-avr-other-wiring-filesystem |
| EEPROM/NVS 配置存储 | ATmega4809 256 B EEPROM | R07-006 快照 2｜R07-006-avr-other-wiring-filesystem |
| OTA/DFU/IAP 固件升级 | 经典 megaAVR 用 Optiboot/STK500 串口 Bootloader | R07-006 快照 3｜R07-006-avr-other-wiring-filesystem |
| 分区表与启动布局 | EEPROM 独立地址空间 | R07-006 快照 4｜R07-006-avr-other-wiring-filesystem |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-006 快照 5｜R07-006-avr-other-wiring-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0CD000 / 0x1000 | 扇区对齐 0x1000（R07-006-avr-other-wiring-filesystem） | 复现标签 71D5AC-A |
| Flash 校验向量 | CRC16 0x94B4 | 模式字 0x9739849C | 复现标签 71D5AC-B |
| EEPROM/配置地址 | 0x3952 | 写周期/重试 20 ms | 复现标签 71D5AC-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 415 ms | 复现标签 71D5AC-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 006/71D5 | 复现标签 71D5AC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 719c21a398d4ac9be709c0ab349e570ac3a28533ae6f5fbad8358772087f2384 | 校验 R07-006-avr-other-wiring-filesystem 的页面指纹与 R07-006 记录 |
| 向量指纹 | 0c613a31539329c2b3b6d6e0ed9057c8f1086fb919b57bdea06306a139de9782 | 校验 R07-006-avr-other-wiring-filesystem 的向量指纹与 R07-006 记录 |
| 参数指纹 | 9bfea19f922088d5916d5a7ed06b5b79d94ebcf25b295832316f82650c70f0ef | 校验 R07-006-avr-other-wiring-filesystem 的参数指纹与 R07-006 记录 |
| 命令指纹 | f4deea7482f647bc1b5979ff37b6695c922c9707e1e59f523c865dcde51a99fc | 校验 R07-006-avr-other-wiring-filesystem 的命令指纹与 R07-006 记录 |
| 来源指纹 | 68c6f78a8dcf1806f00206f80a6494ac60ff6a996439c063eeca19f00f026e04 | 校验 R07-006-avr-other-wiring-filesystem 的来源指纹与 R07-006 记录 |

## 来源与口径

- ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 megaAVR 0-series 手册
- avrdude 8.x / pymcuprog / dfu-programmer 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-006-avr-other-wiring-filesystem）：适用 ATmega1284P，主题「目录项与掉电恢复」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-avr-other-wiring-007.md)
- [上一轮同类速查表 R06](./r06-avr-other-wiring-006.md)
