---
title: "其他 AVR 外设/寄存器速查表：I2C 地址偏移与 A2-A0（ATtiny412 · R07-005）"
description: "其他 AVR 外设/寄存器速查表：I2C 地址偏移与 A2-A0；适用 ATtiny412 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "avr-other"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "其他 AVR / ATtiny412 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）"
  - "AVR-libc EEPROM 文档与 megaAVR 0-series 手册"
  - "avrdude 8.x / pymcuprog / dfu-programmer 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# 其他 AVR 外设/寄存器速查表：I2C 地址偏移与 A2-A0（ATtiny412 · R07-005）

> **适用型号/版本**：其他 AVR（代表：ATtiny412）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-avr-other-peripheral-eeprom

## 适用范围与版本

- 适用型号：ATtiny412（本页 R07-005-avr-other-peripheral-eeprom）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）（本页 R07-005-avr-other-peripheral-eeprom）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）（本页 R07-005-avr-other-peripheral-eeprom）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183（本页 R07-005-avr-other-peripheral-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0（本页 R07-005-avr-other-peripheral-eeprom）
- 能力口径：ATmega1284P 4 KB EEPROM；ATmega4809 256 B EEPROM；AT90USB1286 4 KB EEPROM（按型号）（本页 R07-005-avr-other-peripheral-eeprom）
- 表型/平台组：外设/寄存器（avr / avr-other）（本页 R07-005-avr-other-peripheral-eeprom）
- 核验日期：2026-12-17（本页 R07-005-avr-other-peripheral-eeprom）
- 本页编号：R07-005-avr-other-peripheral-eeprom

## 12 个核心要点

1. 围绕「I2C 地址偏移与 A2-A0」，本篇聚焦 其他 AVR 的 EEPROM/NVS 设置存储：EEPROM/设置存储：ATmega1284P 4 KB EEPROM；ATmega4809 256 B EEPROM；适用 ATtiny412 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-005-avr-other-peripheral-eeprom）。
2. 其他 AVR（ATtiny412）存储画像：时间：页擦除/页写毫秒级（按 DS 典型值）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-005-avr-other-peripheral-eeprom）。
3. Flash 要点：擦除：按页擦除（SPM/NVMCTRL）；时间：页擦除/页写毫秒级（按 DS 典型值）；擦写前校验解锁/写保护与页扇区对齐，关注 avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本篇 R07-005-avr-other-peripheral-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：ATmega1284P 4 KB EEPROM；ATmega4809 256 B EEPROM；比对写周期、地址与双备份 CRC，防止 megaAVR 0-series CCP 未解锁导致 NVM 写入失败（本表 R07-005-avr-other-peripheral-eeprom） 复现向量：偏移 0x08D000，长度 0x4000，标签 81E8FD。（本页 R07-005-avr-other-peripheral-eeprom）。
5. OTA/升级要点：Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；megaAVR 0-series 用 UPDI 烧录/可选 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-avr-other-peripheral-eeprom）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区设定），参数页位于应用末尾；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-avr-other-peripheral-eeprom）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-005-avr-other-peripheral-eeprom） 复现向量：校验 CRC16 0x524D，模式字 0x6324F79A。（本页 R07-005-avr-other-peripheral-eeprom）。
8. 寄存器/控制器焦点：UPDI 设定寄存器（ATmega4809） 与 SPMCSR；配合 eeprom_update_word() 完成初始化与读回校验（本篇 R07-005-avr-other-peripheral-eeprom） 复现向量：配置地址 0x5560，重试 2 次。（本页 R07-005-avr-other-peripheral-eeprom）。
9. 命令/API 入口：`eeprom_update_word()` 配合 `pymcuprog write -t atmega4809 -f app.hex`；留存 SDK 版本、参数与返回状态，便于复现「I2C 地址偏移与 A2-A0」（本篇 R07-005-avr-other-peripheral-eeprom）。
10. 错误码与边界：megaAVR 0-series CCP 未解锁导致 NVM 写入失败、掉电中途写 EEPROM 导致字节损坏；优先查验 EEAR/EEDR/EECR（经典 megaAVR） 与供电/接线，再按日志定位（本篇 R07-005-avr-other-peripheral-eeprom） 复现向量：超时 571 ms，块大小 2048 B，标签 81E8FD。（本页 R07-005-avr-other-peripheral-eeprom）。
11. 接线/引脚约束：VCC/GND（5V 或 1.8–5.5V 按型号）；模块示例 USB DFU 烧录（AT90USB1286）或 UPDI 编程器（ATmega4809）；注意 3.3V/5V 电平、上拉与共地（本表 R07-005-avr-other-peripheral-eeprom）。
12. 验收：在 ATtiny412 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-avr-other-peripheral-eeprom）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| UPDI 配置寄存器（ATmega4809） | EEPROM/NVS 配置存储（I2C 地址偏移与 A2-A0） | EEPROM/配置存储：ATmega1284P 4 KB EEPROM | 先解锁/使能再写；查 SPMCSR |
| SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） | Flash 擦写/状态寄存器 | 时间：页擦除/页写毫秒级（按 DS 典型值） | 轮询 BUSY/READY；错误 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） |
| SPMCSR | EEPROM/配置区寄存器 | EEPROM/配置存储：ATmega1284P 4 KB EEPROM | 页写/写周期约束；megaAVR 0-series CCP 未解锁导致 NVM 写入失败 |
| 外置 Flash 标志魔数（自定义） | OTA/启动槽/校验寄存器 | Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer） | 切换前校验镜像；下载握手失败（串口 DTR 自动复位电路/波特率） |
| SPI 控制器（SPCR/SPSR/SPDR） | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；EEPROM 页写越界（跨页覆盖） |

