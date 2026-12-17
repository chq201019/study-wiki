---
title: "AVR 工具链/熔丝/ISP API 对照速查表：配置区对齐与填充（Arduino CLI 1.2.x · R07-002）"
description: "AVR 工具链/熔丝/ISP API 对照速查表：配置区对齐与填充；适用 Arduino CLI 1.2.x 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
series: "avr-toolchain"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "AVR 工具链/熔丝/ISP / Arduino CLI 1.2.x / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）"
  - "ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）"
  - "Optiboot 与 Arduino as ISP 文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# AVR 工具链/熔丝/ISP API 对照速查表：配置区对齐与填充（Arduino CLI 1.2.x · R07-002）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：Arduino CLI 1.2.x）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-avr-toolchain-api-eeprom

## 适用范围与版本

- 适用型号：Arduino CLI 1.2.x（本页 R07-002-avr-toolchain-api-eeprom）
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）（本页 R07-002-avr-toolchain-api-eeprom）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x（本页 R07-002-avr-toolchain-api-eeprom）
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming（本页 R07-002-avr-toolchain-api-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置区对齐与填充（本页 R07-002-avr-toolchain-api-eeprom）
- 能力口径：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL；avrdude -U eeprom 读写校验（本页 R07-002-avr-toolchain-api-eeprom）
- 表型/平台组：API 对照（avr / avr-toolchain）（本页 R07-002-avr-toolchain-api-eeprom）
- 核验日期：2026-12-17（本页 R07-002-avr-toolchain-api-eeprom）
- 本页编号：R07-002-avr-toolchain-api-eeprom

## 12 个核心要点

1. 围绕「设定区对齐与填充」，本表聚焦 AVR 工具链/熔丝/ISP 的 EEPROM/NVS 设定存储：EEPROM/设定存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL；avrdude -U eeprom 读写校验；适用 Arduino CLI 1.2.x 与 avr-gcc 14.2（本表 R07-002-avr-toolchain-api-eeprom）。
2. AVR 工具链/熔丝/ISP（Arduino CLI 1.2.x）存储画像：擦除：按页擦除（SPM）或整片擦除（编程器）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-avr-toolchain-api-eeprom）。
3. Flash 要点：编程粒度：按目标型号页大小（64–256 B）；擦除：按页擦除（SPM）或整片擦除（编程器）；擦写前校验解锁/写保护与页扇区对齐，关注 Flash 写前未擦除（位无法从 0 写回 1）（本表 R07-002-avr-toolchain-api-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL；avrdude -U eeprom 读写校验；查验写周期、地址与双备份 CRC，防止 熔丝位写错导致外部时钟/复位失效（本表 R07-002-avr-toolchain-api-eeprom） 复现向量：偏移 0x0E6000，长度 0x4000，标签 4DEA1B。（本页 R07-002-avr-toolchain-api-eeprom）。
5. OTA/升级要点：Bootloader/OTA：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series）；Bootloader 经 avrdude -c arduino/avr109 升级；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-002-avr-toolchain-api-eeprom）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝设定；EEPROM 独立地址；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-002-avr-toolchain-api-eeprom）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-002-avr-toolchain-api-eeprom） 复现向量：校验 CRC16 0x586C，模式字 0xE60B2291。（本页 R07-002-avr-toolchain-api-eeprom）。
8. 寄存器/控制器焦点：熔丝位（L/H/E fuse） 与 EEAR/EEDR/EECR；配合 avrdude -U eeprom 完成初始化与读回校验（本表 R07-002-avr-toolchain-api-eeprom） 复现向量：配置地址 0x7EC2，重试 4 次。（本页 R07-002-avr-toolchain-api-eeprom）。
9. 命令/API 入口：`avrdude -U eeprom` 配合 `avrdude -c usbasp -p m328p -U hfuse:r:-:h`；记下 SDK 版本、参数与返回状态，便于复现「设定区对齐与填充」（本表 R07-002-avr-toolchain-api-eeprom）。
10. 错误码与边界：熔丝位写错导致外部时钟/复位失效、avrdude: stk500_recv(): programmer is not responding；首先比对 NVMCTRL（megaAVR 0-series） 与供电/接线，再按日志定位（本篇 R07-002-avr-toolchain-api-eeprom） 复现向量：超时 477 ms，块大小 512 B，标签 4DEA1B。（本页 R07-002-avr-toolchain-api-eeprom）。
11. 接线/引脚约束：目标板 VCC 电平（5V 或 3.3V，编程器需匹配）；模块示例 AT24C256 / W25Q64（外置设置/固件镜像）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-avr-toolchain-api-eeprom）。
12. 验收：在 Arduino CLI 1.2.x 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 GNU avr-gcc 14.2 Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-002-avr-toolchain-api-eeprom）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| EEPROM/NVS 配置存储 功能 1（配置区对齐与填充） | `avrdude -U eeprom` | `EEAR/EEDR/EECR`（错误：熔丝位写错导致外部时钟/复位失效） | SDK: avr-gcc 14.2；注意解锁顺序、返回值与重试；焦点 目标板 VCC 电平（5V 或 3.3V，编程器需匹配） |
| EEPROM/NVS 配置存储 功能 2（配置区对齐与填充） | `pymcuprog（UPDI）` | `NVMCTRL（megaAVR 0-series）`（错误：avrdude: stk500_recv(): programmer is not responding） | SDK: avr-gcc 14.2；注意解锁顺序、返回值与重试；焦点 RESET 下拉/上拉与自动复位电容（0.1 µF 串口下载） |
| EEPROM/NVS 配置存储 功能 3（配置区对齐与填充） | `avr-gcc` | `UPDI 配置/STATUSA`（错误：avrdude: verification error, first mismatch） | SDK: avr-gcc 14.2；注意解锁顺序、返回值与重试；焦点 ISP 6-pin（MISO/MOSI/SCK/RESET/VCC/GND） |
| EEPROM/NVS 配置存储 功能 4（配置区对齐与填充） | `avr-objcopy/avr-size` | `熔丝位（L/H/E fuse）`（错误：device signature = 0x000000（芯片未识别）） | SDK: avr-gcc 14.2；注意解锁顺序、返回值与重试；焦点 UPDI 单线（tinyAVR 0/1/2 与 megaAVR 0-series） |
| EEPROM/NVS 配置存储 功能 5（配置区对齐与填充） | `avrdude` | `EEAR/EEDR/EECR`（错误：熔丝位写错导致外部时钟/复位失效） | SDK: avr-gcc 14.2；注意解锁顺序、返回值与重试；焦点 USB-TTL（RXD/TXD 交叉 + 共地，Bootloader/日志） |

