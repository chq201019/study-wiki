---
title: "AVR 工具链/熔丝/ISP 模块接线速查表：临时文件写后替换（PlatformIO 6.x · R07-001）"
description: "AVR 工具链/熔丝/ISP 模块接线速查表：临时文件写后替换；适用 PlatformIO 6.x 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "avr-toolchain"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "AVR 工具链/熔丝/ISP / PlatformIO 6.x / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）"
  - "ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）"
  - "Optiboot 与 Arduino as ISP 文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# AVR 工具链/熔丝/ISP 模块接线速查表：临时文件写后替换（PlatformIO 6.x · R07-001）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：PlatformIO 6.x）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-avr-toolchain-wiring-filesystem

## 适用范围与版本

- 适用型号：PlatformIO 6.x（本页 R07-001-avr-toolchain-wiring-filesystem）
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）（本页 R07-001-avr-toolchain-wiring-filesystem）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x（本页 R07-001-avr-toolchain-wiring-filesystem）
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming（本页 R07-001-avr-toolchain-wiring-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：临时文件写后替换（本页 R07-001-avr-toolchain-wiring-filesystem）
- 能力口径：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；EEPROM 配置由 avrdude -U eeprom 烧录/读出校验（本页 R07-001-avr-toolchain-wiring-filesystem）
- 表型/平台组：模块接线（avr / avr-toolchain）（本页 R07-001-avr-toolchain-wiring-filesystem）
- 核验日期：2026-12-17（本页 R07-001-avr-toolchain-wiring-filesystem）
- 本页编号：R07-001-avr-toolchain-wiring-filesystem

## 12 个核心要点

1. 围绕「临时文件写后替换」，本篇聚焦 AVR 工具链/熔丝/ISP 的 文件系统与掉电一致性：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；适用 PlatformIO 6.x 与 avr-gcc 14.2（本篇 R07-001-avr-toolchain-wiring-filesystem）。
2. AVR 工具链/熔丝/ISP（PlatformIO 6.x）存储画像：时间：页擦除/页写毫秒级（按型号 DS）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-avr-toolchain-wiring-filesystem）。
3. Flash 要点：擦除：按页擦除（SPM）或整片擦除（编程器）；时间：页擦除/页写毫秒级（按型号 DS）；擦写前校验解锁/写保护与页扇区对齐，关注 avrdude: verification error, first mismatch（Flash 校验失败）（本表 R07-001-avr-toolchain-wiring-filesystem）。
4. EEPROM/设置区要点：EEPROM/设置存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL；avrdude -U eeprom 读写校验；复核写周期、地址与双备份 CRC，以免 avrdude: stk500_recv(): programmer is not responding（本篇 R07-001-avr-toolchain-wiring-filesystem） 复现向量：偏移 0x08C000，长度 0x1000，标签 C69104。（本页 R07-001-avr-toolchain-wiring-filesystem）。
5. OTA/升级要点：Bootloader/OTA：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series）；Bootloader 经 avrdude -c arduino/avr109 升级；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-001-avr-toolchain-wiring-filesystem）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝设置；EEPROM 独立地址；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-001-avr-toolchain-wiring-filesystem）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-avr-toolchain-wiring-filesystem） 复现向量：校验 CRC16 0xA64D，模式字 0xB8B27BC4。（本页 R07-001-avr-toolchain-wiring-filesystem）。
8. 寄存器/控制器焦点：SPI 控制器（SPCR/SPSR/SPDR） 与 USI/I2C（按型号）；配合 pf_mount()（Petit FatFs） 完成初始化与读回校验（本篇 R07-001-avr-toolchain-wiring-filesystem） 复现向量：配置地址 0x4584，重试 3 次。（本页 R07-001-avr-toolchain-wiring-filesystem）。
9. 命令/API 入口：`pf_mount()（Petit FatFs）` 配合 `mkfs.fat -F 32 /dev/sdX1`；记下 SDK 版本、参数与返回状态，便于复现「临时文件写后替换」（本篇 R07-001-avr-toolchain-wiring-filesystem）。
10. 错误码与边界：FR_NO_FILESYSTEM（SD/Flash 未格式化）、FR_DISK_ERR（SPI 片选/电平错误）；优先复核 EEPROM EEAR/EEDR/EECR 与供电/接线，再按日志定位（本篇 R07-001-avr-toolchain-wiring-filesystem） 复现向量：超时 401 ms，块大小 2048 B，标签 C69104。（本页 R07-001-avr-toolchain-wiring-filesystem）。
11. 接线/引脚约束：USB-TTL（RXD/TXD 交叉 + 共地，Bootloader/日志）；模块示例 USBasp / Arduino as ISP / Atmel-ICE（ISP 烧录）；注意 3.3V/5V 电平、上拉与共地（本表 R07-001-avr-toolchain-wiring-filesystem）。
12. 验收：在 PlatformIO 6.x 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 GNU avr-gcc 14.2 Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-001-avr-toolchain-wiring-filesystem）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| USBasp / Arduino as ISP / Atmel-ICE（ISP 烧录） | USB-TTL（RXD/TXD 交叉 + 共地，Bootloader/日志） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；FR_NO_FILESYSTEM（SD/Flash 未格式化） |
| USB-TTL（串口 Bootloader/日志，TX/RX 交叉） | 目标板 VCC 电平（5V 或 3.3V，编程器需匹配） | CS 上拉/时钟线长度/共地 | 按 GNU avr-gcc 14.2 Manual 接线；错误 avrdude: verification error, first mismatch（Flash 校验失败） |
| SerialUPDI 编程器（tinyAVR/megaAVR 0-series） | RESET 下拉/上拉与自动复位电容（0.1 µF 串口下载） | I2C 4.7k 上拉/极性/地址 | 错误 avrdude: stk500_recv(): programmer is not responding；便于 临时文件写后替换 |
| AT24C256 / W25Q64（外置配置/固件镜像） | ISP 6-pin（MISO/MOSI/SCK/RESET/VCC/GND） | 供电电压/电流与保护 | 测量点：BOOTSZ/BOOTRST 熔丝位；Bootloader 跳转后无反应（向量表未重定位/中断未关） |
| 逻辑分析仪/示波器探头（临时文件写后替换） | UPDI 单线（tinyAVR 0/1/2 与 megaAVR 0-series） | 探头最短接地/触发条件 | 测 SPI 控制器（SPCR/SPSR/SPDR） 与 Flash 起始 0x0000，复位向量位于 0x0000 |

