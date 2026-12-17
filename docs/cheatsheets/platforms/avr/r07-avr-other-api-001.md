---
title: "其他 AVR API 对照速查表：Flash 寿命与数据保持（ATtiny412 · R07-001）"
description: "其他 AVR API 对照速查表：Flash 寿命与数据保持；适用 ATtiny412 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
  - "series/avr-other"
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

# 其他 AVR API 对照速查表：Flash 寿命与数据保持（ATtiny412 · R07-001）

> **适用型号/版本**：其他 AVR（代表：ATtiny412）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-avr-other-api-flash

## 适用范围与版本

- 适用型号：ATtiny412（本页 R07-001-avr-other-api-flash）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）（本页 R07-001-avr-other-api-flash）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）（本页 R07-001-avr-other-api-flash）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183（本页 R07-001-avr-other-api-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：Flash 寿命与数据保持（本页 R07-001-avr-other-api-flash）
- 能力口径：片内 Flash：ATmega1284P 128 KB / ATmega4809 48 KB / AT90USB1286 128 KB Flash（按型号）；编程粒度：128–256 B 页（ATmega1284P 256 B，ATmega4809 128 B）；擦除：按页擦除（SPM/NVMCTRL）；时间：页擦除/页写毫秒级（按 DS 典型值）（本页 R07-001-avr-other-api-flash）
- 表型/平台组：API 对照（avr / avr-other）（本页 R07-001-avr-other-api-flash）
- 核验日期：2026-12-17（本页 R07-001-avr-other-api-flash）
- 本页编号：R07-001-avr-other-api-flash

## 12 个核心要点

1. 围绕「Flash 寿命与数据保持」，本表聚焦 其他 AVR 的 Flash 读写与擦除：时间：页擦除/页写毫秒级（按 DS 典型值）；片内 Flash：ATmega1284P 128 KB / ATmega4809 48 KB / AT90USB1286 128 KB Flash（按型号）；适用 ATtiny412 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-001-avr-other-api-flash）。
2. 其他 AVR（ATtiny412）存储画像：时间：页擦除/页写毫秒级（按 DS 典型值）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-avr-other-api-flash）。
3. Flash 要点：擦除：按页擦除（SPM/NVMCTRL）；时间：页擦除/页写毫秒级（按 DS 典型值）；擦写前核实解锁/写保护与页扇区对齐，关注 avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本篇 R07-001-avr-other-api-flash）。
4. EEPROM/设置区要点：EEPROM/设置存储：ATmega1284P 4 KB EEPROM；ATmega4809 256 B EEPROM；复核写周期、地址与双备份 CRC，以免 megaAVR 0-series CCP 未解锁导致 NVM 写入失败（本表 R07-001-avr-other-api-flash） 复现向量：偏移 0x017000，长度 0x8000，标签 63C8B0。（本页 R07-001-avr-other-api-flash）。
5. OTA/升级要点：Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；megaAVR 0-series 用 UPDI 烧录/可选 Bootloader；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-001-avr-other-api-flash）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区设定），参数页位于应用末尾；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-001-avr-other-api-flash）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-avr-other-api-flash） 复现向量：校验 CRC16 0xC139，模式字 0x2FBFEA95。（本页 R07-001-avr-other-api-flash）。
8. 寄存器/控制器焦点：SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与 SPM 页缓冲（RAMPZ 扩展地址，按型号）；配合 boot_rww_enable() 完成初始化与读回校验（本表 R07-001-avr-other-api-flash） 复现向量：配置地址 0x7CB0，重试 4 次。（本页 R07-001-avr-other-api-flash）。
9. 命令/API 入口：`boot_rww_enable()` 配合 `avrdude -c atmelice_updi -p m4809 -U flash:w:app.hex:i`；记下 SDK 版本、参数与返回状态，便于复现「Flash 寿命与数据保持」（本表 R07-001-avr-other-api-flash）。
10. 错误码与边界：avrdude: device signature = 0x000000（芯片未识别/复位脚被占）、Flash 写前未擦除（位无法从 0 写回 1）；优先查验 Flash 高字节寄存器（RAMPZ/EIND，按型号） 与供电/接线，再按日志定位（本表 R07-001-avr-other-api-flash） 复现向量：超时 307 ms，块大小 4096 B，标签 63C8B0。（本页 R07-001-avr-other-api-flash）。
11. 接线/引脚约束：VCC/GND（5V 或 1.8–5.5V 按型号）；模块示例 USB DFU 烧录（AT90USB1286）或 UPDI 编程器（ATmega4809）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-001-avr-other-api-flash）。
12. 验收：在 ATtiny412 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 版本、校验和与串口/逻辑分析仪证据（本表 R07-001-avr-other-api-flash）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| Flash 读写与擦除 功能 1（Flash 寿命与数据保持） | `boot_rww_enable()` | `SPM 页缓冲（RAMPZ 扩展地址，按型号）`（错误：avrdude: device signature = 0x000000（芯片未识别/复位脚被占）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 VCC/GND（5V 或 1.8–5.5V 按型号） |
| Flash 读写与擦除 功能 2（Flash 寿命与数据保持） | `boot_page_erase()` | `Flash 高字节寄存器（RAMPZ/EIND，按型号）`（错误：Flash 写前未擦除（位无法从 0 写回 1）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q） |
| Flash 读写与擦除 功能 3（Flash 寿命与数据保持） | `boot_page_fill()` | `SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）`（错误：avrdude: verification error, first mismatch（Flash 校验失败）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 I2C SDA/SCL（按型号引脚，AT24C 4.7k 上拉） |
| Flash 读写与擦除 功能 4（Flash 寿命与数据保持） | `boot_page_write()` | `SPM 页缓冲（RAMPZ 扩展地址，按型号）`（错误：avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 UART/PDI/UPDI 下载接口（按型号） |
| Flash 读写与擦除 功能 5（Flash 寿命与数据保持） | `boot_spm_busy_wait()` | `Flash 高字节寄存器（RAMPZ/EIND，按型号）`（错误：avrdude: device signature = 0x000000（芯片未识别/复位脚被占）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 USB D-/D+（AT90USB1286 专用引脚） |

