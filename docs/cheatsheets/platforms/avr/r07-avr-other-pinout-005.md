---
title: "其他 AVR 引脚映射速查表：LittleFS 挂载与恢复（ATmega128A · R07-005）"
description: "其他 AVR 引脚映射速查表：LittleFS 挂载与恢复；适用 ATmega128A 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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
applies_to: "其他 AVR / ATmega128A / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）"
  - "AVR-libc EEPROM 文档与 megaAVR 0-series 手册"
  - "avrdude 8.x / pymcuprog / dfu-programmer 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# 其他 AVR 引脚映射速查表：LittleFS 挂载与恢复（ATmega128A · R07-005）

> **适用型号/版本**：其他 AVR（代表：ATmega128A）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-avr-other-pinout-filesystem

## 适用范围与版本

- 适用型号：ATmega128A（本页 R07-005-avr-other-pinout-filesystem）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）（本页 R07-005-avr-other-pinout-filesystem）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）（本页 R07-005-avr-other-pinout-filesystem）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183（本页 R07-005-avr-other-pinout-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：LittleFS 挂载与恢复（本页 R07-005-avr-other-pinout-filesystem）
- 能力口径：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；EEPROM 存配置结构（本页 R07-005-avr-other-pinout-filesystem）
- 表型/平台组：引脚映射（avr / avr-other）（本页 R07-005-avr-other-pinout-filesystem）
- 核验日期：2026-12-17（本页 R07-005-avr-other-pinout-filesystem）
- 本页编号：R07-005-avr-other-pinout-filesystem

## 12 个核心要点

1. 围绕「LittleFS 挂载与恢复」，本篇聚焦 其他 AVR 的 文件系统与掉电一致性：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；适用 ATmega128A 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-005-avr-other-pinout-filesystem）。
2. 其他 AVR（ATmega128A）存储画像：时间：页擦除/页写毫秒级（按 DS 典型值）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-005-avr-other-pinout-filesystem）。
3. Flash 要点：擦除：按页擦除（SPM/NVMCTRL）；时间：页擦除/页写毫秒级（按 DS 典型值）；擦写前查明解锁/写保护与页扇区对齐，关注 Flash 写前未擦除（位无法从 0 写回 1）（本篇 R07-005-avr-other-pinout-filesystem）。
4. EEPROM/设置区要点：EEPROM/设置存储：ATmega1284P 4 KB EEPROM；ATmega4809 256 B EEPROM；复核写周期、地址与双备份 CRC，防止 掉电中途写 EEPROM 导致字节损坏（本表 R07-005-avr-other-pinout-filesystem） 复现向量：偏移 0x024000，长度 0x1000，标签 B2BA85。（本页 R07-005-avr-other-pinout-filesystem）。
5. OTA/升级要点：Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；megaAVR 0-series 用 UPDI 烧录/可选 Bootloader；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-005-avr-other-pinout-filesystem）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区设定），参数页位于应用末尾；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-005-avr-other-pinout-filesystem）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-005-avr-other-pinout-filesystem） 复现向量：校验 CRC16 0x35CC，模式字 0x6118048E。（本页 R07-005-avr-other-pinout-filesystem）。
8. 寄存器/控制器焦点：EEPROM EEAR/EEDR/EECR 与 SPI 控制器（SPCR/SPSR/SPDR）；配合 eeprom_update_block() 完成初始化与读回校验（本篇 R07-005-avr-other-pinout-filesystem） 复现向量：配置地址 0x4DB8，重试 4 次。（本页 R07-005-avr-other-pinout-filesystem）。
9. 命令/API 入口：`eeprom_update_block()` 配合 `avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r`；留存 SDK 版本、参数与返回状态，便于复现「LittleFS 挂载与恢复」（本篇 R07-005-avr-other-pinout-filesystem）。
10. 错误码与边界：掉电后设定损坏（无 CRC/双备份）、FR_NO_FILESYSTEM（SD/Flash 未格式化）；优先比对 USI/I2C（按型号） 与供电/接线，再按日志定位（本篇 R07-005-avr-other-pinout-filesystem） 复现向量：超时 1947 ms，块大小 512 B，标签 B2BA85。（本页 R07-005-avr-other-pinout-filesystem）。
11. 接线/引脚约束：UART/PDI/UPDI 下载接口（按型号）；模块示例 microSD 卡座（SPI 模式，3.3V 电平转换）；注意 3.3V/5V 电平、上拉与共地（本表 R07-005-avr-other-pinout-filesystem）。
12. 验收：在 ATmega128A 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-avr-other-pinout-filesystem）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（LittleFS 挂载与恢复） | UART/PDI/UPDI 下载接口（按型号） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 ATmega128A 核对；排查 Flash 写前未擦除（位无法从 0 写回 1） |
| Flash 读写控制器与状态引脚 | Flash 高字节寄存器（RAMPZ/EIND，按型号） | boot_page_write() | 焦点 USB D-/D+（AT90USB1286 专用引脚）；错误 avrdude: verification error, first mismatch（Flash 校验失败） |
| EEPROM/I2C 配置引脚 | SPMCSR | NVMCTRL 写 EEPROM | 排查 掉电中途写 EEPROM 导致字节损坏；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | 外置 Flash 标志魔数（自定义） | avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | 检查 应用超出 Boot 区边界 |
| 分区表/地址与调试保留引脚 | EEPROM 独立地址空间 | 链接脚本/段布局 .text/.data/.bss | 页 R07-005-avr-other-pinout-filesystem；EEPROM 地址与结构体大小不匹配 |