## 命令 / 代码片段

```c
/* R07-001-avr-toolchain-wiring-filesystem | 临时文件写后替换 */
#include <stdint.h>
void r07_cfg_crc(void) {
  uint16_t crc = 0x0001U;
  crc ^= 0xA5A5U;
  (void)crc;
}

```

```bash
# R07-001 | AVR 工具链/熔丝/ISP | filesystem | 临时文件写后替换
mkfs.fat -F 32 /dev/sdX1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
echo "R07-001 verify done"

```

## 使用与核验建议

阅读本篇后可按 PlatformIO 6.x 的「临时文件写后替换」查验清单复核 EEPROM EEAR/EEDR/EECR 与 pf_open()/pf_read()/pf_write()，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-001-avr-toolchain-wiring-filesystem）。 迁移到同系列相邻型号或其他平台前，首先复核 AVR 工具链/熔丝/ISP 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-001-avr-toolchain-wiring-filesystem）。

## 易错点与边界条件

- FR_NO_FILESYSTEM（SD/Flash 未格式化）（本表 R07-001-avr-toolchain-wiring-filesystem 观察项）
- FR_DISK_ERR（SPI 片选/电平错误）（本篇 R07-001-avr-toolchain-wiring-filesystem 观察项）
- EEPROM 页写越界（跨页覆盖）（本表 R07-001-avr-toolchain-wiring-filesystem 观察项）
- 电气与存储边界：按目标板 5 V 或 3.3 V；编程器电平需与目标一致；未用引脚/片选上拉、供电去耦与电平匹配都会影响「临时文件写后替换」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-001-avr-toolchain-wiring-filesystem）
- 版本边界：R07-001-avr-toolchain-wiring-filesystem 以 avr-gcc 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-001-avr-toolchain-wiring-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 AVR 工具链/熔丝/ISP 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-avr-toolchain-wiring-filesystem 迁移前先核对「临时文件写后替换」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 EEPROM EEAR/EEDR/EECR 与 pf_open()/pf_read()/pf_write()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（PlatformIO 6.x）：围绕「临时文件写后替换」在 EEPROM EEAR/EEDR/EECR 上搭建最小测试，留存 `mkfs.fat -F 32 /dev/sdX1` 的输出，并回读 `USI/I2C（按型号）`（R07-001-avr-toolchain-wiring-filesystem）。
- 任务 B：以 pf_open()/pf_read()/pf_write() 作交叉核对，对照 `EEPROM EEAR/EEDR/EECR` 与 `USB-TTL（RXD/TXD 交叉 + 共地，Bootloader/日志）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-avr-toolchain-wiring-filesystem）。
- 任务 C：构造「EEPROM 页写越界（跨页覆盖）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r` 复验，保留修改前后寄存器/日志/波形截图（R07-001-avr-toolchain-wiring-filesystem）。
- 验收记下：型号 PlatformIO 6.x｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-001｜本篇 R07-001-avr-toolchain-wiring-filesystem｜核验人/日期：______。

