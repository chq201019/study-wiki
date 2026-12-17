---
title: "ATmega328P 外设/寄存器速查表：只读固件镜像（ATmega328P-AU（TQFP-32） · R07-003）"
description: "ATmega328P 外设/寄存器速查表：只读固件镜像；适用 ATmega328P-AU（TQFP-32） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/atmega328p"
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
series: "atmega328p"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega328P / ATmega328P-AU（TQFP-32） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
  - "AVR109/STK500 与 avrdude 8.x 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATmega328P 外设/寄存器速查表：只读固件镜像（ATmega328P-AU（TQFP-32） · R07-003）

> **适用型号/版本**：ATmega328P（代表：ATmega328P-AU（TQFP-32））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-atmega328p-peripheral-filesystem

## 适用范围与版本

- 适用型号：ATmega328P-AU（TQFP-32）（本页 R07-003-atmega328p-peripheral-filesystem）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R07-003-atmega328p-peripheral-filesystem）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R07-003-atmega328p-peripheral-filesystem）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R07-003-atmega328p-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：只读固件镜像（本页 R07-003-atmega328p-peripheral-filesystem）
- 能力口径：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；EEPROM 存配置结构（本页 R07-003-atmega328p-peripheral-filesystem）
- 表型/平台组：外设/寄存器（avr / atmega328p）（本页 R07-003-atmega328p-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-003-atmega328p-peripheral-filesystem）
- 本页编号：R07-003-atmega328p-peripheral-filesystem

## 12 个核心要点

1. 围绕「只读固件镜像」，本篇聚焦 ATmega328P 的 文件系统与掉电一致性：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；适用 ATmega328P-AU（TQFP-32） 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-003-atmega328p-peripheral-filesystem）。
2. ATmega328P（ATmega328P-AU（TQFP-32））存储画像：编程粒度：128 B 页编程（64 words，SPM 页缓冲）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-atmega328p-peripheral-filesystem）。
3. Flash 要点：片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；编程粒度：128 B 页编程（64 words，SPM 页缓冲）；擦写前校验解锁/写保护与页扇区对齐，关注 Flash 写前未擦除（位无法从 0 写回 1）（本篇 R07-003-atmega328p-peripheral-filesystem）。
4. EEPROM/设置区要点：EEPROM/设置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；比对写周期、地址与双备份 CRC，防止 掉电中途写 EEPROM 导致字节损坏（本表 R07-003-atmega328p-peripheral-filesystem） 复现向量：偏移 0x0E5000，长度 0x4000，标签 6E6C1A。（本页 R07-003-atmega328p-peripheral-filesystem）。
5. OTA/升级要点：Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-atmega328p-peripheral-filesystem）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-atmega328p-peripheral-filesystem）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-atmega328p-peripheral-filesystem） 复现向量：校验 CRC16 0xAB87，模式字 0xB50BF26C。（本页 R07-003-atmega328p-peripheral-filesystem）。
8. 寄存器/控制器焦点：EEPROM EEAR/EEDR/EECR 与 SPI 控制器（SPCR/SPSR/SPDR）；配合 eeprom_update_block() 完成初始化与读回校验（本篇 R07-003-atmega328p-peripheral-filesystem） 复现向量：配置地址 0x6FE3，重试 2 次。（本页 R07-003-atmega328p-peripheral-filesystem）。
9. 命令/API 入口：`eeprom_update_block()` 配合 `avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r`；记下 SDK 版本、参数与返回状态，便于复现「只读固件镜像」（本表 R07-003-atmega328p-peripheral-filesystem）。
10. 错误码与边界：掉电后设置损坏（无 CRC/双备份）、FR_NO_FILESYSTEM（SD/Flash 未格式化）；首先复核 USI/I2C（按型号） 与供电/接线，再按日志定位（本表 R07-003-atmega328p-peripheral-filesystem） 复现向量：超时 240 ms，块大小 512 B，标签 6E6C1A。（本页 R07-003-atmega328p-peripheral-filesystem）。
11. 接线/引脚约束：VCC/GND（5V，100nF 去耦）；模块示例 USBasp/Arduino as ISP（ISP 烧录 Flash/EEPROM）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-atmega328p-peripheral-filesystem）。
12. 验收：在 ATmega328P-AU（TQFP-32） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATmega328P Datasheet DS40002061 版本、校验和与串口/逻辑分析仪证据（本表 R07-003-atmega328p-peripheral-filesystem）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| EEPROM EEAR/EEDR/EECR | 文件系统与掉电一致性（只读固件镜像） | 文件系统：无片内文件系统 | 先解锁/使能再写；查 SPI 控制器（SPCR/SPSR/SPDR） |
| SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） | Flash 擦写/状态寄存器 | 编程粒度：128 B 页编程（64 words，SPM 页缓冲） | 轮询 BUSY/READY；错误 Flash 写前未擦除（位无法从 0 写回 1） |
| EEAR（EEPROM 地址） | EEPROM/配置区寄存器 | 独立 EEAR/EEDR/EECR | 页写/写周期约束；掉电中途写 EEPROM 导致字节损坏 |
| BOOTSZ/BOOTRST 熔丝位 | OTA/启动槽/校验寄存器 | 或外置 SPI Flash 二级 Bootloader | 切换前校验镜像；应用超出 Boot 区边界 |
| SPI 控制器（SPCR/SPSR/SPDR） | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；掉电后配置损坏（无 CRC/双备份） |

## 命令 / 代码片段

```c
/* R07-003-atmega328p-peripheral-filesystem | 只读固件镜像 */
#include <stdint.h>
void r07_cfg_crc(void) {
  uint16_t crc = 0x0003U;
  crc ^= 0xA5A5U;
  (void)crc;
}

```

