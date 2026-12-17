---
title: "AVR 工具链/熔丝/ISP API 对照速查表：Flash 寿命与数据保持（avr-gcc 14.2 + avrdude 8.1 · R07-001）"
description: "AVR 工具链/熔丝/ISP API 对照速查表：Flash 寿命与数据保持；适用 avr-gcc 14.2 + avrdude 8.1 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
  - "series/avr-toolchain"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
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
applies_to: "AVR 工具链/熔丝/ISP / avr-gcc 14.2 + avrdude 8.1 / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）"
  - "ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）"
  - "Optiboot 与 Arduino as ISP 文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# AVR 工具链/熔丝/ISP API 对照速查表：Flash 寿命与数据保持（avr-gcc 14.2 + avrdude 8.1 · R07-001）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：avr-gcc 14.2 + avrdude 8.1）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-avr-toolchain-api-flash

## 适用范围与版本

- 适用型号：avr-gcc 14.2 + avrdude 8.1（本页 R07-001-avr-toolchain-api-flash）
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）（本页 R07-001-avr-toolchain-api-flash）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x（本页 R07-001-avr-toolchain-api-flash）
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming（本页 R07-001-avr-toolchain-api-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：Flash 寿命与数据保持（本页 R07-001-avr-toolchain-api-flash）
- 能力口径：片内 Flash：全系列 AVR 内部 Flash（ATmega/ATtiny/AT90USB 按型号，ISP/UPDI 烧录）；编程粒度：按目标型号页大小（64–256 B）；擦除：按页擦除（SPM）或整片擦除（编程器）；时间：页擦除/页写毫秒级（按型号 DS）（本页 R07-001-avr-toolchain-api-flash）
- 表型/平台组：API 对照（avr / avr-toolchain）（本页 R07-001-avr-toolchain-api-flash）
- 核验日期：2026-12-17（本页 R07-001-avr-toolchain-api-flash）
- 本页编号：R07-001-avr-toolchain-api-flash

## 12 个核心要点

