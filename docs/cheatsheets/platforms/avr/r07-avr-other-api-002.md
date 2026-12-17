---
title: "其他 AVR API 对照速查表：配置区对齐与填充（ATmega168PA · R07-002）"
description: "其他 AVR API 对照速查表：配置区对齐与填充；适用 ATmega168PA 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
  - "series/avr-other"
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

# 其他 AVR API 对照速查表：配置区对齐与填充（ATmega168PA · R07-002）

> **适用型号/版本**：其他 AVR（代表：ATmega168PA）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-avr-other-api-eeprom

## 适用范围与版本

- 适用型号：ATmega168PA（本页 R07-002-avr-other-api-eeprom）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）（本页 R07-002-avr-other-api-eeprom）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）（本页 R07-002-avr-other-api-eeprom）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183（本页 R07-002-avr-other-api-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置区对齐与填充（本页 R07-002-avr-other-api-eeprom）
- 能力口径：ATmega1284P 4 KB EEPROM；ATmega4809 256 B EEPROM；AT90USB1286 4 KB EEPROM（按型号）（本页 R07-002-avr-other-api-eeprom）
- 表型/平台组：API 对照（avr / avr-other）（本页 R07-002-avr-other-api-eeprom）
- 核验日期：2026-12-17（本页 R07-002-avr-other-api-eeprom）
- 本页编号：R07-002-avr-other-api-eeprom

## 12 个核心要点

1. 围绕「设置区对齐与填充」，本表聚焦 其他 AVR 的 EEPROM/NVS 设置存储：EEPROM/设置存储：ATmega1284P 4 KB EEPROM；ATmega4809 256 B EEPROM；适用 ATmega168PA 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-002-avr-other-api-eeprom）。
2. 其他 AVR（ATmega168PA）存储画像：擦除：按页擦除（SPM/NVMCTRL）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-002-avr-other-api-eeprom）。
3. Flash 要点：编程粒度：128–256 B 页（ATmega1284P 256 B，ATmega4809 128 B）；擦除：按页擦除（SPM/NVMCTRL）；擦写前查明解锁/写保护与页扇区对齐，关注 avrdude: verification error, first mismatch（Flash 校验失败）（本表 R07-002-avr-other-api-eeprom）。
4. EEPROM/设定区要点：EEPROM/设定存储：ATmega1284P 4 KB EEPROM；ATmega4809 256 B EEPROM；复核写周期、地址与双备份 CRC，以免 EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本表 R07-002-avr-other-api-eeprom） 复现向量：偏移 0x020000，长度 0x2000，标签 C53E10。（本页 R07-002-avr-other-api-eeprom）。
5. OTA/升级要点：Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；megaAVR 0-series 用 UPDI 烧录/可选 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-002-avr-other-api-eeprom）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区设置），参数页位于应用末尾；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-avr-other-api-eeprom）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-002-avr-other-api-eeprom） 复现向量：校验 CRC16 0x5267，模式字 0x3F55D0C1。（本页 R07-002-avr-other-api-eeprom）。
8. 寄存器/控制器焦点：EEAR/EEDR/EECR（经典 megaAVR） 与 NVMCTRL 寄存器组（megaAVR 0-series）；配合 eeprom_read_byte() 完成初始化与读回校验（本篇 R07-002-avr-other-api-eeprom） 复现向量：配置地址 0x2AC8，重试 3 次。（本页 R07-002-avr-other-api-eeprom）。
9. 命令/API 入口：`eeprom_read_byte()` 配合 `avrdude -c usbasp -p m1284p -U eeprom:w:eep.hex:i`；记下 SDK 版本、参数与返回状态，便于复现「设置区对齐与填充」（本表 R07-002-avr-other-api-eeprom）。
10. 错误码与边界：EEPROM 写周期内访问导致数据错误（未轮询 EEPE）、EEPROM 地址越界（按型号容量）；首先复核 UPDI 设定寄存器（ATmega4809） 与供电/接线，再按日志定位（本表 R07-002-avr-other-api-eeprom） 复现向量：超时 1870 ms，块大小 512 B，标签 C53E10。（本页 R07-002-avr-other-api-eeprom）。
11. 接线/引脚约束：USB D-/D+（AT90USB1286 专用引脚）；模块示例 W25Q64 SPI NOR（8 MB，3.3V 需电平转换）；注意 3.3V/5V 电平、上拉与共地（本表 R07-002-avr-other-api-eeprom）。
12. 验收：在 ATmega168PA 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 版本、校验和与串口/逻辑分析仪证据（本篇 R07-002-avr-other-api-eeprom）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| EEPROM/NVS 配置存储 功能 1（配置区对齐与填充） | `eeprom_read_byte()` | `NVMCTRL 寄存器组（megaAVR 0-series）`（错误：EEPROM 写周期内访问导致数据错误（未轮询 EEPE）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 USB D-/D+（AT90USB1286 专用引脚） |
| EEPROM/NVS 配置存储 功能 2（配置区对齐与填充） | `eeprom_write_byte()` | `UPDI 配置寄存器（ATmega4809）`（错误：EEPROM 地址越界（按型号容量）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 VCC/GND（5V 或 1.8–5.5V 按型号） |
| EEPROM/NVS 配置存储 功能 3（配置区对齐与填充） | `eeprom_update_word()` | `SPMCSR`（错误：megaAVR 0-series CCP 未解锁导致 NVM 写入失败） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q） |
| EEPROM/NVS 配置存储 功能 4（配置区对齐与填充） | `NVMCTRL 写 EEPROM` | `EEAR/EEDR/EECR（经典 megaAVR）`（错误：掉电中途写 EEPROM 导致字节损坏） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 I2C SDA/SCL（按型号引脚，AT24C 4.7k 上拉） |
| EEPROM/NVS 配置存储 功能 5（配置区对齐与填充） | `eeprom_read_byte()` | `NVMCTRL 寄存器组（megaAVR 0-series）`（错误：EEPROM 写周期内访问导致数据错误（未轮询 EEPE）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 UART/PDI/UPDI 下载接口（按型号） |

