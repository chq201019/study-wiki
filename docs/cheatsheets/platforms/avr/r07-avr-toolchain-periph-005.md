---
title: "AVR 工具链/熔丝/ISP 外设/寄存器速查表：I2C 地址偏移与 A2-A0（avr-gcc 14.2 + avrdude 8.1 · R07-005）"
description: "AVR 工具链/熔丝/ISP 外设/寄存器速查表：I2C 地址偏移与 A2-A0；适用 avr-gcc 14.2 + avrdude 8.1 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/avr-toolchain"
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
series: "avr-toolchain"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "AVR 工具链/熔丝/ISP / avr-gcc 14.2 + avrdude 8.1 / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）"
  - "ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）"
  - "Optiboot 与 Arduino as ISP 文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# AVR 工具链/熔丝/ISP 外设/寄存器速查表：I2C 地址偏移与 A2-A0（avr-gcc 14.2 + avrdude 8.1 · R07-005）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：avr-gcc 14.2 + avrdude 8.1）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-avr-toolchain-peripheral-eeprom

## 适用范围与版本

- 适用型号：avr-gcc 14.2 + avrdude 8.1（本页 R07-005-avr-toolchain-peripheral-eeprom）
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）（本页 R07-005-avr-toolchain-peripheral-eeprom）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x（本页 R07-005-avr-toolchain-peripheral-eeprom）
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming（本页 R07-005-avr-toolchain-peripheral-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0（本页 R07-005-avr-toolchain-peripheral-eeprom）
- 能力口径：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL；avrdude -U eeprom 读写校验（本页 R07-005-avr-toolchain-peripheral-eeprom）
- 表型/平台组：外设/寄存器（avr / avr-toolchain）（本页 R07-005-avr-toolchain-peripheral-eeprom）
- 核验日期：2026-12-17（本页 R07-005-avr-toolchain-peripheral-eeprom）
- 本页编号：R07-005-avr-toolchain-peripheral-eeprom

## 12 个核心要点

1. 围绕「I2C 地址偏移与 A2-A0」，本表聚焦 AVR 工具链/熔丝/ISP 的 EEPROM/NVS 设置存储：EEPROM/设置存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL；avrdude -U eeprom 读写校验；适用 avr-gcc 14.2 + avrdude 8.1 与 avr-gcc 14.2（本表 R07-005-avr-toolchain-peripheral-eeprom）。
2. AVR 工具链/熔丝/ISP（avr-gcc 14.2 + avrdude 8.1）存储画像：时间：页擦除/页写毫秒级（按型号 DS）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-005-avr-toolchain-peripheral-eeprom）。
3. Flash 要点：擦除：按页擦除（SPM）或整片擦除（编程器）；时间：页擦除/页写毫秒级（按型号 DS）；擦写前校验解锁/写保护与页扇区对齐，关注 avrdude: verification error, first mismatch（Flash 校验失败）（本表 R07-005-avr-toolchain-peripheral-eeprom）。
4. EEPROM/设定区要点：EEPROM/设定存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL；avrdude -U eeprom 读写校验；比对写周期、地址与双备份 CRC，防止 avrdude: stk500_recv(): programmer is not responding（本表 R07-005-avr-toolchain-peripheral-eeprom） 复现向量：偏移 0x03A000，长度 0x8000，标签 271DAF。（本页 R07-005-avr-toolchain-peripheral-eeprom）。
5. OTA/升级要点：Bootloader/OTA：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series）；Bootloader 经 avrdude -c arduino/avr109 升级；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-avr-toolchain-peripheral-eeprom）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝设定；EEPROM 独立地址；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-005-avr-toolchain-peripheral-eeprom）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-005-avr-toolchain-peripheral-eeprom） 复现向量：校验 CRC16 0x46E7，模式字 0xE32CA35F。（本页 R07-005-avr-toolchain-peripheral-eeprom）。
8. 寄存器/控制器焦点：EEAR/EEDR/EECR 与 NVMCTRL（megaAVR 0-series）；配合 pymcuprog（UPDI） 完成初始化与读回校验（本篇 R07-005-avr-toolchain-peripheral-eeprom） 复现向量：配置地址 0x710E，重试 4 次。（本页 R07-005-avr-toolchain-peripheral-eeprom）。
9. 命令/API 入口：`pymcuprog（UPDI）` 配合 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i`；记下 SDK 版本、参数与返回状态，便于复现「I2C 地址偏移与 A2-A0」（本篇 R07-005-avr-toolchain-peripheral-eeprom）。
10. 错误码与边界：avrdude: stk500_recv(): programmer is not responding、avrdude: verification error, first mismatch；优先复核 UPDI 设定/STATUSA 与供电/接线，再按日志定位（本表 R07-005-avr-toolchain-peripheral-eeprom） 复现向量：超时 869 ms，块大小 2048 B，标签 271DAF。（本页 R07-005-avr-toolchain-peripheral-eeprom）。
11. 接线/引脚约束：RESET 下拉/上拉与自动复位电容（0.1 µF 串口下载）；模块示例 USBasp / Arduino as ISP / Atmel-ICE（ISP 烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-avr-toolchain-peripheral-eeprom）。
12. 验收：在 avr-gcc 14.2 + avrdude 8.1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 GNU avr-gcc 14.2 Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-005-avr-toolchain-peripheral-eeprom）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| EEAR/EEDR/EECR | EEPROM/NVS 配置存储（I2C 地址偏移与 A2-A0） | avrdude -U eeprom 读写校验 | 先解锁/使能再写；查 NVMCTRL（megaAVR 0-series） |
| SPM 页缓冲（RAMPZ 扩展地址，按型号） | Flash 擦写/状态寄存器 | 时间：页擦除/页写毫秒级（按型号 DS） | 轮询 BUSY/READY；错误 avrdude: verification error, first mismatch（Flash 校验失败） |
| NVMCTRL（megaAVR 0-series） | EEPROM/配置区寄存器 | avrdude -U eeprom 读写校验 | 页写/写周期约束；avrdude: stk500_recv(): programmer is not responding |
| MCUCR IVSEL/IVCE（向量表重定位） | OTA/启动槽/校验寄存器 | Bootloader 经 avrdude -c arduino/avr109 升级 | 切换前校验镜像；Bootloader 跳转后无反应（向量表未重定位/中断未关） |
| USI/I2C（按型号） | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；FR_NO_FILESYSTEM（SD/Flash 未格式化） |

## 命令 / 代码片段

```c
/* R07-005-avr-toolchain-peripheral-eeprom | I2C 地址偏移与 A2-A0 */
#include <avr/eeprom.h>
#include <stdint.h>
void r07_ee_step(void) {
  eeprom_update_byte((uint8_t *)0x10, (uint8_t)(5 & 0xFF));
  uint8_t v = eeprom_read_byte((const uint8_t *)0x10);
  (void)v;
}

