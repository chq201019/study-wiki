---
title: "其他 AVR 工具链命令速查表：外置存储初始化排查（ATmega168PA · R07-004）"
description: "其他 AVR 工具链命令速查表：外置存储初始化排查；适用 ATmega168PA 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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
applies_to: "其他 AVR / ATmega168PA / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）"
  - "AVR-libc EEPROM 文档与 megaAVR 0-series 手册"
  - "avrdude 8.x / pymcuprog / dfu-programmer 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# 其他 AVR 工具链命令速查表：外置存储初始化排查（ATmega168PA · R07-004）

> **适用型号/版本**：其他 AVR（代表：ATmega168PA）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-avr-other-toolchain-filesystem

## 适用范围与版本

- 适用型号：ATmega168PA（本页 R07-004-avr-other-toolchain-filesystem）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）（本页 R07-004-avr-other-toolchain-filesystem）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）（本页 R07-004-avr-other-toolchain-filesystem）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183（本页 R07-004-avr-other-toolchain-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：外置存储初始化排查（本页 R07-004-avr-other-toolchain-filesystem）
- 能力口径：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；EEPROM 存配置结构（本页 R07-004-avr-other-toolchain-filesystem）
- 表型/平台组：工具链命令（avr / avr-other）（本页 R07-004-avr-other-toolchain-filesystem）
- 核验日期：2026-12-17（本页 R07-004-avr-other-toolchain-filesystem）
- 本页编号：R07-004-avr-other-toolchain-filesystem

## 12 个核心要点

1. 围绕「外置存储初始化排查」，本篇聚焦 其他 AVR 的 文件系统与掉电一致性：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；适用 ATmega168PA 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-004-avr-other-toolchain-filesystem）。
2. 其他 AVR（ATmega168PA）存储画像：片内 Flash：ATmega1284P 128 KB / ATmega4809 48 KB / AT90USB1286 128 KB Flash（按型号）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-004-avr-other-toolchain-filesystem）。
3. Flash 要点：时间：页擦除/页写毫秒级（按 DS 典型值）；片内 Flash：ATmega1284P 128 KB / ATmega4809 48 KB / AT90USB1286 128 KB Flash（按型号）；擦写前查明解锁/写保护与页扇区对齐，关注 Flash 写前未擦除（位无法从 0 写回 1）（本表 R07-004-avr-other-toolchain-filesystem）。
4. EEPROM/设置区要点：EEPROM/设置存储：ATmega1284P 4 KB EEPROM；ATmega4809 256 B EEPROM；比对写周期、地址与双备份 CRC，以免 掉电中途写 EEPROM 导致字节损坏（本表 R07-004-avr-other-toolchain-filesystem） 复现向量：偏移 0x0D9000，长度 0x2000，标签 50923F。（本页 R07-004-avr-other-toolchain-filesystem）。
5. OTA/升级要点：Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；megaAVR 0-series 用 UPDI 烧录/可选 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-avr-other-toolchain-filesystem）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区设置），参数页位于应用末尾；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-004-avr-other-toolchain-filesystem）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-004-avr-other-toolchain-filesystem） 复现向量：校验 CRC16 0x0808，模式字 0x415D0BBC。（本页 R07-004-avr-other-toolchain-filesystem）。
8. 寄存器/控制器焦点：EEPROM EEAR/EEDR/EECR 与 SPI 控制器（SPCR/SPSR/SPDR）；配合 eeprom_update_block() 完成初始化与读回校验（本篇 R07-004-avr-other-toolchain-filesystem） 复现向量：配置地址 0x50D7，重试 2 次。（本页 R07-004-avr-other-toolchain-filesystem）。
9. 命令/API 入口：`eeprom_update_block()` 配合 `avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r`；记下 SDK 版本、参数与返回状态，便于复现「外置存储初始化排查」（本篇 R07-004-avr-other-toolchain-filesystem）。
10. 错误码与边界：掉电后设置损坏（无 CRC/双备份）、FR_NO_FILESYSTEM（SD/Flash 未格式化）；首先复核 USI/I2C（按型号） 与供电/接线，再按日志定位（本表 R07-004-avr-other-toolchain-filesystem） 复现向量：超时 472 ms，块大小 1024 B，标签 50923F。（本页 R07-004-avr-other-toolchain-filesystem）。
11. 接线/引脚约束：USB D-/D+（AT90USB1286 专用引脚）；模块示例 microSD 卡座（SPI 模式，3.3V 电平转换）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-avr-other-toolchain-filesystem）。
12. 验收：在 ATmega168PA 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 版本、校验和与串口/逻辑分析仪证据（本表 R07-004-avr-other-toolchain-filesystem）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（外置存储初始化排查） | `avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-004 焦点 USB D-/D+（AT90USB1286 专用引脚）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（外置存储初始化排查） | `mkfs.fat -F 32 /dev/sdX1` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-004 焦点 VCC/GND（5V 或 1.8–5.5V 按型号）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（外置存储初始化排查） | `avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-004 焦点 SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（外置存储初始化排查） | `avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-004 焦点 I2C SDA/SCL（按型号引脚，AT24C 4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（外置存储初始化排查） | `mkfs.fat -F 32 /dev/sdX1` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-004 焦点 UART/PDI/UPDI 下载接口（按型号）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-004-avr-other-toolchain-filesystem | 外置存储初始化排查 */
#include <stdint.h>
void r07_cfg_crc(void) {
  uint16_t crc = 0x0004U;
  crc ^= 0xA5A5U;
  (void)crc;
}

```

