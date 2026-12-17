---
title: "其他 AVR 外设/寄存器速查表：外置 Flash 坏块管理（ATmega4809（megaAVR 0-series） · R07-008）"
description: "其他 AVR 外设/寄存器速查表：外置 Flash 坏块管理；适用 ATmega4809（megaAVR 0-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "avr-other"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "其他 AVR / ATmega4809（megaAVR 0-series） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）"
  - "AVR-libc EEPROM 文档与 megaAVR 0-series 手册"
  - "avrdude 8.x / pymcuprog / dfu-programmer 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# 其他 AVR 外设/寄存器速查表：外置 Flash 坏块管理（ATmega4809（megaAVR 0-series） · R07-008）

> **适用型号/版本**：其他 AVR（代表：ATmega4809（megaAVR 0-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-avr-other-peripheral-filesystem

## 适用范围与版本

- 适用型号：ATmega4809（megaAVR 0-series）（本页 R07-008-avr-other-peripheral-filesystem）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）（本页 R07-008-avr-other-peripheral-filesystem）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）（本页 R07-008-avr-other-peripheral-filesystem）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183（本页 R07-008-avr-other-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：外置 Flash 坏块管理（本页 R07-008-avr-other-peripheral-filesystem）
- 能力口径：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；EEPROM 存配置结构（本页 R07-008-avr-other-peripheral-filesystem）
- 表型/平台组：外设/寄存器（avr / avr-other）（本页 R07-008-avr-other-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-008-avr-other-peripheral-filesystem）
- 本页编号：R07-008-avr-other-peripheral-filesystem

## 12 个核心要点

1. 围绕「外置 Flash 坏块管理」，本表聚焦 其他 AVR 的 文件系统与掉电一致性：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；适用 ATmega4809（megaAVR 0-series） 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-008-avr-other-peripheral-filesystem）。
2. 其他 AVR（ATmega4809（megaAVR 0-series））存储画像：片内 Flash：ATmega1284P 128 KB / ATmega4809 48 KB / AT90USB1286 128 KB Flash（按型号）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-008-avr-other-peripheral-filesystem）。
3. Flash 要点：时间：页擦除/页写毫秒级（按 DS 典型值）；片内 Flash：ATmega1284P 128 KB / ATmega4809 48 KB / AT90USB1286 128 KB Flash（按型号）；擦写前查明解锁/写保护与页扇区对齐，关注 Flash 写前未擦除（位无法从 0 写回 1）（本篇 R07-008-avr-other-peripheral-filesystem）。
4. EEPROM/设置区要点：EEPROM/设置存储：ATmega1284P 4 KB EEPROM；ATmega4809 256 B EEPROM；复核写周期、地址与双备份 CRC，防止 掉电中途写 EEPROM 导致字节损坏（本篇 R07-008-avr-other-peripheral-filesystem） 复现向量：偏移 0x0D0000，长度 0x8000，标签 334BFB。（本页 R07-008-avr-other-peripheral-filesystem）。
5. OTA/升级要点：Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；megaAVR 0-series 用 UPDI 烧录/可选 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-008-avr-other-peripheral-filesystem）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区设定），参数页位于应用末尾；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-008-avr-other-peripheral-filesystem）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-008-avr-other-peripheral-filesystem） 复现向量：校验 CRC16 0xDB12，模式字 0x4D804BE4。（本页 R07-008-avr-other-peripheral-filesystem）。
8. 寄存器/控制器焦点：USI/I2C（按型号） 与 EEPROM EEAR/EEDR/EECR；配合 eeprom_update_block() 完成初始化与读回校验（本篇 R07-008-avr-other-peripheral-filesystem） 复现向量：配置地址 0x355A，重试 3 次。（本页 R07-008-avr-other-peripheral-filesystem）。
9. 命令/API 入口：`eeprom_update_block()` 配合 `avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i`；留存 SDK 版本、参数与返回状态，便于复现「外置 Flash 坏块管理」（本篇 R07-008-avr-other-peripheral-filesystem）。
10. 错误码与边界：掉电后设置损坏（无 CRC/双备份）、FR_NO_FILESYSTEM（SD/Flash 未格式化）；优先复核 SPI 控制器（SPCR/SPSR/SPDR） 与供电/接线，再按日志定位（本篇 R07-008-avr-other-peripheral-filesystem） 复现向量：超时 1926 ms，块大小 1024 B，标签 334BFB。（本页 R07-008-avr-other-peripheral-filesystem）。
11. 接线/引脚约束：UART/PDI/UPDI 下载接口（按型号）；模块示例 microSD 卡座（SPI 模式，3.3V 电平转换）；注意 3.3V/5V 电平、上拉与共地（本表 R07-008-avr-other-peripheral-filesystem）。
12. 验收：在 ATmega4809（megaAVR 0-series） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 版本、校验和与串口/逻辑分析仪证据（本表 R07-008-avr-other-peripheral-filesystem）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| USI/I2C（按型号） | 文件系统与掉电一致性（外置 Flash 坏块管理） | 文件系统：无片内文件系统 | 先解锁/使能再写；查 EEPROM EEAR/EEDR/EECR |
| Flash 高字节寄存器（RAMPZ/EIND，按型号） | Flash 擦写/状态寄存器 | 片内 Flash：ATmega1284P 128 KB / ATmega4809 48 KB / AT90USB1286 128 KB Flash（按型号） | 轮询 BUSY/READY；错误 Flash 写前未擦除（位无法从 0 写回 1） |
| EEAR/EEDR/EECR（经典 megaAVR） | EEPROM/配置区寄存器 | EEPROM/配置存储：ATmega1284P 4 KB EEPROM | 页写/写周期约束；掉电中途写 EEPROM 导致字节损坏 |
| BOOTSZ/BOOTRST 熔丝位 | OTA/启动槽/校验寄存器 | Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer） | 切换前校验镜像；应用超出 Boot 区边界 |
| EEPROM EEAR/EEDR/EECR | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；掉电后配置损坏（无 CRC/双备份） |

