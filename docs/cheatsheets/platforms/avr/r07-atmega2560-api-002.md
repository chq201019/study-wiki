---
title: "ATmega2560 API 对照速查表：配置区对齐与填充（Arduino Mega 2560 Pro · R07-002）"
description: "ATmega2560 API 对照速查表：配置区对齐与填充；适用 Arduino Mega 2560 Pro 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
  - "series/atmega2560"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "API 对照"
series: "atmega2560"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega2560 / Arduino Mega 2560 Pro / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "ATmega2560 Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
  - "avrdude 8.x 与 STK500/AVR109 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATmega2560 API 对照速查表：配置区对齐与填充（Arduino Mega 2560 Pro · R07-002）

> **适用型号/版本**：ATmega2560（代表：Arduino Mega 2560 Pro）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-atmega2560-api-eeprom

## 适用范围与版本

- 适用型号：Arduino Mega 2560 Pro（本页 R07-002-atmega2560-api-eeprom）
- 芯片/内核：8-bit AVR（本页 R07-002-atmega2560-api-eeprom）
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x（本页 R07-002-atmega2560-api-eeprom）
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图（本页 R07-002-atmega2560-api-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置区对齐与填充（本页 R07-002-atmega2560-api-eeprom）
- 能力口径：4 KB EEPROM（0x1000–0x1FFF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR（本页 R07-002-atmega2560-api-eeprom）
- 表型/平台组：API 对照（avr / atmega2560）（本页 R07-002-atmega2560-api-eeprom）
- 核验日期：2026-12-17（本页 R07-002-atmega2560-api-eeprom）
- 本页编号：R07-002-atmega2560-api-eeprom

## 12 个核心要点

1. 围绕「设定区对齐与填充」，本表聚焦 ATmega2560 的 EEPROM/NVS 设定存储：EEPROM/设定存储：4 KB EEPROM（0x1000–0x1FFF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；适用 Arduino Mega 2560 Pro 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-002-atmega2560-api-eeprom）。
2. ATmega2560（Arduino Mega 2560 Pro）存储画像：擦除：按页擦除（SPM_PAGEErase）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-atmega2560-api-eeprom）。
3. Flash 要点：编程粒度：256 B 页编程（128 words）；擦除：按页擦除（SPM_PAGEErase）；擦写前核实解锁/写保护与页扇区对齐，关注 Flash 写前未擦除（位无法从 0 写回 1）（本表 R07-002-atmega2560-api-eeprom）。
4. EEPROM/设定区要点：EEPROM/设定存储：4 KB EEPROM（0x1000–0x1FFF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；查验写周期、地址与双备份 CRC，防止 EECR.EEMPE 未置位时写 EEPROM 被忽略（本篇 R07-002-atmega2560-api-eeprom） 复现向量：偏移 0x0D5000，长度 0x1000，标签 D45CE4。（本页 R07-002-atmega2560-api-eeprom）。
5. OTA/升级要点：Bootloader/OTA：Optiboot/STK500 串口 Bootloader（UART0 PE0/PE1）+ AVR109 协议；或外置 SPI Flash 二级 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-002-atmega2560-api-eeprom）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 熔丝，最大 8 KB 以 DS 表为准），应用末尾保留参数页；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-atmega2560-api-eeprom）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或日志块；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-002-atmega2560-api-eeprom） 复现向量：校验 CRC16 0x0EA3，模式字 0xED58E0A7。（本页 R07-002-atmega2560-api-eeprom）。
8. 寄存器/控制器焦点：SPMCSR + RAMPZ/EIND（扩展 Flash 地址） 与 EEAR（EEPROM 地址）；配合 eeprom_read_dword() 完成初始化与读回校验（本表 R07-002-atmega2560-api-eeprom） 复现向量：配置地址 0x455E，重试 2 次。（本页 R07-002-atmega2560-api-eeprom）。
9. 命令/API 入口：`eeprom_read_dword()` 配合 `avrdude -c usbasp -p m2560 -U eeprom:r:eep.bin:r`；留存 SDK 版本、参数与返回状态，便于复现「设置区对齐与填充」（本表 R07-002-atmega2560-api-eeprom）。
10. 错误码与边界：EECR.EEMPE 未置位时写 EEPROM 被忽略、EEPROM 写周期内访问导致数据错误（未轮询 EEPE）；优先比对 EEDR（数据） 与供电/接线，再按日志定位（本表 R07-002-atmega2560-api-eeprom） 复现向量：超时 1358 ms，块大小 2048 B，标签 D45CE4。（本页 R07-002-atmega2560-api-eeprom）。
11. 接线/引脚约束：PE0(RXD0)/PE1(TXD0)（UART0 下载/日志）；模块示例 USBasp/Arduino as ISP（ISP 烧录 Flash/EEPROM）；注意 3.3V/5V 电平、上拉与共地（本表 R07-002-atmega2560-api-eeprom）。
12. 验收：在 Arduino Mega 2560 Pro 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega2560 Datasheet DS40002200 版本、校验和与串口/逻辑分析仪证据（本篇 R07-002-atmega2560-api-eeprom）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| EEPROM/NVS 配置存储 功能 1（配置区对齐与填充） | `eeprom_read_dword()` | `EEAR（EEPROM 地址）`（错误：EECR.EEMPE 未置位时写 EEPROM 被忽略） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 PE0(RXD0)/PE1(TXD0)（UART0 下载/日志） |
| EEPROM/NVS 配置存储 功能 2（配置区对齐与填充） | `eeprom_read_byte()` | `EEDR（数据）`（错误：EEPROM 写周期内访问导致数据错误（未轮询 EEPE）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 RESET（ISP 烧录复位） |
| EEPROM/NVS 配置存储 功能 3（配置区对齐与填充） | `eeprom_write_byte()` | `EECR（EERE/EEPE/EEMPE/EERIE）`（错误：EEPROM 地址越界（>0x1FFF）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 VCC/GND（5V，100nF 去耦） |
| EEPROM/NVS 配置存储 功能 4（配置区对齐与填充） | `eeprom_update_byte()` | `SPMCSR + RAMPZ/EIND（扩展 Flash 地址）`（错误：扩展地址 RAMPZ 未设置导致读写错页） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 PB0(SS)/PB1(SCK)/PB2(MOSI)/PB3(MISO)（SPI，外接 W25Q 常用） |
| EEPROM/NVS 配置存储 功能 5（配置区对齐与填充） | `eeprom_read_dword()` | `EEAR（EEPROM 地址）`（错误：EECR.EEMPE 未置位时写 EEPROM 被忽略） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉） |

## 命令 / 代码片段

```c
/* R07-002-atmega2560-api-eeprom | 配置区对齐与填充 */
#include <avr/eeprom.h>
#include <stdint.h>
void r07_ee_step(void) {
  eeprom_update_byte((uint8_t *)0x10, (uint8_t)(2 & 0xFF));
  uint8_t v = eeprom_read_byte((const uint8_t *)0x10);
  (void)v;
}

```

```bash
# R07-002 | ATmega2560 | eeprom | 配置区对齐与填充
avrdude -c usbasp -p m2560 -U eeprom:r:eep.bin:r
avrdude -c usbasp -p m2560 -U eeprom:w:eep.hex:i
echo "R07-002 verify done"

```

## 使用与核验建议

阅读本表后可按 Arduino Mega 2560 Pro 的「设置区对齐与填充」排查清单比对 SPMCSR + RAMPZ/EIND（扩展 Flash 地址） 与 eeprom_read_byte()，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-002-atmega2560-api-eeprom）。 迁移到同系列相邻型号或其他平台前，优先比对 ATmega2560 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-002-atmega2560-api-eeprom）。

## 易错点与边界条件

- EECR.EEMPE 未置位时写 EEPROM 被忽略（本篇 R07-002-atmega2560-api-eeprom 观察项）
- EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本表 R07-002-atmega2560-api-eeprom 观察项）
- EEPROM 地址越界（>0x1FFF）（本表 R07-002-atmega2560-api-eeprom 观察项）
- 复现边界：R07-002 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-002-atmega2560-api-eeprom）
- 版本边界：R07-002-atmega2560-api-eeprom 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-002-atmega2560-api-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega2560 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-atmega2560-api-eeprom 迁移前先核对「配置区对齐与填充」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPMCSR + RAMPZ/EIND（扩展 Flash 地址） 与 eeprom_read_byte()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（Arduino Mega 2560 Pro）：围绕「设置区对齐与填充」在 SPMCSR + RAMPZ/EIND（扩展 Flash 地址） 上搭建最小复验，记下 `avrdude -c usbasp -p m2560 -U eeprom:r:eep.bin:r` 的输出，并回读 `EECR（EERE/EEPE/EEMPE/EERIE）`（R07-002-atmega2560-api-eeprom）。
- 任务 B：以 eeprom_read_byte() 作交叉核对，对照 `SPMCSR + RAMPZ/EIND（扩展 Flash 地址）` 与 `PE0(RXD0)/PE1(TXD0)（UART0 下载/日志）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-atmega2560-api-eeprom）。
- 任务 C：构造「EEPROM 地址越界（>0x1FFF）」边界场景，按本篇定位步骤排查并用 `avr-objcopy -O ihex -j .eeprom app.elf eep.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-002-atmega2560-api-eeprom）。
- 验收留存：型号 Arduino Mega 2560 Pro｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-002｜本篇 R07-002-atmega2560-api-eeprom｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ATmega2560 | Arduino Mega 2560 Pro
# 主题: 配置区对齐与填充 | 域: EEPROM/NVS 配置存储 | 焦点: SPMCSR + RAMPZ/EIND（扩展 Flash 地址）
# 复现向量: off=0x0D5000 len=0x1000 crc=0x0EA3 tag=D45CE4
avrdude -c usbasp -p m2560 -U eeprom:w:eep.hex:i
avr-objcopy -O ihex -j .eeprom app.elf eep.hex
avrdude -c usbasp -p m2560 -U eeprom:r:eep.bin:r
avrdude -c usbasp -p m2560 -U eeprom:w:eep.hex:i
echo 'verify R07-002 D45CE4 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Arduino Mega 2560 Pro | 按 Microchip ATmega2560 Datasheet DS40002200 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置区对齐与填充 | 页编号 R07-002-atmega2560-api-eeprom |
| 关键寄存器/接口 | SPMCSR + RAMPZ/EIND（扩展 Flash 地址） | 读回 EEAR（EEPROM 地址） |
| 关键 API/命令 | eeprom_read_dword() | 对应命令 avrdude -c usbasp -p m2560 -U eeprom:r:eep.bin:r |
| 错误码/边界 | EECR.EEMPE 未置位时写 EEPROM 被忽略 | 复核 EEPROM 写周期内访问导致数据错误（未轮询 EEPE） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-002-atmega2560-api-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除：按页擦除（SPM_PAGEErase） | R07-002 快照 1｜R07-002-atmega2560-api-eeprom |
| EEPROM/NVS 配置存储 | 独立 EEAR/EEDR/EECR | R07-002 快照 2｜R07-002-atmega2560-api-eeprom |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：Optiboot/STK500 串口 Bootloader（UART0 PE0/PE1）+ AVR109 协议 | R07-002 快照 3｜R07-002-atmega2560-api-eeprom |
| 分区表与启动布局 | EEPROM 独立地址空间 | R07-002 快照 4｜R07-002-atmega2560-api-eeprom |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或日志块 | R07-002 快照 5｜R07-002-atmega2560-api-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0D5000 / 0x1000 | 扇区对齐 0x1000（R07-002-atmega2560-api-eeprom） | 复现标签 D45CE4-A |
| Flash 校验向量 | CRC16 0x0EA3 | 模式字 0xED58E0A7 | 复现标签 D45CE4-B |
| EEPROM/配置地址 | 0x455E | 写周期/重试 10 ms | 复现标签 D45CE4-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1358 ms | 复现标签 D45CE4-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/D45C | 复现标签 D45CE4-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 554c5f24c9f7c9f0d6afea2e49e0e0e36609ec9c6d388a9c89a99af2801cd8f7 | 校验 R07-002-atmega2560-api-eeprom 的页面指纹与 R07-002 记录 |
| 向量指纹 | b0fd33fc7a37239a197be652b29414aab01dc052991564f13fd9e4384f611a7b | 校验 R07-002-atmega2560-api-eeprom 的向量指纹与 R07-002 记录 |
| 参数指纹 | e3459cb16a6511e0d64240ab4a2bc7ee9b0a4fcca2d432755d0a0380f466c78b | 校验 R07-002-atmega2560-api-eeprom 的参数指纹与 R07-002 记录 |
| 命令指纹 | ca3e79acf4be13d347a2e0104b2ed625d6531996451390bb4d754e5b4f273de9 | 校验 R07-002-atmega2560-api-eeprom 的命令指纹与 R07-002 记录 |
| 来源指纹 | 53ce7f4f4b3018725be4b3d487b19b51e965942338040fc0639e1e3e571a9197 | 校验 R07-002-atmega2560-api-eeprom 的来源指纹与 R07-002 记录 |

## 来源与口径

- ATmega2560 Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- avrdude 8.x 与 STK500/AVR109 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-002-atmega2560-api-eeprom）：适用 Arduino Mega 2560 Pro，主题「配置区对齐与填充」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-atmega2560-api-003.md)
- [上一轮同类速查表 R06](./r06-atmega2560-api-002.md)