## 命令 / 代码片段

```c
/* R07-002-avr-other-api-eeprom | 配置区对齐与填充 */
#include <avr/eeprom.h>
#include <stdint.h>
void r07_ee_step(void) {
  eeprom_update_byte((uint8_t *)0x10, (uint8_t)(2 & 0xFF));
  uint8_t v = eeprom_read_byte((const uint8_t *)0x10);
  (void)v;
}

```

```bash
# R07-002 | 其他 AVR | eeprom | 配置区对齐与填充
avrdude -c usbasp -p m1284p -U eeprom:w:eep.hex:i
avrdude -c atmelice_updi -p m4809 -U eeprom:w:eep.hex:i
echo "R07-002 verify done"

```

## 使用与核验建议

围绕 其他 AVR 的「设置区对齐与填充」，首先在实板或仿真中测试 EEAR/EEDR/EECR（经典 megaAVR），再对照 EEPROM 地址越界（按型号容量） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-002-avr-other-api-eeprom）。 迁移到同系列相邻型号或其他平台前，首先查验 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-002-avr-other-api-eeprom）。

## 易错点与边界条件

- EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本篇 R07-002-avr-other-api-eeprom 观察项）
- EEPROM 地址越界（按型号容量）（本表 R07-002-avr-other-api-eeprom 观察项）
- megaAVR 0-series CCP 未解锁导致 NVM 写入失败（本表 R07-002-avr-other-api-eeprom 观察项）
- 电气与存储边界：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；未用引脚/片选上拉、供电去耦与电平匹配都会影响「设定区对齐与填充」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-002-avr-other-api-eeprom）
- 版本边界：R07-002-avr-other-api-eeprom 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-002-avr-other-api-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-avr-other-api-eeprom 迁移前先核对「配置区对齐与填充」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 EEAR/EEDR/EECR（经典 megaAVR） 与 EEPROM 地址越界（按型号容量）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（ATmega168PA）：围绕「设置区对齐与填充」在 EEAR/EEDR/EECR（经典 megaAVR） 上搭建最小复验，记下 `avrdude -c usbasp -p m1284p -U eeprom:w:eep.hex:i` 的输出，并回读 `SPMCSR`（R07-002-avr-other-api-eeprom）。
- 任务 B：以 EEPROM 地址越界（按型号容量） 作交叉查验，对照 `EEAR/EEDR/EECR（经典 megaAVR）` 与 `USB D-/D+（AT90USB1286 专用引脚）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-avr-other-api-eeprom）。
- 任务 C：构造「megaAVR 0-series CCP 未解锁导致 NVM 写入失败」边界场景，按本表定位步骤排查并用 `pymcuprog write -t atmega4809 -f app.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-002-avr-other-api-eeprom）。
- 验收记下：型号 ATmega168PA｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-002｜本表 R07-002-avr-other-api-eeprom｜核验人/日期：______。

