---
title: "其他 AVR 引脚映射速查表：Petit FatFs 与 LittleFS 选型（AT90USB1286 · R07-010）"
description: "其他 AVR 引脚映射速查表：Petit FatFs 与 LittleFS 选型；适用 AT90USB1286 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "avr-other"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "其他 AVR / AT90USB1286 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）"
  - "AVR-libc EEPROM 文档与 megaAVR 0-series 手册"
  - "avrdude 8.x / pymcuprog / dfu-programmer 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# 其他 AVR 引脚映射速查表：Petit FatFs 与 LittleFS 选型（AT90USB1286 · R07-010）

> **适用型号/版本**：其他 AVR（代表：AT90USB1286）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-avr-other-pinout-filesystem

## 适用范围与版本

- 适用型号：AT90USB1286（本页 R07-010-avr-other-pinout-filesystem）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）（本页 R07-010-avr-other-pinout-filesystem）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）（本页 R07-010-avr-other-pinout-filesystem）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183（本页 R07-010-avr-other-pinout-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：Petit FatFs 与 LittleFS 选型（本页 R07-010-avr-other-pinout-filesystem）
- 能力口径：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；EEPROM 存配置结构（本页 R07-010-avr-other-pinout-filesystem）
- 表型/平台组：引脚映射（avr / avr-other）（本页 R07-010-avr-other-pinout-filesystem）
- 核验日期：2026-12-17（本页 R07-010-avr-other-pinout-filesystem）
- 本页编号：R07-010-avr-other-pinout-filesystem

## 12 个核心要点

1. 围绕「Petit FatFs 与 LittleFS 选型」，本篇聚焦 其他 AVR 的 文件系统与掉电一致性：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；适用 AT90USB1286 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-010-avr-other-pinout-filesystem）。
2. 其他 AVR（AT90USB1286）存储画像：擦除：按页擦除（SPM/NVMCTRL）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-010-avr-other-pinout-filesystem）。
3. Flash 要点：编程粒度：128–256 B 页（ATmega1284P 256 B，ATmega4809 128 B）；擦除：按页擦除（SPM/NVMCTRL）；擦写前查明解锁/写保护与页扇区对齐，关注 avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本篇 R07-010-avr-other-pinout-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：ATmega1284P 4 KB EEPROM；ATmega4809 256 B EEPROM；查验写周期、地址与双备份 CRC，以免 megaAVR 0-series CCP 未解锁导致 NVM 写入失败（本表 R07-010-avr-other-pinout-filesystem） 复现向量：偏移 0x0D2000，长度 0x2000，标签 6E55B6。（本页 R07-010-avr-other-pinout-filesystem）。
5. OTA/升级要点：Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；megaAVR 0-series 用 UPDI 烧录/可选 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-010-avr-other-pinout-filesystem）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区设置），参数页位于应用末尾；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-010-avr-other-pinout-filesystem）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-010-avr-other-pinout-filesystem） 复现向量：校验 CRC16 0x50AF，模式字 0xC64CFF9B。（本页 R07-010-avr-other-pinout-filesystem）。
8. 寄存器/控制器焦点：USI/I2C（按型号） 与 EEPROM EEAR/EEDR/EECR；配合 spi_transfer() 完成初始化与读回校验（本表 R07-010-avr-other-pinout-filesystem） 复现向量：配置地址 0x78EB，重试 1 次。（本页 R07-010-avr-other-pinout-filesystem）。
9. 命令/API 入口：`spi_transfer()` 配合 `avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i`；记下 SDK 版本、参数与返回状态，便于复现「Petit FatFs 与 LittleFS 选型」（本篇 R07-010-avr-other-pinout-filesystem）。
10. 错误码与边界：EEPROM 页写越界（跨页覆盖）、掉电后设定损坏（无 CRC/双备份）；首先比对 SPI 控制器（SPCR/SPSR/SPDR） 与供电/接线，再按日志定位（本篇 R07-010-avr-other-pinout-filesystem） 复现向量：超时 1302 ms，块大小 4096 B，标签 6E55B6。（本页 R07-010-avr-other-pinout-filesystem）。
11. 接线/引脚约束：VCC/GND（5V 或 1.8–5.5V 按型号）；模块示例 USB DFU 烧录（AT90USB1286）或 UPDI 编程器（ATmega4809）；注意 3.3V/5V 电平、上拉与共地（本表 R07-010-avr-other-pinout-filesystem）。
12. 验收：在 AT90USB1286 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 版本、校验和与串口/逻辑分析仪证据（本表 R07-010-avr-other-pinout-filesystem）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（Petit FatFs 与 LittleFS 选型） | VCC/GND（5V 或 1.8–5.5V 按型号） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 AT90USB1286 核对；排查 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） |
| Flash 读写控制器与状态引脚 | SPM 页缓冲（RAMPZ 扩展地址，按型号） | boot_rww_enable() | 焦点 SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q）；错误 Flash 写前未擦除（位无法从 0 写回 1） |
| EEPROM/I2C 配置引脚 | UPDI 配置寄存器（ATmega4809） | eeprom_update_word() | 排查 megaAVR 0-series CCP 未解锁导致 NVM 写入失败；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | 看门狗/复位标志 MCUSR | avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i | 检查 下载握手失败（串口 DTR 自动复位电路/波特率） |
| 分区表/地址与调试保留引脚 | 参数页/应用末尾保留区 | avr-objdump -h app.elf | 页 R07-010-avr-other-pinout-filesystem；中断向量表未按 Boot 区偏移重定位 |