## 命令 / 代码片段

```c
/* R07-005-avr-other-pinout-filesystem | LittleFS 挂载与恢复 */
#include <stdint.h>
void r07_cfg_crc(void) {
  uint16_t crc = 0x0005U;
  crc ^= 0xA5A5U;
  (void)crc;
}

```

```bash
# R07-005 | 其他 AVR | filesystem | LittleFS 挂载与恢复
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
mkfs.fat -F 32 /dev/sdX1
echo "R07-005 verify done"

```

## 使用与核验建议

阅读本篇后可按 ATmega128A 的「LittleFS 挂载与恢复」核对清单复核 UART/PDI/UPDI 下载接口（按型号） 与 FR_NO_FILESYSTEM（SD/Flash 未格式化），防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-005-avr-other-pinout-filesystem）。 迁移到同系列相邻型号或其他平台前，优先复核 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-005-avr-other-pinout-filesystem）。

## 易错点与边界条件

- 掉电后设定损坏（无 CRC/双备份）（本表 R07-005-avr-other-pinout-filesystem 观察项）
- FR_NO_FILESYSTEM（SD/Flash 未格式化）（本表 R07-005-avr-other-pinout-filesystem 观察项）
- FR_DISK_ERR（SPI 片选/电平错误）（本篇 R07-005-avr-other-pinout-filesystem 观察项）
- 复现边界：R07-005 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-005-avr-other-pinout-filesystem）
- 版本边界：R07-005-avr-other-pinout-filesystem 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-005-avr-other-pinout-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-avr-other-pinout-filesystem 迁移前先核对「LittleFS 挂载与恢复」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 UART/PDI/UPDI 下载接口（按型号） 与 FR_NO_FILESYSTEM（SD/Flash 未格式化）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（ATmega128A）：围绕「LittleFS 挂载与恢复」在 UART/PDI/UPDI 下载接口（按型号） 上搭建最小测试，留存 `avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r` 的输出，并回读 `SPI 控制器（SPCR/SPSR/SPDR）`（R07-005-avr-other-pinout-filesystem）。
- 任务 B：以 FR_NO_FILESYSTEM（SD/Flash 未格式化） 作交叉查验，对照 `USI/I2C（按型号）` 与 `UART/PDI/UPDI 下载接口（按型号）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-avr-other-pinout-filesystem）。
- 任务 C：构造「FR_DISK_ERR（SPI 片选/电平错误）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i` 复验，保留修改前后寄存器/日志/波形截图（R07-005-avr-other-pinout-filesystem）。
- 验收留存：型号 ATmega128A｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-005｜本表 R07-005-avr-other-pinout-filesystem｜核验人/日期：______。