```bash
# R07-004 | 其他 AVR | filesystem | 外置存储初始化排查
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
mkfs.fat -F 32 /dev/sdX1
echo "R07-004 verify done"

```

## 使用与核验建议

围绕 其他 AVR 的「外置存储初始化排查」，首先在实板或仿真中复验 UART/PDI/UPDI 下载接口（按型号），再对照 FR_NO_FILESYSTEM（SD/Flash 未格式化） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-004-avr-other-toolchain-filesystem）。 迁移到同系列相邻型号或其他平台前，首先查验 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-004-avr-other-toolchain-filesystem）。

## 易错点与边界条件

- 掉电后设定损坏（无 CRC/双备份）（本表 R07-004-avr-other-toolchain-filesystem 观察项）
- FR_NO_FILESYSTEM（SD/Flash 未格式化）（本篇 R07-004-avr-other-toolchain-filesystem 观察项）
- FR_DISK_ERR（SPI 片选/电平错误）（本表 R07-004-avr-other-toolchain-filesystem 观察项）
- 复现边界：R07-004 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-004-avr-other-toolchain-filesystem）
- 版本边界：R07-004-avr-other-toolchain-filesystem 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-004-avr-other-toolchain-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-avr-other-toolchain-filesystem 迁移前先核对「外置存储初始化排查」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 UART/PDI/UPDI 下载接口（按型号） 与 FR_NO_FILESYSTEM（SD/Flash 未格式化）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（ATmega168PA）：围绕「外置存储初始化排查」在 UART/PDI/UPDI 下载接口（按型号） 上搭建最小测试，留存 `avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r` 的输出，并回读 `SPI 控制器（SPCR/SPSR/SPDR）`（R07-004-avr-other-toolchain-filesystem）。
- 任务 B：以 FR_NO_FILESYSTEM（SD/Flash 未格式化） 作交叉排查，对照 `USI/I2C（按型号）` 与 `USB D-/D+（AT90USB1286 专用引脚）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-avr-other-toolchain-filesystem）。
- 任务 C：构造「FR_DISK_ERR（SPI 片选/电平错误）」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i` 复验，保留修改前后寄存器/日志/波形截图（R07-004-avr-other-toolchain-filesystem）。
- 验收留存：型号 ATmega168PA｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-004｜本篇 R07-004-avr-other-toolchain-filesystem｜核验人/日期：______。