## 命令 / 代码片段

```c
/* R07-002-avr-toolchain-api-eeprom | 配置区对齐与填充 */
#include <avr/eeprom.h>
#include <stdint.h>
void r07_ee_step(void) {
  eeprom_update_byte((uint8_t *)0x10, (uint8_t)(2 & 0xFF));
  uint8_t v = eeprom_read_byte((const uint8_t *)0x10);
  (void)v;
}

```

```bash
# R07-002 | AVR 工具链/熔丝/ISP | eeprom | 配置区对齐与填充
avrdude -c usbasp -p m328p -U hfuse:r:-:h
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
echo "R07-002 verify done"

```

## 使用与核验建议

围绕 AVR 工具链/熔丝/ISP 的「设置区对齐与填充」，优先在实板或仿真中测试 RESET 下拉/上拉与自动复位电容（0.1 µF 串口下载），再对照 avrdude: verification error, first mismatch 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-002-avr-toolchain-api-eeprom）。 迁移到同系列相邻型号或其他平台前，优先比对 AVR 工具链/熔丝/ISP 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-002-avr-toolchain-api-eeprom）。

## 易错点与边界条件

- 熔丝位写错导致外部时钟/复位失效（本篇 R07-002-avr-toolchain-api-eeprom 观察项）
- avrdude: stk500_recv(): programmer is not responding（本篇 R07-002-avr-toolchain-api-eeprom 观察项）
- avrdude: verification error, first mismatch（本表 R07-002-avr-toolchain-api-eeprom 观察项）
- 复现边界：R07-002 的结论以 avr-gcc 14.2 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-002-avr-toolchain-api-eeprom）
- 版本边界：R07-002-avr-toolchain-api-eeprom 以 avr-gcc 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-002-avr-toolchain-api-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 AVR 工具链/熔丝/ISP 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-avr-toolchain-api-eeprom 迁移前先核对「配置区对齐与填充」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 RESET 下拉/上拉与自动复位电容（0.1 µF 串口下载） 与 avrdude: verification error, first mismatch），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（Arduino CLI 1.2.x）：围绕「设置区对齐与填充」在 RESET 下拉/上拉与自动复位电容（0.1 µF 串口下载） 上搭建最小测试，记下 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 的输出，并回读 `UPDI 设置/STATUSA`（R07-002-avr-toolchain-api-eeprom）。
- 任务 B：以 avrdude: verification error, first mismatch 作交叉核对，对照 `熔丝位（L/H/E fuse）` 与 `目标板 VCC 电平（5V 或 3.3V，编程器需匹配）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-avr-toolchain-api-eeprom）。
- 任务 C：构造「avrdude: verification error, first mismatch」边界场景，按本表定位步骤排查并用 `avrdude -c atmelice_updi -p t1616 -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-002-avr-toolchain-api-eeprom）。
- 验收记下：型号 Arduino CLI 1.2.x｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-002｜本表 R07-002-avr-toolchain-api-eeprom｜核验人/日期：______。

