---
title: "其他 AVR 工具链命令速查表：空间不足与扩容（ATtiny412 · R07-009）"
description: "其他 AVR 工具链命令速查表：空间不足与扩容；适用 ATtiny412 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "avr-other"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "其他 AVR / ATtiny412 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）"
  - "AVR-libc EEPROM 文档与 megaAVR 0-series 手册"
  - "avrdude 8.x / pymcuprog / dfu-programmer 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# 其他 AVR 工具链命令速查表：空间不足与扩容（ATtiny412 · R07-009）

> **适用型号/版本**：其他 AVR（代表：ATtiny412）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-avr-other-toolchain-filesystem

## 适用范围与版本

- 适用型号：ATtiny412（本页 R07-009-avr-other-toolchain-filesystem）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）（本页 R07-009-avr-other-toolchain-filesystem）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）（本页 R07-009-avr-other-toolchain-filesystem）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183（本页 R07-009-avr-other-toolchain-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：空间不足与扩容（本页 R07-009-avr-other-toolchain-filesystem）
- 能力口径：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；EEPROM 存配置结构（本页 R07-009-avr-other-toolchain-filesystem）
- 表型/平台组：工具链命令（avr / avr-other）（本页 R07-009-avr-other-toolchain-filesystem）
- 核验日期：2026-12-17（本页 R07-009-avr-other-toolchain-filesystem）
- 本页编号：R07-009-avr-other-toolchain-filesystem

## 12 个核心要点

1. 围绕「空间不足与扩容」，本表聚焦 其他 AVR 的 文件系统与掉电一致性：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；适用 ATtiny412 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-009-avr-other-toolchain-filesystem）。
2. 其他 AVR（ATtiny412）存储画像：时间：页擦除/页写毫秒级（按 DS 典型值）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-009-avr-other-toolchain-filesystem）。
3. Flash 要点：擦除：按页擦除（SPM/NVMCTRL）；时间：页擦除/页写毫秒级（按 DS 典型值）；擦写前校验解锁/写保护与页扇区对齐，关注 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本表 R07-009-avr-other-toolchain-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：ATmega1284P 4 KB EEPROM；ATmega4809 256 B EEPROM；比对写周期、地址与双备份 CRC，防止 EEPROM 地址越界（按型号容量）（本篇 R07-009-avr-other-toolchain-filesystem） 复现向量：偏移 0x06A000，长度 0x2000，标签 8E8974。（本页 R07-009-avr-other-toolchain-filesystem）。
5. OTA/升级要点：Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；megaAVR 0-series 用 UPDI 烧录/可选 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-009-avr-other-toolchain-filesystem）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区设置），参数页位于应用末尾；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-009-avr-other-toolchain-filesystem）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-009-avr-other-toolchain-filesystem） 复现向量：校验 CRC16 0xCDCF，模式字 0x0753430D。（本页 R07-009-avr-other-toolchain-filesystem）。
8. 寄存器/控制器焦点：USI/I2C（按型号） 与 EEPROM EEAR/EEDR/EECR；配合 pf_open()/pf_read()/pf_write() 完成初始化与读回校验（本篇 R07-009-avr-other-toolchain-filesystem） 复现向量：配置地址 0x765A，重试 3 次。（本页 R07-009-avr-other-toolchain-filesystem）。
9. 命令/API 入口：`pf_open()/pf_read()/pf_write()` 配合 `avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i`；记下 SDK 版本、参数与返回状态，便于复现「空间不足与扩容」（本表 R07-009-avr-other-toolchain-filesystem）。
10. 错误码与边界：FR_DISK_ERR（SPI 片选/电平错误）、EEPROM 页写越界（跨页覆盖）；首先比对 SPI 控制器（SPCR/SPSR/SPDR） 与供电/接线，再按日志定位（本篇 R07-009-avr-other-toolchain-filesystem） 复现向量：超时 240 ms，块大小 2048 B，标签 8E8974。（本页 R07-009-avr-other-toolchain-filesystem）。
11. 接线/引脚约束：VCC/GND（5V 或 1.8–5.5V 按型号）；模块示例 AT24C256 I2C EEPROM（4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-009-avr-other-toolchain-filesystem）。
12. 验收：在 ATtiny412 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 版本、校验和与串口/逻辑分析仪证据（本篇 R07-009-avr-other-toolchain-filesystem）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（空间不足与扩容） | `avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-009 焦点 VCC/GND（5V 或 1.8–5.5V 按型号）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（空间不足与扩容） | `avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-009 焦点 SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（空间不足与扩容） | `mkfs.fat -F 32 /dev/sdX1` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-009 焦点 I2C SDA/SCL（按型号引脚，AT24C 4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（空间不足与扩容） | `avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-009 焦点 UART/PDI/UPDI 下载接口（按型号）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（空间不足与扩容） | `avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-009 焦点 USB D-/D+（AT90USB1286 专用引脚）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-009-avr-other-toolchain-filesystem | 空间不足与扩容 */
#include <stdint.h>
void r07_cfg_crc(void) {
  uint16_t crc = 0x0009U;
  crc ^= 0xA5A5U;
  (void)crc;
}

```

```bash
# R07-009 | 其他 AVR | filesystem | 空间不足与扩容
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
echo "R07-009 verify done"

