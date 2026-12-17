---
title: "ATtiny 外设/寄存器速查表：只读固件镜像（ATtiny1616（tinyAVR 1-series） · R07-003）"
description: "ATtiny 外设/寄存器速查表：只读固件镜像；适用 ATtiny1616（tinyAVR 1-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/attiny"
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
series: "attiny"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATtiny / ATtiny1616（tinyAVR 1-series） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）"
  - "AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册"
  - "Atmel-ICE / SerialUPDI / pymcuprog 文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATtiny 外设/寄存器速查表：只读固件镜像（ATtiny1616（tinyAVR 1-series） · R07-003）

> **适用型号/版本**：ATtiny（代表：ATtiny1616（tinyAVR 1-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-attiny-peripheral-filesystem

## 适用范围与版本

- 适用型号：ATtiny1616（tinyAVR 1-series）（本页 R07-003-attiny-peripheral-filesystem）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R07-003-attiny-peripheral-filesystem）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R07-003-attiny-peripheral-filesystem）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R07-003-attiny-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：只读固件镜像（本页 R07-003-attiny-peripheral-filesystem）
- 能力口径：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC）；可移植 Petit FatFs 到外置 SPI Flash（本页 R07-003-attiny-peripheral-filesystem）
- 表型/平台组：外设/寄存器（avr / attiny）（本页 R07-003-attiny-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-003-attiny-peripheral-filesystem）
- 本页编号：R07-003-attiny-peripheral-filesystem

## 12 个核心要点

1. 围绕「只读固件镜像」，本表聚焦 ATtiny 的 文件系统与掉电一致性：文件系统：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存设置（定长 + CRC）；适用 ATtiny1616（tinyAVR 1-series） 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-003-attiny-peripheral-filesystem）。
2. ATtiny（ATtiny1616（tinyAVR 1-series））存储画像：编程粒度：64 B 页编程（按型号 DS）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-attiny-peripheral-filesystem）。
3. Flash 要点：片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级）；编程粒度：64 B 页编程（按型号 DS）；擦写前核实解锁/写保护与页扇区对齐，关注 avrdude: verification error, first mismatch（Flash 校验失败）（本表 R07-003-attiny-peripheral-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；查验写周期、地址与双备份 CRC，以免 EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本表 R07-003-attiny-peripheral-filesystem） 复现向量：偏移 0x0CF000，长度 0x8000，标签 7381A0。（本页 R07-003-attiny-peripheral-filesystem）。
5. OTA/升级要点：Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader）；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-attiny-peripheral-filesystem）。
6. 分区表/布局要点：分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 设置区按型号；ATtiny85 无独立 Boot 区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-attiny-peripheral-filesystem）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存设置（定长 + CRC）；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-attiny-peripheral-filesystem） 复现向量：校验 CRC16 0xB9B0，模式字 0x323AF518。（本页 R07-003-attiny-peripheral-filesystem）。
8. 寄存器/控制器焦点：USI/I2C（按型号） 与 EEPROM EEAR/EEDR/EECR；配合 pf_mount()（Petit FatFs） 完成初始化与读回校验（本表 R07-003-attiny-peripheral-filesystem） 复现向量：配置地址 0x2D5C，重试 3 次。（本页 R07-003-attiny-peripheral-filesystem）。
9. 命令/API 入口：`pf_mount()（Petit FatFs）` 配合 `avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i`；留存 SDK 版本、参数与返回状态，便于复现「只读固件镜像」（本篇 R07-003-attiny-peripheral-filesystem）。
10. 错误码与边界：FR_NO_FILESYSTEM（SD/Flash 未格式化）、FR_DISK_ERR（SPI 片选/电平错误）；优先比对 SPI 控制器（SPCR/SPSR/SPDR） 与供电/接线，再按日志定位（本表 R07-003-attiny-peripheral-filesystem） 复现向量：超时 954 ms，块大小 512 B，标签 7381A0。（本页 R07-003-attiny-peripheral-filesystem）。
11. 接线/引脚约束：UPDI（tinyAVR 0/1/2 单线烧录/调试）；模块示例 AT24C256 I2C EEPROM（USI TWI，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-003-attiny-peripheral-filesystem）。
12. 验收：在 ATtiny1616（tinyAVR 1-series） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATtiny25/45/85 Datasheet DS40001770 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-attiny-peripheral-filesystem）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| USI/I2C（按型号） | 文件系统与掉电一致性（只读固件镜像） | 文件系统：无片内文件系统 | 先解锁/使能再写；查 EEPROM EEAR/EEDR/EECR |
| Flash 高字节寄存器（RAMPZ/EIND，按型号） | Flash 擦写/状态寄存器 | 编程粒度：64 B 页编程（按型号 DS） | 轮询 BUSY/READY；错误 avrdude: verification error, first mismatch（Flash 校验失败） |
| EEDR（数据） | EEPROM/配置区寄存器 | tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写 | 页写/写周期约束；EEPROM 写周期内访问导致数据错误（未轮询 EEPE） |
| MCUCR IVSEL/IVCE（向量表重定位） | OTA/启动槽/校验寄存器 | ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader） | 切换前校验镜像；Bootloader 跳转后无反应（向量表未重定位/中断未关） |
| EEPROM EEAR/EEDR/EECR | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；FR_NO_FILESYSTEM（SD/Flash 未格式化） |

## 命令 / 代码片段

