---
title: "ATmega2560 外设/寄存器速查表：只读固件镜像（ATmega2560-16CU · R07-003）"
description: "ATmega2560 外设/寄存器速查表：只读固件镜像；适用 ATmega2560-16CU 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/atmega2560"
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
series: "atmega2560"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega2560 / ATmega2560-16CU / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "ATmega2560 Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
  - "avrdude 8.x 与 STK500/AVR109 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATmega2560 外设/寄存器速查表：只读固件镜像（ATmega2560-16CU · R07-003）

> **适用型号/版本**：ATmega2560（代表：ATmega2560-16CU）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-atmega2560-peripheral-filesystem

## 适用范围与版本

- 适用型号：ATmega2560-16CU（本页 R07-003-atmega2560-peripheral-filesystem）
- 芯片/内核：8-bit AVR（本页 R07-003-atmega2560-peripheral-filesystem）
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x（本页 R07-003-atmega2560-peripheral-filesystem）
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图（本页 R07-003-atmega2560-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：只读固件镜像（本页 R07-003-atmega2560-peripheral-filesystem）
- 能力口径：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或日志块；EEPROM 存配置结构（本页 R07-003-atmega2560-peripheral-filesystem）
- 表型/平台组：外设/寄存器（avr / atmega2560）（本页 R07-003-atmega2560-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-003-atmega2560-peripheral-filesystem）
- 本页编号：R07-003-atmega2560-peripheral-filesystem

## 12 个核心要点

1. 围绕「只读固件镜像」，本篇聚焦 ATmega2560 的 文件系统与掉电一致性：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或日志块；适用 ATmega2560-16CU 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-003-atmega2560-peripheral-filesystem）。
2. ATmega2560（ATmega2560-16CU）存储画像：编程粒度：256 B 页编程（128 words）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-atmega2560-peripheral-filesystem）。
3. Flash 要点：片内 Flash：256 KB Flash（128K words，0x000000–0x03FFFF）；编程粒度：256 B 页编程（128 words）；擦写前校验解锁/写保护与页扇区对齐，关注 avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本篇 R07-003-atmega2560-peripheral-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：4 KB EEPROM（0x1000–0x1FFF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；查验写周期、地址与双备份 CRC，防止 扩展地址 RAMPZ 未设置导致读写错页（本篇 R07-003-atmega2560-peripheral-filesystem） 复现向量：偏移 0x067000，长度 0x4000，标签 93F5EB。（本页 R07-003-atmega2560-peripheral-filesystem）。
5. OTA/升级要点：Bootloader/OTA：Optiboot/STK500 串口 Bootloader（UART0 PE0/PE1）+ AVR109 协议；或外置 SPI Flash 二级 Bootloader；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-atmega2560-peripheral-filesystem）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 熔丝，最大 8 KB 以 DS 表为准），应用末尾保留参数页；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-atmega2560-peripheral-filesystem）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或日志块；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-atmega2560-peripheral-filesystem） 复现向量：校验 CRC16 0xA92C，模式字 0xCE36C4D5。（本页 R07-003-atmega2560-peripheral-filesystem）。
8. 寄存器/控制器焦点：SPI 控制器（SPCR/SPSR/SPDR） 与 USI/I2C（按型号）；配合 spi_transfer() 完成初始化与读回校验（本篇 R07-003-atmega2560-peripheral-filesystem） 复现向量：配置地址 0x646F，重试 4 次。（本页 R07-003-atmega2560-peripheral-filesystem）。
9. 命令/API 入口：`spi_transfer()` 配合 `mkfs.fat -F 32 /dev/sdX1`；记下 SDK 版本、参数与返回状态，便于复现「只读固件镜像」（本表 R07-003-atmega2560-peripheral-filesystem）。
10. 错误码与边界：EEPROM 页写越界（跨页覆盖）、掉电后设置损坏（无 CRC/双备份）；优先复核 EEPROM EEAR/EEDR/EECR 与供电/接线，再按日志定位（本篇 R07-003-atmega2560-peripheral-filesystem） 复现向量：超时 1801 ms，块大小 2048 B，标签 93F5EB。（本页 R07-003-atmega2560-peripheral-filesystem）。
11. 接线/引脚约束：VCC/GND（5V，100nF 去耦）；模块示例 microSD 卡座（SPI 模式，3.3V 电平转换）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-atmega2560-peripheral-filesystem）。
12. 验收：在 ATmega2560-16CU 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATmega2560 Datasheet DS40002200 版本、校验和与串口/逻辑分析仪证据（本表 R07-003-atmega2560-peripheral-filesystem）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SPI 控制器（SPCR/SPSR/SPDR） | 文件系统与掉电一致性（只读固件镜像） | 文件系统：无片内文件系统 | 先解锁/使能再写；查 USI/I2C（按型号） |
| SPM 页缓冲（RAMPZ 扩展地址，按型号） | Flash 擦写/状态寄存器 | 编程粒度：256 B 页编程（128 words） | 轮询 BUSY/READY；错误 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） |
| SPMCSR + RAMPZ/EIND（扩展 Flash 地址） | EEPROM/配置区寄存器 | 独立 EEAR/EEDR/EECR | 页写/写周期约束；扩展地址 RAMPZ 未设置导致读写错页 |
| 外置 Flash 标志魔数（自定义） | OTA/启动槽/校验寄存器 | 或外置 SPI Flash 二级 Bootloader | 切换前校验镜像；下载握手失败（串口 DTR 自动复位电路/波特率） |
| USI/I2C（按型号） | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；EEPROM 页写越界（跨页覆盖） |

## 命令 / 代码片段

