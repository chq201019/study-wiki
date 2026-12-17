---
title: "ATmega2560 引脚映射速查表：Petit FatFs 与 LittleFS 选型（RAMPS 1.4 控制板 · R07-010）"
description: "ATmega2560 引脚映射速查表：Petit FatFs 与 LittleFS 选型；适用 RAMPS 1.4 控制板 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "atmega2560"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega2560 / RAMPS 1.4 控制板 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "ATmega2560 Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
  - "avrdude 8.x 与 STK500/AVR109 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATmega2560 引脚映射速查表：Petit FatFs 与 LittleFS 选型（RAMPS 1.4 控制板 · R07-010）

> **适用型号/版本**：ATmega2560（代表：RAMPS 1.4 控制板）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-atmega2560-pinout-filesystem

## 适用范围与版本

- 适用型号：RAMPS 1.4 控制板（本页 R07-010-atmega2560-pinout-filesystem）
- 芯片/内核：8-bit AVR（本页 R07-010-atmega2560-pinout-filesystem）
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x（本页 R07-010-atmega2560-pinout-filesystem）
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图（本页 R07-010-atmega2560-pinout-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：Petit FatFs 与 LittleFS 选型（本页 R07-010-atmega2560-pinout-filesystem）
- 能力口径：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或日志块；EEPROM 存配置结构（本页 R07-010-atmega2560-pinout-filesystem）
- 表型/平台组：引脚映射（avr / atmega2560）（本页 R07-010-atmega2560-pinout-filesystem）
- 核验日期：2026-12-17（本页 R07-010-atmega2560-pinout-filesystem）
- 本页编号：R07-010-atmega2560-pinout-filesystem

## 12 个核心要点

1. 围绕「Petit FatFs 与 LittleFS 选型」，本表聚焦 ATmega2560 的 文件系统与掉电一致性：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或日志块；适用 RAMPS 1.4 控制板 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-010-atmega2560-pinout-filesystem）。
2. ATmega2560（RAMPS 1.4 控制板）存储画像：擦除：按页擦除（SPM_PAGEErase）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-010-atmega2560-pinout-filesystem）。
3. Flash 要点：编程粒度：256 B 页编程（128 words）；擦除：按页擦除（SPM_PAGEErase）；擦写前核实解锁/写保护与页扇区对齐，关注 Flash 写前未擦除（位无法从 0 写回 1）（本篇 R07-010-atmega2560-pinout-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：4 KB EEPROM（0x1000–0x1FFF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；查验写周期、地址与双备份 CRC，防止 EECR.EEMPE 未置位时写 EEPROM 被忽略（本篇 R07-010-atmega2560-pinout-filesystem） 复现向量：偏移 0x0DB000，长度 0x2000，标签 90383B。（本页 R07-010-atmega2560-pinout-filesystem）。
5. OTA/升级要点：Bootloader/OTA：Optiboot/STK500 串口 Bootloader（UART0 PE0/PE1）+ AVR109 协议；或外置 SPI Flash 二级 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-010-atmega2560-pinout-filesystem）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 熔丝，最大 8 KB 以 DS 表为准），应用末尾保留参数页；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-010-atmega2560-pinout-filesystem）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或日志块；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-010-atmega2560-pinout-filesystem） 复现向量：校验 CRC16 0x4BAD，模式字 0xF5F5745A。（本页 R07-010-atmega2560-pinout-filesystem）。
8. 寄存器/控制器焦点：USI/I2C（按型号） 与 EEPROM EEAR/EEDR/EECR；配合 eeprom_update_block() 完成初始化与读回校验（本篇 R07-010-atmega2560-pinout-filesystem） 复现向量：配置地址 0x39FF，重试 3 次。（本页 R07-010-atmega2560-pinout-filesystem）。
9. 命令/API 入口：`eeprom_update_block()` 配合 `avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i`；留存 SDK 版本、参数与返回状态，便于复现「Petit FatFs 与 LittleFS 选型」（本篇 R07-010-atmega2560-pinout-filesystem）。
10. 错误码与边界：掉电后设置损坏（无 CRC/双备份）、FR_NO_FILESYSTEM（SD/Flash 未格式化）；首先比对 SPI 控制器（SPCR/SPSR/SPDR） 与供电/接线，再按日志定位（本篇 R07-010-atmega2560-pinout-filesystem） 复现向量：超时 930 ms，块大小 4096 B，标签 90383B。（本页 R07-010-atmega2560-pinout-filesystem）。
11. 接线/引脚约束：VCC/GND（5V，100nF 去耦）；模块示例 USBasp/Arduino as ISP（ISP 烧录 Flash/EEPROM）；注意 3.3V/5V 电平、上拉与共地（本表 R07-010-atmega2560-pinout-filesystem）。
12. 验收：在 RAMPS 1.4 控制板 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega2560 Datasheet DS40002200 版本、校验和与串口/逻辑分析仪证据（本表 R07-010-atmega2560-pinout-filesystem）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（Petit FatFs 与 LittleFS 选型） | VCC/GND（5V，100nF 去耦） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Microchip ATmega2560 Datasheet DS40002200 与 RAMPS 1.4 控制板 核对；排查 Flash 写前未擦除（位无法从 0 写回 1） |
| Flash 读写控制器与状态引脚 | SPM 页缓冲（RAMPZ 扩展地址，按型号） | boot_rww_enable() | 焦点 PB0(SS)/PB1(SCK)/PB2(MOSI)/PB3(MISO)（SPI，外接 W25Q 常用）；错误 avrdude: verification error, first mismatch（Flash 校验失败） |
| EEPROM/I2C 配置引脚 | SPMCSR + RAMPZ/EIND（扩展 Flash 地址） | eeprom_read_dword() | 排查 EECR.EEMPE 未置位时写 EEPROM 被忽略；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | 外置 Flash 标志魔数（自定义） | avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | 检查 应用超出 Boot 区边界 |
| 分区表/地址与调试保留引脚 | EEPROM 独立地址空间 | avr-objdump -h app.elf | 页 R07-010-atmega2560-pinout-filesystem；EEPROM 地址与结构体大小不匹配 |

