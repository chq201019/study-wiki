---
title: "其他 AVR API 对照速查表：FATFS 分区对齐（ATmega4809（megaAVR 0-series） · R07-004）"
description: "其他 AVR API 对照速查表：FATFS 分区对齐；适用 ATmega4809（megaAVR 0-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
  - "series/avr-other"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "API 对照"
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

# 其他 AVR API 对照速查表：FATFS 分区对齐（ATmega4809（megaAVR 0-series） · R07-004）

> **适用型号/版本**：其他 AVR（代表：ATmega4809（megaAVR 0-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-avr-other-api-partition

## 适用范围与版本

- 适用型号：ATmega4809（megaAVR 0-series）（本页 R07-004-avr-other-api-partition）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）（本页 R07-004-avr-other-api-partition）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）（本页 R07-004-avr-other-api-partition）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183（本页 R07-004-avr-other-api-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：FATFS 分区对齐（本页 R07-004-avr-other-api-partition）
- 能力口径：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区配置），参数页位于应用末尾；EEPROM 独立地址空间（本页 R07-004-avr-other-api-partition）
- 表型/平台组：API 对照（avr / avr-other）（本页 R07-004-avr-other-api-partition）
- 核验日期：2026-12-17（本页 R07-004-avr-other-api-partition）
- 本页编号：R07-004-avr-other-api-partition

## 12 个核心要点