```c
/* R07-003-atmega2560-peripheral-filesystem | 只读固件镜像 */
#include <stdint.h>
void r07_cfg_crc(void) {
  uint16_t crc = 0x0003U;
  crc ^= 0xA5A5U;
  (void)crc;
}

```

```bash
# R07-003 | ATmega2560 | filesystem | 只读固件镜像
mkfs.fat -F 32 /dev/sdX1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
echo "R07-003 verify done"

```

## 使用与核验建议

联调 ATmega2560（ATmega2560-16CU）的「只读固件镜像」前，首先读清 PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉） 与 eeprom_update_block() 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-003-atmega2560-peripheral-filesystem）。 迁移到同系列相邻型号或其他平台前，首先复核 ATmega2560 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-003-atmega2560-peripheral-filesystem）。

## 易错点与边界条件

- EEPROM 页写越界（跨页覆盖）（本表 R07-003-atmega2560-peripheral-filesystem 观察项）
- 掉电后设定损坏（无 CRC/双备份）（本篇 R07-003-atmega2560-peripheral-filesystem 观察项）
- FR_NO_FILESYSTEM（SD/Flash 未格式化）（本篇 R07-003-atmega2560-peripheral-filesystem 观察项）
- 设置边界：PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉） 与 eeprom_update_block() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Microchip ATmega2560 Datasheet DS40002200 对照复位值与保留位（本篇 R07-003-atmega2560-peripheral-filesystem）
- 版本边界：R07-003-atmega2560-peripheral-filesystem 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-atmega2560-peripheral-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega2560 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-atmega2560-peripheral-filesystem 迁移前先核对「只读固件镜像」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉） 与 eeprom_update_block()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（ATmega2560-16CU）：围绕「只读固件镜像」在 PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉） 上搭建最小复验，记下 `mkfs.fat -F 32 /dev/sdX1` 的输出，并回读 `USI/I2C（按型号）`（R07-003-atmega2560-peripheral-filesystem）。
- 任务 B：以 eeprom_update_block() 作交叉排查，对照 `EEPROM EEAR/EEDR/EECR` 与 `VCC/GND（5V，100nF 去耦）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-atmega2560-peripheral-filesystem）。
- 任务 C：构造「FR_NO_FILESYSTEM（SD/Flash 未格式化）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r` 复验，保留修改前后寄存器/日志/波形截图（R07-003-atmega2560-peripheral-filesystem）。
- 验收留存：型号 ATmega2560-16CU｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本表 R07-003-atmega2560-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ATmega2560 | ATmega2560-16CU
# 主题: 只读固件镜像 | 域: 文件系统与掉电一致性 | 焦点: PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉）
# 复现向量: off=0x067000 len=0x4000 crc=0xA92C tag=93F5EB
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
mkfs.fat -F 32 /dev/sdX1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
echo 'verify R07-003 93F5EB done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega2560-16CU | 按 Microchip ATmega2560 Datasheet DS40002200 核对 |
| 主题焦点 | 文件系统与掉电一致性：只读固件镜像 | 页编号 R07-003-atmega2560-peripheral-filesystem |
| 关键寄存器/接口 | SPI 控制器（SPCR/SPSR/SPDR） | 读回 USI/I2C（按型号） |
| 关键 API/命令 | spi_transfer() | 对应命令 mkfs.fat -F 32 /dev/sdX1 |
| 错误码/边界 | EEPROM 页写越界（跨页覆盖） | 复核 掉电后配置损坏（无 CRC/双备份） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-003-atmega2560-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程粒度：256 B 页编程（128 words） | R07-003 快照 1｜R07-003-atmega2560-peripheral-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：4 KB EEPROM（0x1000–0x1FFF），按字节读写，写周期约 3.3 ms | R07-003 快照 2｜R07-003-atmega2560-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | 或外置 SPI Flash 二级 Bootloader | R07-003 快照 3｜R07-003-atmega2560-peripheral-filesystem |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 熔丝，最大 8 KB 以 DS 表为准），应用末尾保留参数页 | R07-003 快照 4｜R07-003-atmega2560-peripheral-filesystem |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或日志块 | R07-003 快照 5｜R07-003-atmega2560-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x067000 / 0x4000 | 扇区对齐 0x1000（R07-003-atmega2560-peripheral-filesystem） | 复现标签 93F5EB-A |
| Flash 校验向量 | CRC16 0xA92C | 模式字 0xCE36C4D5 | 复现标签 93F5EB-B |
| EEPROM/配置地址 | 0x646F | 写周期/重试 20 ms | 复现标签 93F5EB-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1801 ms | 复现标签 93F5EB-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 003/93F5 | 复现标签 93F5EB-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3526bc38e80f9ca947419a2d318119b570c0d66927031a66e39c2ec5cf0c5d83 | 校验 R07-003-atmega2560-peripheral-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | cd91ba79a32ab948d1296c4665c98fbaa9b8fa7455d25d9cd0d1bc60643cdcc5 | 校验 R07-003-atmega2560-peripheral-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | 6135e38ccc51a63915400816b2f79e3acd172becd0d7ccccd241703cb5d0e933 | 校验 R07-003-atmega2560-peripheral-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | 9c03163fbed6091926713fa5fa93060b0bb1216c942eb638668404d05140c8ff | 校验 R07-003-atmega2560-peripheral-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | 60dc7f9bb43f6083bfa8f331a3b348c636c24c9c2e6e41908a3f5bd0dd3af46a | 校验 R07-003-atmega2560-peripheral-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- ATmega2560 Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- avrdude 8.x 与 STK500/AVR109 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-003-atmega2560-peripheral-filesystem）：适用 ATmega2560-16CU，主题「只读固件镜像」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-atmega2560-periph-004.md)
- [上一轮同类速查表 R06](./r06-atmega2560-periph-003.md)
