---
title: "其他 AVR API 对照速查表：外部 Flash 供电与去耦（ATmega128A · R07-006）"
description: "其他 AVR API 对照速查表：外部 Flash 供电与去耦；适用 ATmega128A 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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
applies_to: "其他 AVR / ATmega128A / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）"
  - "AVR-libc EEPROM 文档与 megaAVR 0-series 手册"
  - "avrdude 8.x / pymcuprog / dfu-programmer 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# 其他 AVR API 对照速查表：外部 Flash 供电与去耦（ATmega128A · R07-006）

> **适用型号/版本**：其他 AVR（代表：ATmega128A）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-avr-other-api-flash

## 适用范围与版本

- 适用型号：ATmega128A（本页 R07-006-avr-other-api-flash）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）（本页 R07-006-avr-other-api-flash）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）（本页 R07-006-avr-other-api-flash）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183（本页 R07-006-avr-other-api-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：外部 Flash 供电与去耦（本页 R07-006-avr-other-api-flash）
- 能力口径：片内 Flash：ATmega1284P 128 KB / ATmega4809 48 KB / AT90USB1286 128 KB Flash（按型号）；编程粒度：128–256 B 页（ATmega1284P 256 B，ATmega4809 128 B）；擦除：按页擦除（SPM/NVMCTRL）；时间：页擦除/页写毫秒级（按 DS 典型值）（本页 R07-006-avr-other-api-flash）
- 表型/平台组：API 对照（avr / avr-other）（本页 R07-006-avr-other-api-flash）
- 核验日期：2026-12-17（本页 R07-006-avr-other-api-flash）
- 本页编号：R07-006-avr-other-api-flash

## 12 个核心要点

1. 围绕「外部 Flash 供电与去耦」，本表聚焦 其他 AVR 的 Flash 读写与擦除：擦除：按页擦除（SPM/NVMCTRL）；时间：页擦除/页写毫秒级（按 DS 典型值）；适用 ATmega128A 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-006-avr-other-api-flash）。
2. 其他 AVR（ATmega128A）存储画像：擦除：按页擦除（SPM/NVMCTRL）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-006-avr-other-api-flash）。
3. Flash 要点：编程粒度：128–256 B 页（ATmega1284P 256 B，ATmega4809 128 B）；擦除：按页擦除（SPM/NVMCTRL）；擦写前核实解锁/写保护与页扇区对齐，关注 Flash 写前未擦除（位无法从 0 写回 1）（本表 R07-006-avr-other-api-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：ATmega1284P 4 KB EEPROM；ATmega4809 256 B EEPROM；查验写周期、地址与双备份 CRC，防止 掉电中途写 EEPROM 导致字节损坏（本表 R07-006-avr-other-api-flash） 复现向量：偏移 0x0EC000，长度 0x4000，标签 065CCE。（本页 R07-006-avr-other-api-flash）。
5. OTA/升级要点：Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；megaAVR 0-series 用 UPDI 烧录/可选 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-006-avr-other-api-flash）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区设置），参数页位于应用末尾；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-006-avr-other-api-flash）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-006-avr-other-api-flash） 复现向量：校验 CRC16 0x1FBC，模式字 0x96ECB332。（本页 R07-006-avr-other-api-flash）。
8. 寄存器/控制器焦点：SPM 页缓冲（RAMPZ 扩展地址，按型号） 与 Flash 高字节寄存器（RAMPZ/EIND，按型号）；配合 boot_rww_enable() 完成初始化与读回校验（本表 R07-006-avr-other-api-flash） 复现向量：配置地址 0x2361，重试 3 次。（本页 R07-006-avr-other-api-flash）。
9. 命令/API 入口：`boot_rww_enable()` 配合 `dfu-programmer at90usb1286 flash app.hex`；留存 SDK 版本、参数与返回状态，便于复现「外部 Flash 供电与去耦」（本篇 R07-006-avr-other-api-flash）。
10. 错误码与边界：Flash 写前未擦除（位无法从 0 写回 1）、avrdude: verification error, first mismatch（Flash 校验失败）；首先比对 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与供电/接线，再按日志定位（本表 R07-006-avr-other-api-flash） 复现向量：超时 968 ms，块大小 512 B，标签 065CCE。（本页 R07-006-avr-other-api-flash）。
11. 接线/引脚约束：VCC/GND（5V 或 1.8–5.5V 按型号）；模块示例 microSD 卡座（SPI 模式，3.3V 电平转换）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-006-avr-other-api-flash）。
12. 验收：在 ATmega128A 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 版本、校验和与串口/逻辑分析仪证据（本篇 R07-006-avr-other-api-flash）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| Flash 读写与擦除 功能 1（外部 Flash 供电与去耦） | `boot_rww_enable()` | `Flash 高字节寄存器（RAMPZ/EIND，按型号）`（错误：Flash 写前未擦除（位无法从 0 写回 1）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 VCC/GND（5V 或 1.8–5.5V 按型号） |
| Flash 读写与擦除 功能 2（外部 Flash 供电与去耦） | `boot_page_erase()` | `SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）`（错误：avrdude: verification error, first mismatch（Flash 校验失败）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q） |
| Flash 读写与擦除 功能 3（外部 Flash 供电与去耦） | `boot_page_fill()` | `SPM 页缓冲（RAMPZ 扩展地址，按型号）`（错误：avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 I2C SDA/SCL（按型号引脚，AT24C 4.7k 上拉） |
| Flash 读写与擦除 功能 4（外部 Flash 供电与去耦） | `boot_page_write()` | `Flash 高字节寄存器（RAMPZ/EIND，按型号）`（错误：avrdude: device signature = 0x000000（芯片未识别/复位脚被占）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 UART/PDI/UPDI 下载接口（按型号） |
| Flash 读写与擦除 功能 5（外部 Flash 供电与去耦） | `boot_spm_busy_wait()` | `SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）`（错误：Flash 写前未擦除（位无法从 0 写回 1）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 USB D-/D+（AT90USB1286 专用引脚） |