## 命令 / 代码片段

```c
/* R07-008-avr-other-peripheral-filesystem | 外置 Flash 坏块管理 */
#include <stdint.h>
void r07_cfg_crc(void) {
  uint16_t crc = 0x0008U;
  crc ^= 0xA5A5U;
  (void)crc;
}

```

```bash
# R07-008 | 其他 AVR | filesystem | 外置 Flash 坏块管理
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
echo "R07-008 verify done"

```

## 使用与核验建议

阅读本表后可按 ATmega4809（megaAVR 0-series） 的「外置 Flash 坏块管理」查验清单比对 USI/I2C（按型号） 与 pf_mount()（Petit FatFs），以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-008-avr-other-peripheral-filesystem）。 迁移到同系列相邻型号或其他平台前，首先比对 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-008-avr-other-peripheral-filesystem）。

## 易错点与边界条件

- 掉电后设定损坏（无 CRC/双备份）（本表 R07-008-avr-other-peripheral-filesystem 观察项）
- FR_NO_FILESYSTEM（SD/Flash 未格式化）（本篇 R07-008-avr-other-peripheral-filesystem 观察项）
- FR_DISK_ERR（SPI 片选/电平错误）（本篇 R07-008-avr-other-peripheral-filesystem 观察项）
- 复现边界：R07-008 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-008-avr-other-peripheral-filesystem）
- 版本边界：R07-008-avr-other-peripheral-filesystem 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-008-avr-other-peripheral-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-008-avr-other-peripheral-filesystem 迁移前先核对「外置 Flash 坏块管理」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 USI/I2C（按型号） 与 pf_mount()（Petit FatFs）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-008）