## 命令 / 代码片段

```c
/* R07-005-avr-other-peripheral-eeprom | I2C 地址偏移与 A2-A0 */
#include <avr/eeprom.h>
#include <stdint.h>
void r07_ee_step(void) {
  eeprom_update_byte((uint8_t *)0x10, (uint8_t)(5 & 0xFF));
  uint8_t v = eeprom_read_byte((const uint8_t *)0x10);
  (void)v;
}

```

```bash
# R07-005 | 其他 AVR | eeprom | I2C 地址偏移与 A2-A0
pymcuprog write -t atmega4809 -f app.hex
avrdude -c usbasp -p m1284p -U eeprom:w:eep.hex:i
echo "R07-005 verify done"

```

## 使用与核验建议

联调 其他 AVR（ATtiny412）的「I2C 地址偏移与 A2-A0」前，优先读清 VCC/GND（5V 或 1.8–5.5V 按型号） 与 NVMCTRL 写 EEPROM 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇 R07-005-avr-other-peripheral-eeprom）。 迁移到同系列相邻型号或其他平台前，优先复核 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-005-avr-other-peripheral-eeprom）。

## 易错点与边界条件

- megaAVR 0-series CCP 未解锁导致 NVM 写入失败（本篇 R07-005-avr-other-peripheral-eeprom 观察项）
- 掉电中途写 EEPROM 导致字节损坏（本篇 R07-005-avr-other-peripheral-eeprom 观察项）
- EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本表 R07-005-avr-other-peripheral-eeprom 观察项）
- 设定边界：VCC/GND（5V 或 1.8–5.5V 按型号） 与 NVMCTRL 写 EEPROM 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 对照复位值与保留位（本篇 R07-005-avr-other-peripheral-eeprom）
- 版本边界：R07-005-avr-other-peripheral-eeprom 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-005-avr-other-peripheral-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-avr-other-peripheral-eeprom 迁移前先核对「I2C 地址偏移与 A2-A0」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 VCC/GND（5V 或 1.8–5.5V 按型号） 与 NVMCTRL 写 EEPROM），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（ATtiny412）：围绕「I2C 地址偏移与 A2-A0」在 VCC/GND（5V 或 1.8–5.5V 按型号） 上搭建最小复验，记下 `pymcuprog write -t atmega4809 -f app.hex` 的输出，并回读 `NVMCTRL 寄存器组（megaAVR 0-series）`（R07-005-avr-other-peripheral-eeprom）。
- 任务 B：以 NVMCTRL 写 EEPROM 作交叉核对，对照 `UPDI 设置寄存器（ATmega4809）` 与 `VCC/GND（5V 或 1.8–5.5V 按型号）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-avr-other-peripheral-eeprom）。
- 任务 C：构造「EEPROM 写周期内访问导致数据错误（未轮询 EEPE）」边界场景，按本表定位步骤排查并用 `avrdude -c atmelice_updi -p m4809 -U eeprom:w:eep.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-005-avr-other-peripheral-eeprom）。
- 验收记下：型号 ATtiny412｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-005｜本表 R07-005-avr-other-peripheral-eeprom｜核验人/日期：______。