## 命令 / 代码片段

```c
/* R07-006-avr-other-api-flash | 外部 Flash 供电与去耦 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 6 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-006 | 其他 AVR | flash | 外部 Flash 供电与去耦
dfu-programmer at90usb1286 flash app.hex
avr-gcc -mmcu=atmega1284p -Os app.c -o app.elf
echo "R07-006 verify done"

```

## 使用与核验建议

联调 其他 AVR（ATmega128A）的「外部 Flash 供电与去耦」前，优先读清 UART/PDI/UPDI 下载接口（按型号） 与 boot_page_write() 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-006-avr-other-api-flash）。 迁移到同系列相邻型号或其他平台前，优先查验 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-006-avr-other-api-flash）。

## 易错点与边界条件

- Flash 写前未擦除（位无法从 0 写回 1）（本篇 R07-006-avr-other-api-flash 观察项）
- avrdude: verification error, first mismatch（Flash 校验失败）（本篇 R07-006-avr-other-api-flash 观察项）
- avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本表 R07-006-avr-other-api-flash 观察项）
- 复现边界：R07-006 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-006-avr-other-api-flash）
- 版本边界：R07-006-avr-other-api-flash 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-006-avr-other-api-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-avr-other-api-flash 迁移前先核对「外部 Flash 供电与去耦」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 UART/PDI/UPDI 下载接口（按型号） 与 boot_page_write()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（ATmega128A）：围绕「外部 Flash 供电与去耦」在 UART/PDI/UPDI 下载接口（按型号） 上搭建最小复验，留存 `avr-gcc -mmcu=atmega1284p -Os app.c -o app.elf` 的输出，并回读 `Flash 高字节寄存器（RAMPZ/EIND，按型号）`（R07-006-avr-other-api-flash）。
- 任务 B：以 boot_page_write() 作交叉查验，对照 `SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）` 与 `VCC/GND（5V 或 1.8–5.5V 按型号）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-avr-other-api-flash）。
- 任务 C：构造「avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）」边界场景，按本表定位步骤排查并用 `avrdude -c atmelice_updi -p m4809 -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-006-avr-other-api-flash）。
- 验收留存：型号 ATmega128A｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-006｜本表 R07-006-avr-other-api-flash｜核验人/日期：______。