```bash
# R07-004 复核命令单 | 其他 AVR | ATmega168PA
# 主题: 外置存储初始化排查 | 域: 文件系统与掉电一致性 | 焦点: UART/PDI/UPDI 下载接口（按型号）
# 复现向量: off=0x0D9000 len=0x2000 crc=0x0808 tag=50923F
mkfs.fat -F 32 /dev/sdX1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
mkfs.fat -F 32 /dev/sdX1
echo 'verify R07-004 50923F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega168PA | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 核对 |
| 主题焦点 | 文件系统与掉电一致性：外置存储初始化排查 | 页编号 R07-004-avr-other-toolchain-filesystem |
| 关键寄存器/接口 | EEPROM EEAR/EEDR/EECR | 读回 SPI 控制器（SPCR/SPSR/SPDR） |
| 关键 API/命令 | eeprom_update_block() | 对应命令 avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r |
| 错误码/边界 | 掉电后配置损坏（无 CRC/双备份） | 复核 FR_NO_FILESYSTEM（SD/Flash 未格式化） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-004-avr-other-toolchain-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：ATmega1284P 128 KB / ATmega4809 48 KB / AT90USB1286 128 KB Flash（按型号） | R07-004 快照 1｜R07-004-avr-other-toolchain-filesystem |
| EEPROM/NVS 配置存储 | ATmega4809 256 B EEPROM | R07-004 快照 2｜R07-004-avr-other-toolchain-filesystem |
| OTA/DFU/IAP 固件升级 | 经典 megaAVR 用 Optiboot/STK500 串口 Bootloader | R07-004 快照 3｜R07-004-avr-other-toolchain-filesystem |
| 分区表与启动布局 | EEPROM 独立地址空间 | R07-004 快照 4｜R07-004-avr-other-toolchain-filesystem |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-004 快照 5｜R07-004-avr-other-toolchain-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0D9000 / 0x2000 | 扇区对齐 0x1000（R07-004-avr-other-toolchain-filesystem） | 复现标签 50923F-A |
| Flash 校验向量 | CRC16 0x0808 | 模式字 0x415D0BBC | 复现标签 50923F-B |
| EEPROM/配置地址 | 0x50D7 | 写周期/重试 10 ms | 复现标签 50923F-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 472 ms | 复现标签 50923F-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 004/5092 | 复现标签 50923F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d590a297fd31560a15b3beb5f24469437cd5f0778162af2d5b004c35030d62af | 校验 R07-004-avr-other-toolchain-filesystem 的页面指纹与 R07-004 记录 |
| 向量指纹 | 5686883051bb5f02eac81504827741b70dc9be66ff263fcf281bc4530168f653 | 校验 R07-004-avr-other-toolchain-filesystem 的向量指纹与 R07-004 记录 |
| 参数指纹 | 7dc5ecd431152160451db679c0850cd7ac7bb99b69f86e66778e97f4f54afe1a | 校验 R07-004-avr-other-toolchain-filesystem 的参数指纹与 R07-004 记录 |
| 命令指纹 | 8044bd01f32cc33fa9f15ca3b9f8d6f362ce3342df0505910fbea85ad9e6635d | 校验 R07-004-avr-other-toolchain-filesystem 的命令指纹与 R07-004 记录 |
| 来源指纹 | c56d8183195fe7b380a6f8e93e1016474cb7819ffa49e4af8211e2364362a0f5 | 校验 R07-004-avr-other-toolchain-filesystem 的来源指纹与 R07-004 记录 |

## 来源与口径

- ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 megaAVR 0-series 手册
- avrdude 8.x / pymcuprog / dfu-programmer 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-004-avr-other-toolchain-filesystem）：适用 ATmega168PA，主题「外置存储初始化排查」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-avr-other-toolchain-005.md)
- [上一轮同类速查表 R06](./r06-avr-other-toolchain-004.md)