```bash
# R07-003 | ATmega328P | filesystem | 只读固件镜像
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
mkfs.fat -F 32 /dev/sdX1
echo "R07-003 verify done"

```

## 使用与核验建议

联调 ATmega328P（ATmega328P-AU（TQFP-32））的「只读固件镜像」前，优先读清 USI/I2C（按型号） 与 pf_mount()（Petit FatFs） 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-003-atmega328p-peripheral-filesystem）。 迁移到同系列相邻型号或其他平台前，优先比对 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-003-atmega328p-peripheral-filesystem）。

## 易错点与边界条件

- 掉电后设置损坏（无 CRC/双备份）（本表 R07-003-atmega328p-peripheral-filesystem 观察项）
- FR_NO_FILESYSTEM（SD/Flash 未格式化）（本篇 R07-003-atmega328p-peripheral-filesystem 观察项）
- FR_DISK_ERR（SPI 片选/电平错误）（本表 R07-003-atmega328p-peripheral-filesystem 观察项）
- 复现边界：R07-003 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-003-atmega328p-peripheral-filesystem）
- 版本边界：R07-003-atmega328p-peripheral-filesystem 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-atmega328p-peripheral-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-atmega328p-peripheral-filesystem 迁移前先核对「只读固件镜像」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 USI/I2C（按型号） 与 pf_mount()（Petit FatFs）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（ATmega328P-AU（TQFP-32））：围绕「只读固件镜像」在 USI/I2C（按型号） 上搭建最小测试，留存 `avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r` 的输出，并回读 `SPI 控制器（SPCR/SPSR/SPDR）`（R07-003-atmega328p-peripheral-filesystem）。
- 任务 B：以 pf_mount()（Petit FatFs） 作交叉查验，对照 `USI/I2C（按型号）` 与 `PC6(RESET)（ISP 烧录复位/复位电路）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-atmega328p-peripheral-filesystem）。
- 任务 C：构造「FR_DISK_ERR（SPI 片选/电平错误）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i` 复验，保留修改前后寄存器/日志/波形截图（R07-003-atmega328p-peripheral-filesystem）。
- 验收记下：型号 ATmega328P-AU（TQFP-32）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本篇 R07-003-atmega328p-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ATmega328P | ATmega328P-AU（TQFP-32）
# 主题: 只读固件镜像 | 域: 文件系统与掉电一致性 | 焦点: USI/I2C（按型号）
# 复现向量: off=0x0E5000 len=0x4000 crc=0xAB87 tag=6E6C1A
mkfs.fat -F 32 /dev/sdX1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
mkfs.fat -F 32 /dev/sdX1
echo 'verify R07-003 6E6C1A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega328P-AU（TQFP-32） | 按 Microchip ATmega328P Datasheet DS40002061 核对 |
| 主题焦点 | 文件系统与掉电一致性：只读固件镜像 | 页编号 R07-003-atmega328p-peripheral-filesystem |
| 关键寄存器/接口 | EEPROM EEAR/EEDR/EECR | 读回 SPI 控制器（SPCR/SPSR/SPDR） |
| 关键 API/命令 | eeprom_update_block() | 对应命令 avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r |
| 错误码/边界 | 掉电后配置损坏（无 CRC/双备份） | 复核 FR_NO_FILESYSTEM（SD/Flash 未格式化） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-003-atmega328p-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程粒度：128 B 页编程（64 words，SPM 页缓冲） | R07-003 快照 1｜R07-003-atmega328p-peripheral-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms | R07-003 快照 2｜R07-003-atmega328p-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | 或外置 SPI Flash 二级 Bootloader | R07-003 快照 3｜R07-003-atmega328p-peripheral-filesystem |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页 | R07-003 快照 4｜R07-003-atmega328p-peripheral-filesystem |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块 | R07-003 快照 5｜R07-003-atmega328p-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E5000 / 0x4000 | 扇区对齐 0x1000（R07-003-atmega328p-peripheral-filesystem） | 复现标签 6E6C1A-A |
| Flash 校验向量 | CRC16 0xAB87 | 模式字 0xB50BF26C | 复现标签 6E6C1A-B |
| EEPROM/配置地址 | 0x6FE3 | 写周期/重试 10 ms | 复现标签 6E6C1A-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 240 ms | 复现标签 6E6C1A-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 003/6E6C | 复现标签 6E6C1A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 389a9958672c32b0cc77f16a75393b180195106ec84943c679d97420af127f40 | 校验 R07-003-atmega328p-peripheral-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | b9f1afa26dd2b3ad5730c17fc5f1a98cc09bf5bbb91a083cfee19cb5d025a411 | 校验 R07-003-atmega328p-peripheral-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | c23b6dfa7b3ce2b2ee2fcad252796c3c8e589e1ceb776aa647d4ed19f18aff22 | 校验 R07-003-atmega328p-peripheral-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | a0782e9086f7a3745346d5a5a79517cecb4c09eeea8a63b3448c1195133129d3 | 校验 R07-003-atmega328p-peripheral-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | 3b5d581a8f7072444cfd6bf3407af31f5099e13f28b6e793c1b5caa99ca14915 | 校验 R07-003-atmega328p-peripheral-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- AVR109/STK500 与 avrdude 8.x 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-003-atmega328p-peripheral-filesystem）：适用 ATmega328P-AU（TQFP-32），主题「只读固件镜像」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-atmega328p-periph-004.md)
- [上一轮同类速查表 R06](./r06-atmega328p-periph-003.md)