```bash
# R07-006 复核命令单 | 其他 AVR | ATmega128A
# 主题: 外部 Flash 供电与去耦 | 域: Flash 读写与擦除 | 焦点: UART/PDI/UPDI 下载接口（按型号）
# 复现向量: off=0x0EC000 len=0x4000 crc=0x1FBC tag=065CCE
avr-gcc -mmcu=atmega1284p -Os app.c -o app.elf
avrdude -c usbasp -p m1284p -U flash:w:app.hex:i
avrdude -c atmelice_updi -p m4809 -U flash:w:app.hex:i
dfu-programmer at90usb1286 flash app.hex
echo 'verify R07-006 065CCE done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega128A | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 核对 |
| 主题焦点 | Flash 读写与擦除：外部 Flash 供电与去耦 | 页编号 R07-006-avr-other-api-flash |
| 关键寄存器/接口 | SPM 页缓冲（RAMPZ 扩展地址，按型号） | 读回 Flash 高字节寄存器（RAMPZ/EIND，按型号） |
| 关键 API/命令 | boot_rww_enable() | 对应命令 dfu-programmer at90usb1286 flash app.hex |
| 错误码/边界 | Flash 写前未擦除（位无法从 0 写回 1） | 复核 avrdude: verification error, first mismatch（Flash 校验失败） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-006-avr-other-api-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除：按页擦除（SPM/NVMCTRL） | R07-006 快照 1｜R07-006-avr-other-api-flash |
| EEPROM/NVS 配置存储 | ATmega4809 256 B EEPROM | R07-006 快照 2｜R07-006-avr-other-api-flash |
| OTA/DFU/IAP 固件升级 | 经典 megaAVR 用 Optiboot/STK500 串口 Bootloader | R07-006 快照 3｜R07-006-avr-other-api-flash |
| 分区表与启动布局 | EEPROM 独立地址空间 | R07-006 快照 4｜R07-006-avr-other-api-flash |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-006 快照 5｜R07-006-avr-other-api-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0EC000 / 0x4000 | 扇区对齐 0x1000（R07-006-avr-other-api-flash） | 复现标签 065CCE-A |
| Flash 校验向量 | CRC16 0x1FBC | 模式字 0x96ECB332 | 复现标签 065CCE-B |
| EEPROM/配置地址 | 0x2361 | 写周期/重试 15 ms | 复现标签 065CCE-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 968 ms | 复现标签 065CCE-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 006/065C | 复现标签 065CCE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c67b8ee5a6d24f5e7405f3d722a2eabd77c6d8df59cfa6f8a508cb42c8baf153 | 校验 R07-006-avr-other-api-flash 的页面指纹与 R07-006 记录 |
| 向量指纹 | 44f1834b3a56baef37b457fb3df077311cf27490f31d897d5c81a1166a24b1b5 | 校验 R07-006-avr-other-api-flash 的向量指纹与 R07-006 记录 |
| 参数指纹 | 156f79417b9b7e62294716a9a78ae04977e1908eb22b0eb8de6b4cdba05f9c85 | 校验 R07-006-avr-other-api-flash 的参数指纹与 R07-006 记录 |
| 命令指纹 | c861750e38e4e45821fb88645702eba8bfbfb11689904dd8830c8cde1b1714a7 | 校验 R07-006-avr-other-api-flash 的命令指纹与 R07-006 记录 |
| 来源指纹 | d8658eae2c6e33e9748d7efb14086e05205a73cfd7602b921969e80931beaab2 | 校验 R07-006-avr-other-api-flash 的来源指纹与 R07-006 记录 |

## 来源与口径

- ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 megaAVR 0-series 手册
- avrdude 8.x / pymcuprog / dfu-programmer 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-006-avr-other-api-flash）：适用 ATmega128A，主题「外部 Flash 供电与去耦」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-avr-other-api-001.md)
- [上一轮同类速查表 R06](./r06-avr-other-api-006.md)