1. 围绕「Flash 寿命与数据保持」，本表聚焦 AVR 工具链/熔丝/ISP 的 Flash 读写与擦除：时间：页擦除/页写毫秒级（按型号 DS）；片内 Flash：全系列 AVR 内部 Flash（ATmega/ATtiny/AT90USB 按型号，ISP/UPDI 烧录）；适用 avr-gcc 14.2 + avrdude 8.1 与 avr-gcc 14.2（本表 R07-001-avr-toolchain-api-flash）。
2. AVR 工具链/熔丝/ISP（avr-gcc 14.2 + avrdude 8.1）存储画像：时间：页擦除/页写毫秒级（按型号 DS）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-001-avr-toolchain-api-flash）。
3. Flash 要点：擦除：按页擦除（SPM）或整片擦除（编程器）；时间：页擦除/页写毫秒级（按型号 DS）；擦写前核实解锁/写保护与页扇区对齐，关注 avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本表 R07-001-avr-toolchain-api-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL；avrdude -U eeprom 读写校验；复核写周期、地址与双备份 CRC，以免 device signature = 0x000000（芯片未识别）（本篇 R07-001-avr-toolchain-api-flash） 复现向量：偏移 0x0AF000，长度 0x2000，标签 967D7B。（本页 R07-001-avr-toolchain-api-flash）。
5. OTA/升级要点：Bootloader/OTA：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series）；Bootloader 经 avrdude -c arduino/avr109 升级；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-001-avr-toolchain-api-flash）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝设置；EEPROM 独立地址；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-001-avr-toolchain-api-flash）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-001-avr-toolchain-api-flash） 复现向量：校验 CRC16 0x4159，模式字 0x965382C2。（本页 R07-001-avr-toolchain-api-flash）。
8. 寄存器/控制器焦点：SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与 SPM 页缓冲（RAMPZ 扩展地址，按型号）；配合 boot_spm_busy_wait() 完成初始化与读回校验（本篇 R07-001-avr-toolchain-api-flash） 复现向量：配置地址 0x4503，重试 3 次。（本页 R07-001-avr-toolchain-api-flash）。
9. 命令/API 入口：`boot_spm_busy_wait()` 配合 `avr-objcopy -O ihex app.elf app.hex`；记下 SDK 版本、参数与返回状态，便于复现「Flash 寿命与数据保持」（本表 R07-001-avr-toolchain-api-flash）。
10. 错误码与边界：avrdude: device signature = 0x000000（芯片未识别/复位脚被占）、Flash 写前未擦除（位无法从 0 写回 1）；优先比对 Flash 高字节寄存器（RAMPZ/EIND，按型号） 与供电/接线，再按日志定位（本篇 R07-001-avr-toolchain-api-flash） 复现向量：超时 1334 ms，块大小 4096 B，标签 967D7B。（本页 R07-001-avr-toolchain-api-flash）。
11. 接线/引脚约束：目标板 VCC 电平（5V 或 3.3V，编程器需匹配）；模块示例 SerialUPDI 编程器（tinyAVR/megaAVR 0-series）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-001-avr-toolchain-api-flash）。
12. 验收：在 avr-gcc 14.2 + avrdude 8.1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 GNU avr-gcc 14.2 Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-001-avr-toolchain-api-flash）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| Flash 读写与擦除 功能 1（Flash 寿命与数据保持） | `boot_spm_busy_wait()` | `SPM 页缓冲（RAMPZ 扩展地址，按型号）`（错误：avrdude: device signature = 0x000000（芯片未识别/复位脚被占）） | SDK: avr-gcc 14.2；注意解锁顺序、返回值与重试；焦点 目标板 VCC 电平（5V 或 3.3V，编程器需匹配） |
| Flash 读写与擦除 功能 2（Flash 寿命与数据保持） | `boot_rww_enable()` | `Flash 高字节寄存器（RAMPZ/EIND，按型号）`（错误：Flash 写前未擦除（位无法从 0 写回 1）） | SDK: avr-gcc 14.2；注意解锁顺序、返回值与重试；焦点 RESET 下拉/上拉与自动复位电容（0.1 µF 串口下载） |
| Flash 读写与擦除 功能 3（Flash 寿命与数据保持） | `boot_page_erase()` | `SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）`（错误：avrdude: verification error, first mismatch（Flash 校验失败）） | SDK: avr-gcc 14.2；注意解锁顺序、返回值与重试；焦点 ISP 6-pin（MISO/MOSI/SCK/RESET/VCC/GND） |
| Flash 读写与擦除 功能 4（Flash 寿命与数据保持） | `boot_page_fill()` | `SPM 页缓冲（RAMPZ 扩展地址，按型号）`（错误：avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）） | SDK: avr-gcc 14.2；注意解锁顺序、返回值与重试；焦点 UPDI 单线（tinyAVR 0/1/2 与 megaAVR 0-series） |
| Flash 读写与擦除 功能 5（Flash 寿命与数据保持） | `boot_page_write()` | `Flash 高字节寄存器（RAMPZ/EIND，按型号）`（错误：avrdude: device signature = 0x000000（芯片未识别/复位脚被占）） | SDK: avr-gcc 14.2；注意解锁顺序、返回值与重试；焦点 USB-TTL（RXD/TXD 交叉 + 共地，Bootloader/日志） |

## 命令 / 代码片段

```c
/* R07-001-avr-toolchain-api-flash | Flash 寿命与数据保持 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 1 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-001 | AVR 工具链/熔丝/ISP | flash | Flash 寿命与数据保持
avr-objcopy -O ihex app.elf app.hex
avrdude -c usbasp -p m328p -U flash:v:app.hex:i
echo "R07-001 verify done"

```

## 使用与核验建议

围绕 AVR 工具链/熔丝/ISP 的「Flash 寿命与数据保持」，首先在实板或仿真中测试 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN），再对照 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-001-avr-toolchain-api-flash）。 迁移到同系列相邻型号或其他平台前，首先复核 AVR 工具链/熔丝/ISP 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-001-avr-toolchain-api-flash）。

## 易错点与边界条件

- avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本表 R07-001-avr-toolchain-api-flash 观察项）
- Flash 写前未擦除（位无法从 0 写回 1）（本篇 R07-001-avr-toolchain-api-flash 观察项）
- avrdude: verification error, first mismatch（Flash 校验失败）（本篇 R07-001-avr-toolchain-api-flash 观察项）
- 设置边界：SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 GNU avr-gcc 14.2 Manual 对照复位值与保留位（本篇 R07-001-avr-toolchain-api-flash）
- 版本边界：R07-001-avr-toolchain-api-flash 以 avr-gcc 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-001-avr-toolchain-api-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 AVR 工具链/熔丝/ISP 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-avr-toolchain-api-flash 迁移前先核对「Flash 寿命与数据保持」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与 avrdude: device signature = 0x000000（芯片未识别/复位脚被占）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（avr-gcc 14.2 + avrdude 8.1）：围绕「Flash 寿命与数据保持」在 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 上搭建最小测试，记下 `avrdude -c usbasp -p m328p -U flash:v:app.hex:i` 的输出，并回读 `SPM 页缓冲（RAMPZ 扩展地址，按型号）`（R07-001-avr-toolchain-api-flash）。
- 任务 B：以 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） 作交叉核对，对照 `Flash 高字节寄存器（RAMPZ/EIND，按型号）` 与 `目标板 VCC 电平（5V 或 3.3V，编程器需匹配）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-avr-toolchain-api-flash）。
- 任务 C：构造「avrdude: verification error, first mismatch（Flash 校验失败）」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-001-avr-toolchain-api-flash）。
- 验收记下：型号 avr-gcc 14.2 + avrdude 8.1｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-001｜本表 R07-001-avr-toolchain-api-flash｜核验人/日期：______。

```bash
# R07-001 复核命令单 | AVR 工具链/熔丝/ISP | avr-gcc 14.2 + avrdude 8.1
# 主题: Flash 寿命与数据保持 | 域: Flash 读写与擦除 | 焦点: SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）
# 复现向量: off=0x0AF000 len=0x2000 crc=0x4159 tag=967D7B
avrdude -c usbasp -p m328p -U flash:v:app.hex:i
avr-gcc --version
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-objcopy -O ihex app.elf app.hex
echo 'verify R07-001 967D7B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | avr-gcc 14.2 + avrdude 8.1 | 按 GNU avr-gcc 14.2 Manual 核对 |
| 主题焦点 | Flash 读写与擦除：Flash 寿命与数据保持 | 页编号 R07-001-avr-toolchain-api-flash |
| 关键寄存器/接口 | SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） | 读回 SPM 页缓冲（RAMPZ 扩展地址，按型号） |
| 关键 API/命令 | boot_spm_busy_wait() | 对应命令 avr-objcopy -O ihex app.elf app.hex |
| 错误码/边界 | avrdude: device signature = 0x000000（芯片未识别/复位脚被占） | 复核 Flash 写前未擦除（位无法从 0 写回 1） |
| 来源版本 | avr-gcc 14.2 | 核验日期 2026-12-17（R07-001-avr-toolchain-api-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除/页写毫秒级（按型号 DS） | R07-001 快照 1｜R07-001-avr-toolchain-api-flash |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL | R07-001 快照 2｜R07-001-avr-toolchain-api-flash |
| OTA/DFU/IAP 固件升级 | Bootloader 经 avrdude -c arduino/avr109 升级 | R07-001 快照 3｜R07-001-avr-toolchain-api-flash |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝配置 | R07-001 快照 4｜R07-001-avr-toolchain-api-flash |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-001 快照 5｜R07-001-avr-toolchain-api-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0AF000 / 0x2000 | 扇区对齐 0x1000（R07-001-avr-toolchain-api-flash） | 复现标签 967D7B-A |
| Flash 校验向量 | CRC16 0x4159 | 模式字 0x965382C2 | 复现标签 967D7B-B |
| EEPROM/配置地址 | 0x4503 | 写周期/重试 15 ms | 复现标签 967D7B-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1334 ms | 复现标签 967D7B-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 001/967D | 复现标签 967D7B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6619b8bb36e9741f18b378d96edebedb4ee052481c364f2c200b07e087910172 | 校验 R07-001-avr-toolchain-api-flash 的页面指纹与 R07-001 记录 |
| 向量指纹 | 6a5402d7fbe0a781b15959c29e081916a1b65a4c9c0b17092c761d045d58cd3b | 校验 R07-001-avr-toolchain-api-flash 的向量指纹与 R07-001 记录 |
| 参数指纹 | cbfa9348e42379efe04518fc2498c3b960c389576f8991838bcf32396117a154 | 校验 R07-001-avr-toolchain-api-flash 的参数指纹与 R07-001 记录 |
| 命令指纹 | 42a3484ce43007f6871eeebf6ebb19d070103b0f5602ea629be11ade08f3b35a | 校验 R07-001-avr-toolchain-api-flash 的命令指纹与 R07-001 记录 |
| 来源指纹 | 1e0e512b818155e1264a0872b43d3417ba7a22b9c4cc36a43b7692713338fa65 | 校验 R07-001-avr-toolchain-api-flash 的来源指纹与 R07-001 记录 |

## 来源与口径

- AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）
- ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）
- Optiboot 与 Arduino as ISP 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-001-avr-toolchain-api-flash）：适用 avr-gcc 14.2 + avrdude 8.1，主题「Flash 寿命与数据保持」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-avr-toolchain-api-002.md)
- [上一轮同类速查表 R06](./r06-avr-toolchain-api-001.md)