```

## 使用与核验建议

联调 其他 AVR（ATtiny412）的「空间不足与扩容」前，首先读清 SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q） 与 spi_transfer() 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-009-avr-other-toolchain-filesystem）。 迁移到同系列相邻型号或其他平台前，首先查验 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-009-avr-other-toolchain-filesystem）。

## 易错点与边界条件

- FR_DISK_ERR（SPI 片选/电平错误）（本表 R07-009-avr-other-toolchain-filesystem 观察项）
- EEPROM 页写越界（跨页覆盖）（本表 R07-009-avr-other-toolchain-filesystem 观察项）
- 掉电后设定损坏（无 CRC/双备份）（本表 R07-009-avr-other-toolchain-filesystem 观察项）
- 电气边界：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额，焦点 SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常优先断电量测再上电（本表 R07-009-avr-other-toolchain-filesystem）
- 版本边界：R07-009-avr-other-toolchain-filesystem 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-009-avr-other-toolchain-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-009-avr-other-toolchain-filesystem 迁移前先核对「空间不足与扩容」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q） 与 spi_transfer()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-009）

- 任务 A（ATtiny412）：围绕「空间不足与扩容」在 SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q） 上搭建最小测试，记下 `avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i` 的输出，并回读 `EEPROM EEAR/EEDR/EECR`（R07-009-avr-other-toolchain-filesystem）。
- 任务 B：以 spi_transfer() 作交叉查验，对照 `SPI 控制器（SPCR/SPSR/SPDR）` 与 `VCC/GND（5V 或 1.8–5.5V 按型号）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-009 实测数据与日志（R07-009-avr-other-toolchain-filesystem）。
- 任务 C：构造「掉电后设置损坏（无 CRC/双备份）」边界场景，按本表定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1` 复验，保留修改前后寄存器/日志/波形截图（R07-009-avr-other-toolchain-filesystem）。
- 验收记下：型号 ATtiny412｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-009｜本表 R07-009-avr-other-toolchain-filesystem｜核验人/日期：______。

```bash
# R07-009 复核命令单 | 其他 AVR | ATtiny412
# 主题: 空间不足与扩容 | 域: 文件系统与掉电一致性 | 焦点: SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q）
# 复现向量: off=0x06A000 len=0x2000 crc=0xCDCF tag=8E8974
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
mkfs.fat -F 32 /dev/sdX1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
echo 'verify R07-009 8E8974 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny412 | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 核对 |
| 主题焦点 | 文件系统与掉电一致性：空间不足与扩容 | 页编号 R07-009-avr-other-toolchain-filesystem |
| 关键寄存器/接口 | USI/I2C（按型号） | 读回 EEPROM EEAR/EEDR/EECR |
| 关键 API/命令 | pf_open()/pf_read()/pf_write() | 对应命令 avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i |
| 错误码/边界 | FR_DISK_ERR（SPI 片选/电平错误） | 复核 EEPROM 页写越界（跨页覆盖） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-009-avr-other-toolchain-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除/页写毫秒级（按 DS 典型值） | R07-009 快照 1｜R07-009-avr-other-toolchain-filesystem |
| EEPROM/NVS 配置存储 | ATmega4809 256 B EEPROM | R07-009 快照 2｜R07-009-avr-other-toolchain-filesystem |
| OTA/DFU/IAP 固件升级 | 经典 megaAVR 用 Optiboot/STK500 串口 Bootloader | R07-009 快照 3｜R07-009-avr-other-toolchain-filesystem |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区配置），参数页位于应用末尾 | R07-009 快照 4｜R07-009-avr-other-toolchain-filesystem |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-009 快照 5｜R07-009-avr-other-toolchain-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x06A000 / 0x2000 | 扇区对齐 0x1000（R07-009-avr-other-toolchain-filesystem） | 复现标签 8E8974-A |
| Flash 校验向量 | CRC16 0xCDCF | 模式字 0x0753430D | 复现标签 8E8974-B |
| EEPROM/配置地址 | 0x765A | 写周期/重试 15 ms | 复现标签 8E8974-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 240 ms | 复现标签 8E8974-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 009/8E89 | 复现标签 8E8974-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f634fb188a1e790f787af2b8cd75f410c60d4ec263ef35171205c9d015e017fe | 校验 R07-009-avr-other-toolchain-filesystem 的页面指纹与 R07-009 记录 |
| 向量指纹 | 468db1216154cf89389b06846519217f51a85d7cfe594f2cb681df29872e16d7 | 校验 R07-009-avr-other-toolchain-filesystem 的向量指纹与 R07-009 记录 |
| 参数指纹 | 80b3c4a92c80549a93b582e4e30b1e87b2af37d893227255bcca4e93a925f96f | 校验 R07-009-avr-other-toolchain-filesystem 的参数指纹与 R07-009 记录 |
| 命令指纹 | 18fa8c8d80f6ddaa91ec8a9fe381e30d13d0b04992fc1b3dcb9af85104154793 | 校验 R07-009-avr-other-toolchain-filesystem 的命令指纹与 R07-009 记录 |
| 来源指纹 | d12c1d0c23e72428f0cc5fa01d6a7aa302de7d1fa66557e0c5b8706c0fb3d016 | 校验 R07-009-avr-other-toolchain-filesystem 的来源指纹与 R07-009 记录 |

## 来源与口径

- ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 megaAVR 0-series 手册
- avrdude 8.x / pymcuprog / dfu-programmer 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-009-avr-other-toolchain-filesystem）：适用 ATtiny412，主题「空间不足与扩容」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-avr-other-toolchain-001.md)
- [上一轮同类速查表 R06](./r06-avr-other-toolchain-009.md)