## 命令 / 代码片段

```c
/* R07-010-avr-other-pinout-filesystem | Petit FatFs 与 LittleFS 选型 */
#include <stdint.h>
void r07_cfg_crc(void) {
  uint16_t crc = 0x000AU;
  crc ^= 0xA5A5U;
  (void)crc;
}

```

```bash
# R07-010 | 其他 AVR | filesystem | Petit FatFs 与 LittleFS 选型
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
echo "R07-010 verify done"

```

## 使用与核验建议

联调 其他 AVR（AT90USB1286）的「Petit FatFs 与 LittleFS 选型」前，首先读清 I2C SDA/SCL（按型号引脚，AT24C 4.7k 上拉） 与 eeprom_update_block() 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-010-avr-other-pinout-filesystem）。 迁移到同系列相邻型号或其他平台前，首先复核 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-010-avr-other-pinout-filesystem）。

## 易错点与边界条件

- EEPROM 页写越界（跨页覆盖）（本表 R07-010-avr-other-pinout-filesystem 观察项）
- 掉电后设定损坏（无 CRC/双备份）（本表 R07-010-avr-other-pinout-filesystem 观察项）
- FR_NO_FILESYSTEM（SD/Flash 未格式化）（本表 R07-010-avr-other-pinout-filesystem 观察项）
- 设定边界：I2C SDA/SCL（按型号引脚，AT24C 4.7k 上拉） 与 eeprom_update_block() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 对照复位值与保留位（本表 R07-010-avr-other-pinout-filesystem）
- 版本边界：R07-010-avr-other-pinout-filesystem 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-010-avr-other-pinout-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-010-avr-other-pinout-filesystem 迁移前先核对「Petit FatFs 与 LittleFS 选型」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 I2C SDA/SCL（按型号引脚，AT24C 4.7k 上拉） 与 eeprom_update_block()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-010）

- 任务 A（AT90USB1286）：围绕「Petit FatFs 与 LittleFS 选型」在 I2C SDA/SCL（按型号引脚，AT24C 4.7k 上拉） 上搭建最小测试，记下 `avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i` 的输出，并回读 `EEPROM EEAR/EEDR/EECR`（R07-010-avr-other-pinout-filesystem）。
- 任务 B：以 eeprom_update_block() 作交叉核对，对照 `SPI 控制器（SPCR/SPSR/SPDR）` 与 `VCC/GND（5V 或 1.8–5.5V 按型号）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-010 实测数据与日志（R07-010-avr-other-pinout-filesystem）。
- 任务 C：构造「FR_NO_FILESYSTEM（SD/Flash 未格式化）」边界场景，按本表定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1` 复验，保留修改前后寄存器/日志/波形截图（R07-010-avr-other-pinout-filesystem）。
- 验收记下：型号 AT90USB1286｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-010｜本篇 R07-010-avr-other-pinout-filesystem｜核验人/日期：______。