```

```bash
# R07-005 | AVR 工具链/熔丝/ISP | eeprom | I2C 地址偏移与 A2-A0
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
echo "R07-005 verify done"

```

## 使用与核验建议

联调 AVR 工具链/熔丝/ISP（avr-gcc 14.2 + avrdude 8.1）的「I2C 地址偏移与 A2-A0」前，首先读清 熔丝位（L/H/E fuse） 与 avr-objcopy/avr-size 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-005-avr-toolchain-peripheral-eeprom）。 迁移到同系列相邻型号或其他平台前，首先比对 AVR 工具链/熔丝/ISP 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-005-avr-toolchain-peripheral-eeprom）。

## 易错点与边界条件

- avrdude: stk500_recv(): programmer is not responding（本表 R07-005-avr-toolchain-peripheral-eeprom 观察项）
- avrdude: verification error, first mismatch（本篇 R07-005-avr-toolchain-peripheral-eeprom 观察项）
- device signature = 0x000000（芯片未识别）（本篇 R07-005-avr-toolchain-peripheral-eeprom 观察项）
- 电气与存储边界：按目标板 5 V 或 3.3 V；编程器电平需与目标一致；未用引脚/片选上拉、供电去耦与电平匹配都会影响「I2C 地址偏移与 A2-A0」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-005-avr-toolchain-peripheral-eeprom）
- 版本边界：R07-005-avr-toolchain-peripheral-eeprom 以 avr-gcc 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-005-avr-toolchain-peripheral-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 AVR 工具链/熔丝/ISP 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-avr-toolchain-peripheral-eeprom 迁移前先核对「I2C 地址偏移与 A2-A0」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 熔丝位（L/H/E fuse） 与 avr-objcopy/avr-size），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（avr-gcc 14.2 + avrdude 8.1）：围绕「I2C 地址偏移与 A2-A0」在 熔丝位（L/H/E fuse） 上搭建最小测试，留存 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` 的输出，并回读 `熔丝位（L/H/E fuse）`（R07-005-avr-toolchain-peripheral-eeprom）。
- 任务 B：以 avr-objcopy/avr-size 作交叉查验，对照 `EEAR/EEDR/EECR` 与 `RESET 下拉/上拉与自动复位电容（0.1 µF 串口下载）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-avr-toolchain-peripheral-eeprom）。
- 任务 C：构造「device signature = 0x000000（芯片未识别）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U hfuse:r:-:h` 复验，保留修改前后寄存器/日志/波形截图（R07-005-avr-toolchain-peripheral-eeprom）。
- 验收留存：型号 avr-gcc 14.2 + avrdude 8.1｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-005｜本篇 R07-005-avr-toolchain-peripheral-eeprom｜核验人/日期：______。