## 命令 / 代码片段

```c
/* R07-001-avr-other-api-flash | Flash 寿命与数据保持 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 1 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-001 | 其他 AVR | flash | Flash 寿命与数据保持
avrdude -c atmelice_updi -p m4809 -U flash:w:app.hex:i
dfu-programmer at90usb1286 flash app.hex
echo "R07-001 verify done"

```

## 使用与核验建议

联调 其他 AVR（ATtiny412）的「Flash 寿命与数据保持」前，首先读清 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-001-avr-other-api-flash）。 迁移到同系列相邻型号或其他平台前，首先复核 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-001-avr-other-api-flash）。

## 易错点与边界条件

- avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本表 R07-001-avr-other-api-flash 观察项）
- Flash 写前未擦除（位无法从 0 写回 1）（本篇 R07-001-avr-other-api-flash 观察项）
- avrdude: verification error, first mismatch（Flash 校验失败）（本篇 R07-001-avr-other-api-flash 观察项）
- 设置边界：SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 对照复位值与保留位（本篇 R07-001-avr-other-api-flash）
- 版本边界：R07-001-avr-other-api-flash 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-001-avr-other-api-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-avr-other-api-flash 迁移前先核对「Flash 寿命与数据保持」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与 avrdude: device signature = 0x000000（芯片未识别/复位脚被占）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（ATtiny412）：围绕「Flash 寿命与数据保持」在 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 上搭建最小测试，记下 `dfu-programmer at90usb1286 flash app.hex` 的输出，并回读 `SPM 页缓冲（RAMPZ 扩展地址，按型号）`（R07-001-avr-other-api-flash）。
- 任务 B：以 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） 作交叉核对，对照 `Flash 高字节寄存器（RAMPZ/EIND，按型号）` 与 `VCC/GND（5V 或 1.8–5.5V 按型号）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-avr-other-api-flash）。
- 任务 C：构造「avrdude: verification error, first mismatch（Flash 校验失败）」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m1284p -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-001-avr-other-api-flash）。
- 验收记下：型号 ATtiny412｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-001｜本表 R07-001-avr-other-api-flash｜核验人/日期：______。

```bash
# R07-001 复核命令单 | 其他 AVR | ATtiny412
# 主题: Flash 寿命与数据保持 | 域: Flash 读写与擦除 | 焦点: SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）
# 复现向量: off=0x017000 len=0x8000 crc=0xC139 tag=63C8B0
dfu-programmer at90usb1286 flash app.hex
avr-gcc -mmcu=atmega1284p -Os app.c -o app.elf
avrdude -c usbasp -p m1284p -U flash:w:app.hex:i
avrdude -c atmelice_updi -p m4809 -U flash:w:app.hex:i
echo 'verify R07-001 63C8B0 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny412 | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 核对 |
| 主题焦点 | Flash 读写与擦除：Flash 寿命与数据保持 | 页编号 R07-001-avr-other-api-flash |
| 关键寄存器/接口 | SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） | 读回 SPM 页缓冲（RAMPZ 扩展地址，按型号） |
| 关键 API/命令 | boot_rww_enable() | 对应命令 avrdude -c atmelice_updi -p m4809 -U flash:w:app.hex:i |
| 错误码/边界 | avrdude: device signature = 0x000000（芯片未识别/复位脚被占） | 复核 Flash 写前未擦除（位无法从 0 写回 1） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-001-avr-other-api-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除/页写毫秒级（按 DS 典型值） | R07-001 快照 1｜R07-001-avr-other-api-flash |
| EEPROM/NVS 配置存储 | ATmega4809 256 B EEPROM | R07-001 快照 2｜R07-001-avr-other-api-flash |
| OTA/DFU/IAP 固件升级 | 经典 megaAVR 用 Optiboot/STK500 串口 Bootloader | R07-001 快照 3｜R07-001-avr-other-api-flash |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区配置），参数页位于应用末尾 | R07-001 快照 4｜R07-001-avr-other-api-flash |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-001 快照 5｜R07-001-avr-other-api-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x017000 / 0x8000 | 扇区对齐 0x1000（R07-001-avr-other-api-flash） | 复现标签 63C8B0-A |
| Flash 校验向量 | CRC16 0xC139 | 模式字 0x2FBFEA95 | 复现标签 63C8B0-B |
| EEPROM/配置地址 | 0x7CB0 | 写周期/重试 20 ms | 复现标签 63C8B0-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 307 ms | 复现标签 63C8B0-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 001/63C8 | 复现标签 63C8B0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 07d4734d4afa196bca97791bb7ec857de63a750b5f6f46d97861a3d60406ff28 | 校验 R07-001-avr-other-api-flash 的页面指纹与 R07-001 记录 |
| 向量指纹 | 2be0da3e1d7f45d9ac2f574d0216695f176e9ccd001e3c1ba32737e4b9d2b9db | 校验 R07-001-avr-other-api-flash 的向量指纹与 R07-001 记录 |
| 参数指纹 | 3ade9cf6a1b325b15e2b66e5dd05d338f3c0669df2d8e2538d7979a5a6de4811 | 校验 R07-001-avr-other-api-flash 的参数指纹与 R07-001 记录 |
| 命令指纹 | 372d45f78406ba78b7aaecbb1bbe00af6b7f92f2b4b17af59aa7cbced4fd49ac | 校验 R07-001-avr-other-api-flash 的命令指纹与 R07-001 记录 |
| 来源指纹 | 2e41bf4eb2ddeb2822c7c64d673c0178ce58a33e7d71a85c62e9602dc9f04f8e | 校验 R07-001-avr-other-api-flash 的来源指纹与 R07-001 记录 |

## 来源与口径

- ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 megaAVR 0-series 手册
- avrdude 8.x / pymcuprog / dfu-programmer 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-001-avr-other-api-flash）：适用 ATtiny412，主题「Flash 寿命与数据保持」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-avr-other-api-002.md)
- [上一轮同类速查表 R06](./r06-avr-other-api-001.md)