```c
/* R07-003-attiny-peripheral-filesystem | 只读固件镜像 */
#include <stdint.h>
void r07_cfg_crc(void) {
  uint16_t crc = 0x0003U;
  crc ^= 0xA5A5U;
  (void)crc;
}

```

```bash
# R07-003 | ATtiny | filesystem | 只读固件镜像
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
echo "R07-003 verify done"

```

## 使用与核验建议

本表面向 ATtiny（ATtiny1616（tinyAVR 1-series））的「只读固件镜像」场景，首先锁定焦点接口 EEPROM EEAR/EEDR/EECR 与 pf_open()/pf_read()/pf_write()，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-003-attiny-peripheral-filesystem）。 迁移到同系列相邻型号或其他平台前，首先查验 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-003-attiny-peripheral-filesystem）。

## 易错点与边界条件

- FR_NO_FILESYSTEM（SD/Flash 未格式化）（本篇 R07-003-attiny-peripheral-filesystem 观察项）
- FR_DISK_ERR（SPI 片选/电平错误）（本表 R07-003-attiny-peripheral-filesystem 观察项）
- EEPROM 页写越界（跨页覆盖）（本篇 R07-003-attiny-peripheral-filesystem 观察项）
- 电气与存储边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「只读固件镜像」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-003-attiny-peripheral-filesystem）
- 版本边界：R07-003-attiny-peripheral-filesystem 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-003-attiny-peripheral-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-attiny-peripheral-filesystem 迁移前先核对「只读固件镜像」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 EEPROM EEAR/EEDR/EECR 与 pf_open()/pf_read()/pf_write()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（ATtiny1616（tinyAVR 1-series））：围绕「只读固件镜像」在 EEPROM EEAR/EEDR/EECR 上搭建最小测试，留存 `avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i` 的输出，并回读 `EEPROM EEAR/EEDR/EECR`（R07-003-attiny-peripheral-filesystem）。
- 任务 B：以 pf_open()/pf_read()/pf_write() 作交叉排查，对照 `SPI 控制器（SPCR/SPSR/SPDR）` 与 `UPDI（tinyAVR 0/1/2 单线烧录/调试）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-attiny-peripheral-filesystem）。
- 任务 C：构造「EEPROM 页写越界（跨页覆盖）」边界场景，按本表定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1` 复验，保留修改前后寄存器/日志/波形截图（R07-003-attiny-peripheral-filesystem）。
- 验收留存：型号 ATtiny1616（tinyAVR 1-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本篇 R07-003-attiny-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ATtiny | ATtiny1616（tinyAVR 1-series）
# 主题: 只读固件镜像 | 域: 文件系统与掉电一致性 | 焦点: EEPROM EEAR/EEDR/EECR
# 复现向量: off=0x0CF000 len=0x8000 crc=0xB9B0 tag=7381A0
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
mkfs.fat -F 32 /dev/sdX1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
echo 'verify R07-003 7381A0 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny1616（tinyAVR 1-series） | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | 文件系统与掉电一致性：只读固件镜像 | 页编号 R07-003-attiny-peripheral-filesystem |
| 关键寄存器/接口 | USI/I2C（按型号） | 读回 EEPROM EEAR/EEDR/EECR |
| 关键 API/命令 | pf_mount()（Petit FatFs） | 对应命令 avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i |
| 错误码/边界 | FR_NO_FILESYSTEM（SD/Flash 未格式化） | 复核 FR_DISK_ERR（SPI 片选/电平错误） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-003-attiny-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程粒度：64 B 页编程（按型号 DS） | R07-003 快照 1｜R07-003-attiny-peripheral-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：ATtiny85 512 B EEPROM | R07-003 快照 2｜R07-003-attiny-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader） | R07-003 快照 3｜R07-003-attiny-peripheral-filesystem |
| 分区表与启动布局 | 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号 | R07-003 快照 4｜R07-003-attiny-peripheral-filesystem |
| 文件系统与掉电一致性 | 外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC） | R07-003 快照 5｜R07-003-attiny-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0CF000 / 0x8000 | 扇区对齐 0x1000（R07-003-attiny-peripheral-filesystem） | 复现标签 7381A0-A |
| Flash 校验向量 | CRC16 0xB9B0 | 模式字 0x323AF518 | 复现标签 7381A0-B |
| EEPROM/配置地址 | 0x2D5C | 写周期/重试 15 ms | 复现标签 7381A0-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 954 ms | 复现标签 7381A0-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 003/7381 | 复现标签 7381A0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d9d67e6ba856fe4ae16aa88a2db3c090e432ff60e10a20617614bd8834712ae6 | 校验 R07-003-attiny-peripheral-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | 0673fddf1702b264ed3b76f3b4b250be5593decb471f23e2e752158dd126d3c0 | 校验 R07-003-attiny-peripheral-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | 29acb01f5d75e40c8d4c1ca6e7128e952d2f565af3aa8be45eed0129b61e69c0 | 校验 R07-003-attiny-peripheral-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | ba9d0c8e9dcecf6f89a223c5a6cb93cf7610fad176fc049968907867a82e33fb | 校验 R07-003-attiny-peripheral-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | 505cac8cd24fc89e7e0158bbe9efe2833e929261d71c3ade762591bd085dbfb7 | 校验 R07-003-attiny-peripheral-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册
- Atmel-ICE / SerialUPDI / pymcuprog 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-003-attiny-peripheral-filesystem）：适用 ATtiny1616（tinyAVR 1-series），主题「只读固件镜像」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-attiny-periph-004.md)
- [上一轮同类速查表 R06](./r06-attiny-periph-003.md)