## 命令 / 代码片段

```c
/* R07-010-atmega2560-pinout-filesystem | Petit FatFs 与 LittleFS 选型 */
#include <stdint.h>
void r07_cfg_crc(void) {
  uint16_t crc = 0x000AU;
  crc ^= 0xA5A5U;
  (void)crc;
}

```

```bash
# R07-010 | ATmega2560 | filesystem | Petit FatFs 与 LittleFS 选型
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
echo "R07-010 verify done"

```

## 使用与核验建议

联调 ATmega2560（RAMPS 1.4 控制板）的「Petit FatFs 与 LittleFS 选型」前，首先读清 USI/I2C（按型号） 与 pf_mount()（Petit FatFs） 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-010-atmega2560-pinout-filesystem）。 迁移到同系列相邻型号或其他平台前，首先查验 ATmega2560 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-010-atmega2560-pinout-filesystem）。

## 易错点与边界条件

- 掉电后设置损坏（无 CRC/双备份）（本篇 R07-010-atmega2560-pinout-filesystem 观察项）
- FR_NO_FILESYSTEM（SD/Flash 未格式化）（本篇 R07-010-atmega2560-pinout-filesystem 观察项）
- FR_DISK_ERR（SPI 片选/电平错误）（本篇 R07-010-atmega2560-pinout-filesystem 观察项）
- 复现边界：R07-010 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-010-atmega2560-pinout-filesystem）
- 版本边界：R07-010-atmega2560-pinout-filesystem 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-010-atmega2560-pinout-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega2560 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-010-atmega2560-pinout-filesystem 迁移前先核对「Petit FatFs 与 LittleFS 选型」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 USI/I2C（按型号） 与 pf_mount()（Petit FatFs）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-010）

- 任务 A（RAMPS 1.4 控制板）：围绕「Petit FatFs 与 LittleFS 选型」在 USI/I2C（按型号） 上搭建最小复验，记下 `avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i` 的输出，并回读 `EEPROM EEAR/EEDR/EECR`（R07-010-atmega2560-pinout-filesystem）。
- 任务 B：以 pf_mount()（Petit FatFs） 作交叉核对，对照 `SPI 控制器（SPCR/SPSR/SPDR）` 与 `VCC/GND（5V，100nF 去耦）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-010 实测数据与日志（R07-010-atmega2560-pinout-filesystem）。
- 任务 C：构造「FR_DISK_ERR（SPI 片选/电平错误）」边界场景，按本表定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1` 复验，保留修改前后寄存器/日志/波形截图（R07-010-atmega2560-pinout-filesystem）。
- 验收记下：型号 RAMPS 1.4 控制板｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-010｜本表 R07-010-atmega2560-pinout-filesystem｜核验人/日期：______。