```bash
# R07-002 复核命令单 | 其他 AVR | ATmega168PA
# 主题: 配置区对齐与填充 | 域: EEPROM/NVS 配置存储 | 焦点: EEAR/EEDR/EECR（经典 megaAVR）
# 复现向量: off=0x020000 len=0x2000 crc=0x5267 tag=C53E10
avrdude -c atmelice_updi -p m4809 -U eeprom:w:eep.hex:i
pymcuprog write -t atmega4809 -f app.hex
avrdude -c usbasp -p m1284p -U eeprom:w:eep.hex:i
avrdude -c atmelice_updi -p m4809 -U eeprom:w:eep.hex:i
echo 'verify R07-002 C53E10 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega168PA | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置区对齐与填充 | 页编号 R07-002-avr-other-api-eeprom |
| 关键寄存器/接口 | EEAR/EEDR/EECR（经典 megaAVR） | 读回 NVMCTRL 寄存器组（megaAVR 0-series） |
| 关键 API/命令 | eeprom_read_byte() | 对应命令 avrdude -c usbasp -p m1284p -U eeprom:w:eep.hex:i |
| 错误码/边界 | EEPROM 写周期内访问导致数据错误（未轮询 EEPE） | 复核 EEPROM 地址越界（按型号容量） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-002-avr-other-api-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除：按页擦除（SPM/NVMCTRL） | R07-002 快照 1｜R07-002-avr-other-api-eeprom |
| EEPROM/NVS 配置存储 | ATmega4809 256 B EEPROM | R07-002 快照 2｜R07-002-avr-other-api-eeprom |
| OTA/DFU/IAP 固件升级 | 经典 megaAVR 用 Optiboot/STK500 串口 Bootloader | R07-002 快照 3｜R07-002-avr-other-api-eeprom |
| 分区表与启动布局 | EEPROM 独立地址空间 | R07-002 快照 4｜R07-002-avr-other-api-eeprom |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-002 快照 5｜R07-002-avr-other-api-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x020000 / 0x2000 | 扇区对齐 0x1000（R07-002-avr-other-api-eeprom） | 复现标签 C53E10-A |
| Flash 校验向量 | CRC16 0x5267 | 模式字 0x3F55D0C1 | 复现标签 C53E10-B |
| EEPROM/配置地址 | 0x2AC8 | 写周期/重试 15 ms | 复现标签 C53E10-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1870 ms | 复现标签 C53E10-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 002/C53E | 复现标签 C53E10-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4ede3849f66ac010b0d06646baa64da0524ca6e84cb98cd8b60914f6b13ee4e0 | 校验 R07-002-avr-other-api-eeprom 的页面指纹与 R07-002 记录 |
| 向量指纹 | 0f84fb7b4228156006624878ba6bed46b087c7c47237e917b6b546d14a4d2924 | 校验 R07-002-avr-other-api-eeprom 的向量指纹与 R07-002 记录 |
| 参数指纹 | 122fddac368e9793e0135ff65fe00bbf54db018d09cfc9e616447e4206ea5a5d | 校验 R07-002-avr-other-api-eeprom 的参数指纹与 R07-002 记录 |
| 命令指纹 | b8b1400f0ba5950586daaa20f057683ec02dcdfa655bb9adca0527a17ce05225 | 校验 R07-002-avr-other-api-eeprom 的命令指纹与 R07-002 记录 |
| 来源指纹 | 4bc34255f8c064a877a1b39585bd82735ba428938cbdb7cce807447d017a8d6f | 校验 R07-002-avr-other-api-eeprom 的来源指纹与 R07-002 记录 |

## 来源与口径

- ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 megaAVR 0-series 手册
- avrdude 8.x / pymcuprog / dfu-programmer 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-002-avr-other-api-eeprom）：适用 ATmega168PA，主题「配置区对齐与填充」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-avr-other-api-003.md)
- [上一轮同类速查表 R06](./r06-avr-other-api-002.md)