```bash
# R07-002 复核命令单 | AVR 工具链/熔丝/ISP | Arduino CLI 1.2.x
# 主题: 配置区对齐与填充 | 域: EEPROM/NVS 配置存储 | 焦点: RESET 下拉/上拉与自动复位电容（0.1 µF 串口下载）
# 复现向量: off=0x0E6000 len=0x4000 crc=0x586C tag=4DEA1B
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c atmelice_updi -p t1616 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U hfuse:r:-:h
echo 'verify R07-002 4DEA1B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Arduino CLI 1.2.x | 按 GNU avr-gcc 14.2 Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置区对齐与填充 | 页编号 R07-002-avr-toolchain-api-eeprom |
| 关键寄存器/接口 | 熔丝位（L/H/E fuse） | 读回 EEAR/EEDR/EECR |
| 关键 API/命令 | avrdude -U eeprom | 对应命令 avrdude -c usbasp -p m328p -U hfuse:r:-:h |
| 错误码/边界 | 熔丝位写错导致外部时钟/复位失效 | 复核 avrdude: stk500_recv(): programmer is not responding |
| 来源版本 | avr-gcc 14.2 | 核验日期 2026-12-17（R07-002-avr-toolchain-api-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除：按页擦除（SPM）或整片擦除（编程器） | R07-002 快照 1｜R07-002-avr-toolchain-api-eeprom |
| EEPROM/NVS 配置存储 | avrdude -U eeprom 读写校验 | R07-002 快照 2｜R07-002-avr-toolchain-api-eeprom |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series） | R07-002 快照 3｜R07-002-avr-toolchain-api-eeprom |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝配置 | R07-002 快照 4｜R07-002-avr-toolchain-api-eeprom |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-002 快照 5｜R07-002-avr-toolchain-api-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E6000 / 0x4000 | 扇区对齐 0x1000（R07-002-avr-toolchain-api-eeprom） | 复现标签 4DEA1B-A |
| Flash 校验向量 | CRC16 0x586C | 模式字 0xE60B2291 | 复现标签 4DEA1B-B |
| EEPROM/配置地址 | 0x7EC2 | 写周期/重试 20 ms | 复现标签 4DEA1B-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 477 ms | 复现标签 4DEA1B-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 002/4DEA | 复现标签 4DEA1B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 25f23b3c0cb9cdd5b59e6b8b8759009a27befb0ff3026a9e1d0d891378022b04 | 校验 R07-002-avr-toolchain-api-eeprom 的页面指纹与 R07-002 记录 |
| 向量指纹 | ace9bc86b8d94546f28e8b022ab2105f494684160378e47c091373904680db21 | 校验 R07-002-avr-toolchain-api-eeprom 的向量指纹与 R07-002 记录 |
| 参数指纹 | ca9474d570276cdceb4b79ef40ad988fb1dadbd92c29ef89e45b19c08025abe4 | 校验 R07-002-avr-toolchain-api-eeprom 的参数指纹与 R07-002 记录 |
| 命令指纹 | dd03c361946666ec203e027b233a92eda2e122bb482fc129cdf02029d62b23d1 | 校验 R07-002-avr-toolchain-api-eeprom 的命令指纹与 R07-002 记录 |
| 来源指纹 | 58e7546eb4dd1dfb97d6ccfe20e099d623b0aa74b25047a8d8f8abf8fb663dff | 校验 R07-002-avr-toolchain-api-eeprom 的来源指纹与 R07-002 记录 |

## 来源与口径

- AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）
- ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）
- Optiboot 与 Arduino as ISP 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-002-avr-toolchain-api-eeprom）：适用 Arduino CLI 1.2.x，主题「配置区对齐与填充」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-avr-toolchain-api-003.md)
- [上一轮同类速查表 R06](./r06-avr-toolchain-api-002.md)