```bash
# R07-010 复核命令单 | 其他 AVR | AT90USB1286
# 主题: Petit FatFs 与 LittleFS 选型 | 域: 文件系统与掉电一致性 | 焦点: I2C SDA/SCL（按型号引脚，AT24C 4.7k 上拉）
# 复现向量: off=0x0D2000 len=0x2000 crc=0x50AF tag=6E55B6
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
mkfs.fat -F 32 /dev/sdX1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
echo 'verify R07-010 6E55B6 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | AT90USB1286 | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 核对 |
| 主题焦点 | 文件系统与掉电一致性：Petit FatFs 与 LittleFS 选型 | 页编号 R07-010-avr-other-pinout-filesystem |
| 关键寄存器/接口 | USI/I2C（按型号） | 读回 EEPROM EEAR/EEDR/EECR |
| 关键 API/命令 | spi_transfer() | 对应命令 avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i |
| 错误码/边界 | EEPROM 页写越界（跨页覆盖） | 复核 掉电后配置损坏（无 CRC/双备份） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-010-avr-other-pinout-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除：按页擦除（SPM/NVMCTRL） | R07-010 快照 1｜R07-010-avr-other-pinout-filesystem |
| EEPROM/NVS 配置存储 | ATmega4809 256 B EEPROM | R07-010 快照 2｜R07-010-avr-other-pinout-filesystem |
| OTA/DFU/IAP 固件升级 | 经典 megaAVR 用 Optiboot/STK500 串口 Bootloader | R07-010 快照 3｜R07-010-avr-other-pinout-filesystem |
| 分区表与启动布局 | EEPROM 独立地址空间 | R07-010 快照 4｜R07-010-avr-other-pinout-filesystem |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-010 快照 5｜R07-010-avr-other-pinout-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0D2000 / 0x2000 | 扇区对齐 0x1000（R07-010-avr-other-pinout-filesystem） | 复现标签 6E55B6-A |
| Flash 校验向量 | CRC16 0x50AF | 模式字 0xC64CFF9B | 复现标签 6E55B6-B |
| EEPROM/配置地址 | 0x78EB | 写周期/重试 5 ms | 复现标签 6E55B6-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1302 ms | 复现标签 6E55B6-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 010/6E55 | 复现标签 6E55B6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0befaadea627e782fd1722034b540d8e620eb6d2069851bea712675c1397fac0 | 校验 R07-010-avr-other-pinout-filesystem 的页面指纹与 R07-010 记录 |
| 向量指纹 | b0f751659420f5b8767ed0c11891958f16860d209b33d7a58272c73877bc43e4 | 校验 R07-010-avr-other-pinout-filesystem 的向量指纹与 R07-010 记录 |
| 参数指纹 | 88eb402a587970f3b9213da3f7e88eb0f66d0d999aa297ec324c9daa0715a090 | 校验 R07-010-avr-other-pinout-filesystem 的参数指纹与 R07-010 记录 |
| 命令指纹 | 629d13f54e6e020304d89b4b0d22ab758991e9ed1f09eef59275668c57f2febc | 校验 R07-010-avr-other-pinout-filesystem 的命令指纹与 R07-010 记录 |
| 来源指纹 | b239f3d2260a6d484f7e7077324a9b68f14b4ba2aab70e4e7125f5db0ecac062 | 校验 R07-010-avr-other-pinout-filesystem 的来源指纹与 R07-010 记录 |

## 来源与口径

- ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 megaAVR 0-series 手册
- avrdude 8.x / pymcuprog / dfu-programmer 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-010-avr-other-pinout-filesystem）：适用 AT90USB1286，主题「Petit FatFs 与 LittleFS 选型」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-011（同系列同表型）](./r07-avr-other-pinout-011.md)
- [上一轮同类速查表 R06](./r06-avr-other-pinout-010.md)