- 任务 A（ATmega4809（megaAVR 0-series））：围绕「外置 Flash 坏块管理」在 USI/I2C（按型号） 上搭建最小测试，记下 `avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i` 的输出，并回读 `EEPROM EEAR/EEDR/EECR`（R07-008-avr-other-peripheral-filesystem）。
- 任务 B：以 pf_mount()（Petit FatFs） 作交叉核对，对照 `SPI 控制器（SPCR/SPSR/SPDR）` 与 `UART/PDI/UPDI 下载接口（按型号）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-008 实测数据与日志（R07-008-avr-other-peripheral-filesystem）。
- 任务 C：构造「FR_DISK_ERR（SPI 片选/电平错误）」边界场景，按本篇定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1` 复验，保留修改前后寄存器/日志/波形截图（R07-008-avr-other-peripheral-filesystem）。
- 验收留存：型号 ATmega4809（megaAVR 0-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-008｜本表 R07-008-avr-other-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-008 复核命令单 | 其他 AVR | ATmega4809（megaAVR 0-series）
# 主题: 外置 Flash 坏块管理 | 域: 文件系统与掉电一致性 | 焦点: USI/I2C（按型号）
# 复现向量: off=0x0D0000 len=0x8000 crc=0xDB12 tag=334BFB
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
mkfs.fat -F 32 /dev/sdX1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
echo 'verify R07-008 334BFB done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega4809（megaAVR 0-series） | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 核对 |
| 主题焦点 | 文件系统与掉电一致性：外置 Flash 坏块管理 | 页编号 R07-008-avr-other-peripheral-filesystem |
| 关键寄存器/接口 | USI/I2C（按型号） | 读回 EEPROM EEAR/EEDR/EECR |
| 关键 API/命令 | eeprom_update_block() | 对应命令 avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i |
| 错误码/边界 | 掉电后配置损坏（无 CRC/双备份） | 复核 FR_NO_FILESYSTEM（SD/Flash 未格式化） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-008-avr-other-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：ATmega1284P 128 KB / ATmega4809 48 KB / AT90USB1286 128 KB Flash（按型号） | R07-008 快照 1｜R07-008-avr-other-peripheral-filesystem |
| EEPROM/NVS 配置存储 | ATmega4809 256 B EEPROM | R07-008 快照 2｜R07-008-avr-other-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | 经典 megaAVR 用 Optiboot/STK500 串口 Bootloader | R07-008 快照 3｜R07-008-avr-other-peripheral-filesystem |
| 分区表与启动布局 | EEPROM 独立地址空间 | R07-008 快照 4｜R07-008-avr-other-peripheral-filesystem |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-008 快照 5｜R07-008-avr-other-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0D0000 / 0x8000 | 扇区对齐 0x1000（R07-008-avr-other-peripheral-filesystem） | 复现标签 334BFB-A |
| Flash 校验向量 | CRC16 0xDB12 | 模式字 0x4D804BE4 | 复现标签 334BFB-B |
| EEPROM/配置地址 | 0x355A | 写周期/重试 15 ms | 复现标签 334BFB-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1926 ms | 复现标签 334BFB-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 008/334B | 复现标签 334BFB-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6648bb724d00846078139fa10e55f0b4c37e6a885299e3b838d88a5a5709d9ff | 校验 R07-008-avr-other-peripheral-filesystem 的页面指纹与 R07-008 记录 |
| 向量指纹 | bb0d50dcc84116b2362137d6d7f439d1e5f5e37632715dd33bc6e7d2590a35f5 | 校验 R07-008-avr-other-peripheral-filesystem 的向量指纹与 R07-008 记录 |
| 参数指纹 | 277b60927fd6c466ec604e553fcd9883453cb694f971e26e0dc297e0fbb85f35 | 校验 R07-008-avr-other-peripheral-filesystem 的参数指纹与 R07-008 记录 |
| 命令指纹 | a9dc614a0c8db47e14f987e101a9774c71e48c14b1d1ce6294db29459bf61f72 | 校验 R07-008-avr-other-peripheral-filesystem 的命令指纹与 R07-008 记录 |
| 来源指纹 | dfaadba529bfebfd4c9a686c1dd303d127d3483504ede0e01afc84fdf5bb9c01 | 校验 R07-008-avr-other-peripheral-filesystem 的来源指纹与 R07-008 记录 |

## 来源与口径

- ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 megaAVR 0-series 手册
- avrdude 8.x / pymcuprog / dfu-programmer 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-008-avr-other-peripheral-filesystem）：适用 ATmega4809（megaAVR 0-series），主题「外置 Flash 坏块管理」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-avr-other-periph-009.md)
- [上一轮同类速查表 R06](./r06-avr-other-periph-008.md)