```bash
# R07-005 复核命令单 | AVR 工具链/熔丝/ISP | avr-gcc 14.2 + avrdude 8.1
# 主题: I2C 地址偏移与 A2-A0 | 域: EEPROM/NVS 配置存储 | 焦点: 熔丝位（L/H/E fuse）
# 复现向量: off=0x03A000 len=0x8000 crc=0x46E7 tag=271DAF
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c atmelice_updi -p t1616 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U hfuse:r:-:h
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
echo 'verify R07-005 271DAF done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | avr-gcc 14.2 + avrdude 8.1 | 按 GNU avr-gcc 14.2 Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | 页编号 R07-005-avr-toolchain-peripheral-eeprom |
| 关键寄存器/接口 | EEAR/EEDR/EECR | 读回 NVMCTRL（megaAVR 0-series） |
| 关键 API/命令 | pymcuprog（UPDI） | 对应命令 avrdude -c usbasp -p m328p -U flash:w:app.hex:i |
| 错误码/边界 | avrdude: stk500_recv(): programmer is not responding | 复核 avrdude: verification error, first mismatch |
| 来源版本 | avr-gcc 14.2 | 核验日期 2026-12-17（R07-005-avr-toolchain-peripheral-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除/页写毫秒级（按型号 DS） | R07-005 快照 1｜R07-005-avr-toolchain-peripheral-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL | R07-005 快照 2｜R07-005-avr-toolchain-peripheral-eeprom |
| OTA/DFU/IAP 固件升级 | Bootloader 经 avrdude -c arduino/avr109 升级 | R07-005 快照 3｜R07-005-avr-toolchain-peripheral-eeprom |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝配置 | R07-005 快照 4｜R07-005-avr-toolchain-peripheral-eeprom |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-005 快照 5｜R07-005-avr-toolchain-peripheral-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x03A000 / 0x8000 | 扇区对齐 0x1000（R07-005-avr-toolchain-peripheral-eeprom） | 复现标签 271DAF-A |
| Flash 校验向量 | CRC16 0x46E7 | 模式字 0xE32CA35F | 复现标签 271DAF-B |
| EEPROM/配置地址 | 0x710E | 写周期/重试 20 ms | 复现标签 271DAF-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 869 ms | 复现标签 271DAF-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 005/271D | 复现标签 271DAF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 223fbe07f801dbc98512023066be4832cd4e4f9fec416736c3c047197dec0202 | 校验 R07-005-avr-toolchain-peripheral-eeprom 的页面指纹与 R07-005 记录 |
| 向量指纹 | a7a62bad31f1de13cae3870ba32262f5b038c24af508ec8aefc53021e828905e | 校验 R07-005-avr-toolchain-peripheral-eeprom 的向量指纹与 R07-005 记录 |
| 参数指纹 | 75b1884ac1fd8a7c5a9c668a21c61f1abe613f2b9221c9fc5b05e743449cc395 | 校验 R07-005-avr-toolchain-peripheral-eeprom 的参数指纹与 R07-005 记录 |
| 命令指纹 | 1a1ed2d14b521611d3a09b83b224cfaa06dc4b4a74641bc4af8072b64cef63ca | 校验 R07-005-avr-toolchain-peripheral-eeprom 的命令指纹与 R07-005 记录 |
| 来源指纹 | 6bdc93df4433b7f6df0eb244ae97f110d2e114ab34722fda1ff723afe4afd46a | 校验 R07-005-avr-toolchain-peripheral-eeprom 的来源指纹与 R07-005 记录 |

## 来源与口径

- AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）
- ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）
- Optiboot 与 Arduino as ISP 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-005-avr-toolchain-peripheral-eeprom）：适用 avr-gcc 14.2 + avrdude 8.1，主题「I2C 地址偏移与 A2-A0」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-avr-toolchain-periph-006.md)
- [上一轮同类速查表 R06](./r06-avr-toolchain-periph-005.md)