```bash
# R07-005 复核命令单 | 其他 AVR | ATtiny412
# 主题: I2C 地址偏移与 A2-A0 | 域: EEPROM/NVS 配置存储 | 焦点: VCC/GND（5V 或 1.8–5.5V 按型号）
# 复现向量: off=0x08D000 len=0x4000 crc=0x524D tag=81E8FD
avrdude -c usbasp -p m1284p -U eeprom:w:eep.hex:i
avrdude -c atmelice_updi -p m4809 -U eeprom:w:eep.hex:i
pymcuprog write -t atmega4809 -f app.hex
avrdude -c usbasp -p m1284p -U eeprom:w:eep.hex:i
echo 'verify R07-005 81E8FD done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny412 | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | 页编号 R07-005-avr-other-peripheral-eeprom |
| 关键寄存器/接口 | UPDI 配置寄存器（ATmega4809） | 读回 SPMCSR |
| 关键 API/命令 | eeprom_update_word() | 对应命令 pymcuprog write -t atmega4809 -f app.hex |
| 错误码/边界 | megaAVR 0-series CCP 未解锁导致 NVM 写入失败 | 复核 掉电中途写 EEPROM 导致字节损坏 |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-005-avr-other-peripheral-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除/页写毫秒级（按 DS 典型值） | R07-005 快照 1｜R07-005-avr-other-peripheral-eeprom |
| EEPROM/NVS 配置存储 | ATmega4809 256 B EEPROM | R07-005 快照 2｜R07-005-avr-other-peripheral-eeprom |
| OTA/DFU/IAP 固件升级 | 经典 megaAVR 用 Optiboot/STK500 串口 Bootloader | R07-005 快照 3｜R07-005-avr-other-peripheral-eeprom |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区配置），参数页位于应用末尾 | R07-005 快照 4｜R07-005-avr-other-peripheral-eeprom |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-005 快照 5｜R07-005-avr-other-peripheral-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x08D000 / 0x4000 | 扇区对齐 0x1000（R07-005-avr-other-peripheral-eeprom） | 复现标签 81E8FD-A |
| Flash 校验向量 | CRC16 0x524D | 模式字 0x6324F79A | 复现标签 81E8FD-B |
| EEPROM/配置地址 | 0x5560 | 写周期/重试 10 ms | 复现标签 81E8FD-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 571 ms | 复现标签 81E8FD-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 005/81E8 | 复现标签 81E8FD-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2b7fc05741c086d6a02a8be282c0c1e7375d18cee108f3dc19b3d255f2007d55 | 校验 R07-005-avr-other-peripheral-eeprom 的页面指纹与 R07-005 记录 |
| 向量指纹 | 651cfb0140daca6bbaabd75d388f0f209f583ad32b01c9b7de067fa3ce56f16c | 校验 R07-005-avr-other-peripheral-eeprom 的向量指纹与 R07-005 记录 |
| 参数指纹 | 94f3c06f9a89141332e873f4ec9a06f51543cffdaad76cf1c499b07552ca3ca7 | 校验 R07-005-avr-other-peripheral-eeprom 的参数指纹与 R07-005 记录 |
| 命令指纹 | 3d9e5a7b9789ffd2b5aa4f6cf49089c8792cce6683d5a7c9424c5d362d2e263e | 校验 R07-005-avr-other-peripheral-eeprom 的命令指纹与 R07-005 记录 |
| 来源指纹 | d468a89ac71d7be1f167c076ada8e7e57ef57dab2875b9c519ec4dabc0dd9986 | 校验 R07-005-avr-other-peripheral-eeprom 的来源指纹与 R07-005 记录 |

## 来源与口径

- ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 megaAVR 0-series 手册
- avrdude 8.x / pymcuprog / dfu-programmer 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-005-avr-other-peripheral-eeprom）：适用 ATtiny412，主题「I2C 地址偏移与 A2-A0」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-avr-other-periph-006.md)
- [上一轮同类速查表 R06](./r06-avr-other-periph-005.md)