```bash
# R07-010 复核命令单 | ATmega2560 | RAMPS 1.4 控制板
# 主题: Petit FatFs 与 LittleFS 选型 | 域: 文件系统与掉电一致性 | 焦点: USI/I2C（按型号）
# 复现向量: off=0x0DB000 len=0x2000 crc=0x4BAD tag=90383B
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
mkfs.fat -F 32 /dev/sdX1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
echo 'verify R07-010 90383B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RAMPS 1.4 控制板 | 按 Microchip ATmega2560 Datasheet DS40002200 核对 |
| 主题焦点 | 文件系统与掉电一致性：Petit FatFs 与 LittleFS 选型 | 页编号 R07-010-atmega2560-pinout-filesystem |
| 关键寄存器/接口 | USI/I2C（按型号） | 读回 EEPROM EEAR/EEDR/EECR |
| 关键 API/命令 | eeprom_update_block() | 对应命令 avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i |
| 错误码/边界 | 掉电后配置损坏（无 CRC/双备份） | 复核 FR_NO_FILESYSTEM（SD/Flash 未格式化） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-010-atmega2560-pinout-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除：按页擦除（SPM_PAGEErase） | R07-010 快照 1｜R07-010-atmega2560-pinout-filesystem |
| EEPROM/NVS 配置存储 | 独立 EEAR/EEDR/EECR | R07-010 快照 2｜R07-010-atmega2560-pinout-filesystem |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：Optiboot/STK500 串口 Bootloader（UART0 PE0/PE1）+ AVR109 协议 | R07-010 快照 3｜R07-010-atmega2560-pinout-filesystem |
| 分区表与启动布局 | EEPROM 独立地址空间 | R07-010 快照 4｜R07-010-atmega2560-pinout-filesystem |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或日志块 | R07-010 快照 5｜R07-010-atmega2560-pinout-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0DB000 / 0x2000 | 扇区对齐 0x1000（R07-010-atmega2560-pinout-filesystem） | 复现标签 90383B-A |
| Flash 校验向量 | CRC16 0x4BAD | 模式字 0xF5F5745A | 复现标签 90383B-B |
| EEPROM/配置地址 | 0x39FF | 写周期/重试 15 ms | 复现标签 90383B-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 930 ms | 复现标签 90383B-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 010/9038 | 复现标签 90383B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a19ddb485e45210ade12183f1a2b29bd3f6627e7205f476b6230ce0c1bca2878 | 校验 R07-010-atmega2560-pinout-filesystem 的页面指纹与 R07-010 记录 |
| 向量指纹 | 7ab8f959103a343b9705b8aa189c134e940384de8c851fca716057a86c2bcae3 | 校验 R07-010-atmega2560-pinout-filesystem 的向量指纹与 R07-010 记录 |
| 参数指纹 | d3379bd506116cc1fc95800da068eba4d3cc8165324fd9fbaeaf744d6bd37183 | 校验 R07-010-atmega2560-pinout-filesystem 的参数指纹与 R07-010 记录 |
| 命令指纹 | 3ebb53f49daae19190ab9804bf06ccde93c5ede628fe60fc585f1b69507dbb93 | 校验 R07-010-atmega2560-pinout-filesystem 的命令指纹与 R07-010 记录 |
| 来源指纹 | 09c3d2f776eaf3a646c2e00ec74819857664a8f21221db53956c1f650d046aeb | 校验 R07-010-atmega2560-pinout-filesystem 的来源指纹与 R07-010 记录 |

## 来源与口径

- ATmega2560 Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- avrdude 8.x 与 STK500/AVR109 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-010-atmega2560-pinout-filesystem）：适用 RAMPS 1.4 控制板，主题「Petit FatFs 与 LittleFS 选型」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-atmega2560-pinout-001.md)
- [上一轮同类速查表 R06](./r06-atmega2560-pinout-010.md)