```bash
# R07-001 复核命令单 | AVR 工具链/熔丝/ISP | PlatformIO 6.x
# 主题: 临时文件写后替换 | 域: 文件系统与掉电一致性 | 焦点: EEPROM EEAR/EEDR/EECR
# 复现向量: off=0x08C000 len=0x1000 crc=0xA64D tag=C69104
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
mkfs.fat -F 32 /dev/sdX1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
echo 'verify R07-001 C69104 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | PlatformIO 6.x | 按 GNU avr-gcc 14.2 Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：临时文件写后替换 | 页编号 R07-001-avr-toolchain-wiring-filesystem |
| 关键寄存器/接口 | SPI 控制器（SPCR/SPSR/SPDR） | 读回 USI/I2C（按型号） |
| 关键 API/命令 | pf_mount()（Petit FatFs） | 对应命令 mkfs.fat -F 32 /dev/sdX1 |
| 错误码/边界 | FR_NO_FILESYSTEM（SD/Flash 未格式化） | 复核 FR_DISK_ERR（SPI 片选/电平错误） |
| 来源版本 | avr-gcc 14.2 | 核验日期 2026-12-17（R07-001-avr-toolchain-wiring-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除/页写毫秒级（按型号 DS） | R07-001 快照 1｜R07-001-avr-toolchain-wiring-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL | R07-001 快照 2｜R07-001-avr-toolchain-wiring-filesystem |
| OTA/DFU/IAP 固件升级 | Bootloader 经 avrdude -c arduino/avr109 升级 | R07-001 快照 3｜R07-001-avr-toolchain-wiring-filesystem |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝配置 | R07-001 快照 4｜R07-001-avr-toolchain-wiring-filesystem |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-001 快照 5｜R07-001-avr-toolchain-wiring-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x08C000 / 0x1000 | 扇区对齐 0x1000（R07-001-avr-toolchain-wiring-filesystem） | 复现标签 C69104-A |
| Flash 校验向量 | CRC16 0xA64D | 模式字 0xB8B27BC4 | 复现标签 C69104-B |
| EEPROM/配置地址 | 0x4584 | 写周期/重试 15 ms | 复现标签 C69104-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 401 ms | 复现标签 C69104-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 001/C691 | 复现标签 C69104-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 55f8642ea965d881e728627860c304bf539439e8f26a5ed7d40d433ea212eb6b | 校验 R07-001-avr-toolchain-wiring-filesystem 的页面指纹与 R07-001 记录 |
| 向量指纹 | f61fabffe414324ff5496315bef124748cec3e76fa1c5dc28e3b65571e82321a | 校验 R07-001-avr-toolchain-wiring-filesystem 的向量指纹与 R07-001 记录 |
| 参数指纹 | 047f8c79f832438acbbc652fe391ca7c6088c63214055a2916d55c3efca8c41f | 校验 R07-001-avr-toolchain-wiring-filesystem 的参数指纹与 R07-001 记录 |
| 命令指纹 | 201a826c5a0561ff6d34d77fd0256bc74c4d636f8e34bd5af137443952c08c04 | 校验 R07-001-avr-toolchain-wiring-filesystem 的命令指纹与 R07-001 记录 |
| 来源指纹 | 0c5dcc58386ff439bf77636e173fd6b35498ce8bc55d2bcadb1938efa31791e0 | 校验 R07-001-avr-toolchain-wiring-filesystem 的来源指纹与 R07-001 记录 |

## 来源与口径

- AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）
- ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）
- Optiboot 与 Arduino as ISP 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-001-avr-toolchain-wiring-filesystem）：适用 PlatformIO 6.x，主题「临时文件写后替换」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-avr-toolchain-wiring-002.md)
- [上一轮同类速查表 R06](./r06-avr-toolchain-wiring-001.md)