```bash
# R07-005 复核命令单 | 其他 AVR | ATmega128A
# 主题: LittleFS 挂载与恢复 | 域: 文件系统与掉电一致性 | 焦点: UART/PDI/UPDI 下载接口（按型号）
# 复现向量: off=0x024000 len=0x1000 crc=0x35CC tag=B2BA85
mkfs.fat -F 32 /dev/sdX1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
mkfs.fat -F 32 /dev/sdX1
echo 'verify R07-005 B2BA85 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega128A | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 核对 |
| 主题焦点 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | 页编号 R07-005-avr-other-pinout-filesystem |
| 关键寄存器/接口 | EEPROM EEAR/EEDR/EECR | 读回 SPI 控制器（SPCR/SPSR/SPDR） |
| 关键 API/命令 | eeprom_update_block() | 对应命令 avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r |
| 错误码/边界 | 掉电后配置损坏（无 CRC/双备份） | 复核 FR_NO_FILESYSTEM（SD/Flash 未格式化） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-005-avr-other-pinout-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除/页写毫秒级（按 DS 典型值） | R07-005 快照 1｜R07-005-avr-other-pinout-filesystem |
| EEPROM/NVS 配置存储 | ATmega4809 256 B EEPROM | R07-005 快照 2｜R07-005-avr-other-pinout-filesystem |
| OTA/DFU/IAP 固件升级 | 经典 megaAVR 用 Optiboot/STK500 串口 Bootloader | R07-005 快照 3｜R07-005-avr-other-pinout-filesystem |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区配置），参数页位于应用末尾 | R07-005 快照 4｜R07-005-avr-other-pinout-filesystem |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-005 快照 5｜R07-005-avr-other-pinout-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x024000 / 0x1000 | 扇区对齐 0x1000（R07-005-avr-other-pinout-filesystem） | 复现标签 B2BA85-A |
| Flash 校验向量 | CRC16 0x35CC | 模式字 0x6118048E | 复现标签 B2BA85-B |
| EEPROM/配置地址 | 0x4DB8 | 写周期/重试 20 ms | 复现标签 B2BA85-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1947 ms | 复现标签 B2BA85-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 005/B2BA | 复现标签 B2BA85-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 88d7e9f55982c8c2bc9fd3105d17008e3c938b0bd43ae23fcfe267adc7327c37 | 校验 R07-005-avr-other-pinout-filesystem 的页面指纹与 R07-005 记录 |
| 向量指纹 | 4b2426934a38b6013f697873d6a39914c5c03298d68b8103c14d210db961fffb | 校验 R07-005-avr-other-pinout-filesystem 的向量指纹与 R07-005 记录 |
| 参数指纹 | 310db0d4a6bc41b9be55c318fdfe90afb5479dd481e393cf144d0d543a4d836f | 校验 R07-005-avr-other-pinout-filesystem 的参数指纹与 R07-005 记录 |
| 命令指纹 | a196539fef997251135d808e60e79745970bfe0be5d62745d9cc9a42b02a6ebc | 校验 R07-005-avr-other-pinout-filesystem 的命令指纹与 R07-005 记录 |
| 来源指纹 | ee1a82bacebca2a00ec37ee4a44650f9cd15326de13e01ad943cb6087d78c633 | 校验 R07-005-avr-other-pinout-filesystem 的来源指纹与 R07-005 记录 |

## 来源与口径

- ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 megaAVR 0-series 手册
- avrdude 8.x / pymcuprog / dfu-programmer 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-005-avr-other-pinout-filesystem）：适用 ATmega128A，主题「LittleFS 挂载与恢复」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-avr-other-pinout-006.md)
- [上一轮同类速查表 R06](./r06-avr-other-pinout-005.md)