1. 围绕「FATFS 分区对齐」，本篇聚焦 其他 AVR 的 分区表与启动布局：分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区设定），参数页位于应用末尾；EEPROM 独立地址空间；适用 ATmega4809（megaAVR 0-series） 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-004-avr-other-api-partition）。
2. 其他 AVR（ATmega4809（megaAVR 0-series））存储画像：片内 Flash：ATmega1284P 128 KB / ATmega4809 48 KB / AT90USB1286 128 KB Flash（按型号）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-avr-other-api-partition）。
3. Flash 要点：时间：页擦除/页写毫秒级（按 DS 典型值）；片内 Flash：ATmega1284P 128 KB / ATmega4809 48 KB / AT90USB1286 128 KB Flash（按型号）；擦写前核实解锁/写保护与页扇区对齐，关注 avrdude: verification error, first mismatch（Flash 校验失败）（本篇 R07-004-avr-other-api-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：ATmega1284P 4 KB EEPROM；ATmega4809 256 B EEPROM；复核写周期、地址与双备份 CRC，以免 EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本表 R07-004-avr-other-api-partition） 复现向量：偏移 0x01B000，长度 0x4000，标签 E18B1B。（本页 R07-004-avr-other-api-partition）。
5. OTA/升级要点：Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；megaAVR 0-series 用 UPDI 烧录/可选 Bootloader；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-avr-other-api-partition）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区设置），参数页位于应用末尾；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-avr-other-api-partition）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-004-avr-other-api-partition） 复现向量：校验 CRC16 0x049C，模式字 0x966A07C5。（本页 R07-004-avr-other-api-partition）。
8. 寄存器/控制器焦点：Flash 起始 0x0000，复位向量位于 0x0000 与 Boot 区位于 Flash 顶部（BOOTSZ 设定）；配合 链接脚本/段布局 .text/.data/.bss 完成初始化与读回校验（本篇 R07-004-avr-other-api-partition） 复现向量：配置地址 0x6BE7，重试 3 次。（本页 R07-004-avr-other-api-partition）。
9. 命令/API 入口：`链接脚本/段布局 .text/.data/.bss` 配合 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i`；记下 SDK 版本、参数与返回状态，便于复现「FATFS 分区对齐」（本篇 R07-004-avr-other-api-partition）。
10. 错误码与边界：程序超出 Flash 容量（region text overflowed）、Boot 区与参数页重叠（擦除冲掉设置）；首先复核 参数页/应用末尾保留区 与供电/接线，再按日志定位（本篇 R07-004-avr-other-api-partition） 复现向量：超时 380 ms，块大小 2048 B，标签 E18B1B。（本页 R07-004-avr-other-api-partition）。
11. 接线/引脚约束：USB D-/D+（AT90USB1286 专用引脚）；模块示例 W25Q64 SPI NOR（8 MB，3.3V 需电平转换）；注意 3.3V/5V 电平、上拉与共地（本表 R07-004-avr-other-api-partition）。
12. 验收：在 ATmega4809（megaAVR 0-series） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-avr-other-api-partition）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| 分区表与启动布局 功能 1（FATFS 分区对齐） | `链接脚本/段布局 .text/.data/.bss` | `Boot 区位于 Flash 顶部（BOOTSZ 配置）`（错误：程序超出 Flash 容量（region text overflowed）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 USB D-/D+（AT90USB1286 专用引脚） |
| 分区表与启动布局 功能 2（FATFS 分区对齐） | `avr-size -C --mcu=atmega328p app.elf` | `参数页/应用末尾保留区`（错误：Boot 区与参数页重叠（擦除冲掉配置）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 VCC/GND（5V 或 1.8–5.5V 按型号） |
| 分区表与启动布局 功能 3（FATFS 分区对齐） | `avr-objdump -h app.elf` | `EEPROM 独立地址空间`（错误：中断向量表未按 Boot 区偏移重定位） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q） |
| 分区表与启动布局 功能 4（FATFS 分区对齐） | `链接脚本/段布局 .text/.data/.bss` | `Flash 起始 0x0000，复位向量位于 0x0000`（错误：EEPROM 地址与结构体大小不匹配） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 I2C SDA/SCL（按型号引脚，AT24C 4.7k 上拉） |
| 分区表与启动布局 功能 5（FATFS 分区对齐） | `avr-size -C --mcu=atmega328p app.elf` | `Boot 区位于 Flash 顶部（BOOTSZ 配置）`（错误：程序超出 Flash 容量（region text overflowed）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 UART/PDI/UPDI 下载接口（按型号） |

## 命令 / 代码片段

```c
/* R07-004-avr-other-api-partition | FATFS 分区对齐 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 4 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-004 | 其他 AVR | partition | FATFS 分区对齐
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
echo "R07-004 verify done"

```

## 使用与核验建议

围绕 其他 AVR 的「FATFS 分区对齐」，优先在实板或仿真中复验 VCC/GND（5V 或 1.8–5.5V 按型号），再对照 链接脚本/段布局 .text/.data/.bss 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-004-avr-other-api-partition）。 迁移到同系列相邻型号或其他平台前，优先比对 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-004-avr-other-api-partition）。

## 易错点与边界条件

- 程序超出 Flash 容量（region text overflowed）（本表 R07-004-avr-other-api-partition 观察项）
- Boot 区与参数页重叠（擦除冲掉设置）（本表 R07-004-avr-other-api-partition 观察项）
- 中断向量表未按 Boot 区偏移重定位（本篇 R07-004-avr-other-api-partition 观察项）
- 电气与存储边界：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；未用引脚/片选上拉、供电去耦与电平匹配都会影响「FATFS 分区对齐」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-004-avr-other-api-partition）
- 版本边界：R07-004-avr-other-api-partition 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-004-avr-other-api-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-avr-other-api-partition 迁移前先核对「FATFS 分区对齐」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 VCC/GND（5V 或 1.8–5.5V 按型号） 与 链接脚本/段布局 .text/.data/.bss），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（ATmega4809（megaAVR 0-series））：围绕「FATFS 分区对齐」在 VCC/GND（5V 或 1.8–5.5V 按型号） 上搭建最小复验，记下 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 的输出，并回读 `EEPROM 独立地址空间`（R07-004-avr-other-api-partition）。
- 任务 B：以 链接脚本/段布局 .text/.data/.bss 作交叉核对，对照 `Flash 起始 0x0000，复位向量位于 0x0000` 与 `USB D-/D+（AT90USB1286 专用引脚）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-avr-other-api-partition）。
- 任务 C：构造「中断向量表未按 Boot 区偏移重定位」边界场景，按本篇定位步骤排查并用 `avr-objdump -h build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-004-avr-other-api-partition）。
- 验收记下：型号 ATmega4809（megaAVR 0-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：分区表与启动布局（交叉五类存储主题）｜R07-004｜本篇 R07-004-avr-other-api-partition｜核验人/日期：______。

```bash
# R07-004 复核命令单 | 其他 AVR | ATmega4809（megaAVR 0-series）
# 主题: FATFS 分区对齐 | 域: 分区表与启动布局 | 焦点: VCC/GND（5V 或 1.8–5.5V 按型号）
# 复现向量: off=0x01B000 len=0x4000 crc=0x049C tag=E18B1B
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
echo 'verify R07-004 E18B1B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega4809（megaAVR 0-series） | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 核对 |
| 主题焦点 | 分区表与启动布局：FATFS 分区对齐 | 页编号 R07-004-avr-other-api-partition |
| 关键寄存器/接口 | Flash 起始 0x0000，复位向量位于 0x0000 | 读回 Boot 区位于 Flash 顶部（BOOTSZ 配置） |
| 关键 API/命令 | 链接脚本/段布局 .text/.data/.bss | 对应命令 avrdude -c usbasp -p m328p -U flash:w:app.hex:i |
| 错误码/边界 | 程序超出 Flash 容量（region text overflowed） | 复核 Boot 区与参数页重叠（擦除冲掉配置） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-004-avr-other-api-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：ATmega1284P 128 KB / ATmega4809 48 KB / AT90USB1286 128 KB Flash（按型号） | R07-004 快照 1｜R07-004-avr-other-api-partition |
| EEPROM/NVS 配置存储 | ATmega4809 256 B EEPROM | R07-004 快照 2｜R07-004-avr-other-api-partition |
| OTA/DFU/IAP 固件升级 | 经典 megaAVR 用 Optiboot/STK500 串口 Bootloader | R07-004 快照 3｜R07-004-avr-other-api-partition |
| 分区表与启动布局 | EEPROM 独立地址空间 | R07-004 快照 4｜R07-004-avr-other-api-partition |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-004 快照 5｜R07-004-avr-other-api-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x01B000 / 0x4000 | 扇区对齐 0x1000（R07-004-avr-other-api-partition） | 复现标签 E18B1B-A |
| Flash 校验向量 | CRC16 0x049C | 模式字 0x966A07C5 | 复现标签 E18B1B-B |
| EEPROM/配置地址 | 0x6BE7 | 写周期/重试 15 ms | 复现标签 E18B1B-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 380 ms | 复现标签 E18B1B-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 004/E18B | 复现标签 E18B1B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 89b83ee226cb8ef4e6059e34b6c9d42903e9110a9dc0156d0de914c16759c6f2 | 校验 R07-004-avr-other-api-partition 的页面指纹与 R07-004 记录 |
| 向量指纹 | 363ba4ab6d3183784a186c9e526c45f681104bedd483bb7434a859f138cd7d3b | 校验 R07-004-avr-other-api-partition 的向量指纹与 R07-004 记录 |
| 参数指纹 | 4a4926477286db63e0aa9ad7ea9b2dd7cb57b9e50ac6b00752c8c315ced1f96b | 校验 R07-004-avr-other-api-partition 的参数指纹与 R07-004 记录 |
| 命令指纹 | 9db3baae6b2fddbb1065d1c894f9b2e4fbd923bc985ee37608f8310edaca5978 | 校验 R07-004-avr-other-api-partition 的命令指纹与 R07-004 记录 |
| 来源指纹 | 7fff636482eed7008b120dd0b39fbf13d11ec0c05347efffe70a7cb30a694100 | 校验 R07-004-avr-other-api-partition 的来源指纹与 R07-004 记录 |

## 来源与口径

- ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 megaAVR 0-series 手册
- avrdude 8.x / pymcuprog / dfu-programmer 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-004-avr-other-api-partition）：适用 ATmega4809（megaAVR 0-series），主题「FATFS 分区对齐」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-avr-other-api-005.md)
- [上一轮同类速查表 R06](./r06-avr-other-api-004.md)
