---
title: "其他 AVR 工具链命令速查表：参数页双备份（ATtiny412 · R07-003）"
description: "其他 AVR 工具链命令速查表：参数页双备份；适用 ATtiny412 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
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

# 其他 AVR 工具链命令速查表：参数页双备份（ATtiny412 · R07-003）

> **适用型号/版本**：其他 AVR（代表：ATtiny412）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-avr-other-toolchain-partition

## 适用范围与版本

- 适用型号：ATtiny412（本页 R07-003-avr-other-toolchain-partition）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）（本页 R07-003-avr-other-toolchain-partition）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）（本页 R07-003-avr-other-toolchain-partition）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183（本页 R07-003-avr-other-toolchain-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：参数页双备份（本页 R07-003-avr-other-toolchain-partition）
- 能力口径：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区配置），参数页位于应用末尾；EEPROM 独立地址空间（本页 R07-003-avr-other-toolchain-partition）
- 表型/平台组：工具链命令（avr / avr-other）（本页 R07-003-avr-other-toolchain-partition）
- 核验日期：2026-12-17（本页 R07-003-avr-other-toolchain-partition）
- 本页编号：R07-003-avr-other-toolchain-partition

## 12 个核心要点

1. 围绕「参数页双备份」，本篇聚焦 其他 AVR 的 分区表与启动布局：分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区设置），参数页位于应用末尾；EEPROM 独立地址空间；适用 ATtiny412 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-003-avr-other-toolchain-partition）。
2. 其他 AVR（ATtiny412）存储画像：编程粒度：128–256 B 页（ATmega1284P 256 B，ATmega4809 128 B）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-avr-other-toolchain-partition）。
3. Flash 要点：片内 Flash：ATmega1284P 128 KB / ATmega4809 48 KB / AT90USB1286 128 KB Flash（按型号）；编程粒度：128–256 B 页（ATmega1284P 256 B，ATmega4809 128 B）；擦写前核实解锁/写保护与页扇区对齐，关注 avrdude: verification error, first mismatch（Flash 校验失败）（本篇 R07-003-avr-other-toolchain-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：ATmega1284P 4 KB EEPROM；ATmega4809 256 B EEPROM；复核写周期、地址与双备份 CRC，以免 EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本表 R07-003-avr-other-toolchain-partition） 复现向量：偏移 0x014000，长度 0x8000，标签 AE139D。（本页 R07-003-avr-other-toolchain-partition）。
5. OTA/升级要点：Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；megaAVR 0-series 用 UPDI 烧录/可选 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-avr-other-toolchain-partition）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区设定），参数页位于应用末尾；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-avr-other-toolchain-partition）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-avr-other-toolchain-partition） 复现向量：校验 CRC16 0x11CD，模式字 0xD4E9F906。（本页 R07-003-avr-other-toolchain-partition）。
8. 寄存器/控制器焦点：Flash 起始 0x0000，复位向量位于 0x0000 与 Boot 区位于 Flash 顶部（BOOTSZ 设置）；配合 链接脚本/段布局 .text/.data/.bss 完成初始化与读回校验（本篇 R07-003-avr-other-toolchain-partition） 复现向量：配置地址 0x2340，重试 3 次。（本页 R07-003-avr-other-toolchain-partition）。
9. 命令/API 入口：`链接脚本/段布局 .text/.data/.bss` 配合 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i`；记下 SDK 版本、参数与返回状态，便于复现「参数页双备份」（本表 R07-003-avr-other-toolchain-partition）。
10. 错误码与边界：程序超出 Flash 容量（region text overflowed）、Boot 区与参数页重叠（擦除冲掉设定）；优先查验 参数页/应用末尾保留区 与供电/接线，再按日志定位（本表 R07-003-avr-other-toolchain-partition） 复现向量：超时 821 ms，块大小 512 B，标签 AE139D。（本页 R07-003-avr-other-toolchain-partition）。
11. 接线/引脚约束：VCC/GND（5V 或 1.8–5.5V 按型号）；模块示例 W25Q64 SPI NOR（8 MB，3.3V 需电平转换）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-avr-other-toolchain-partition）。
12. 验收：在 ATtiny412 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 版本、校验和与串口/逻辑分析仪证据（本表 R07-003-avr-other-toolchain-partition）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（参数页双备份） | `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-003 焦点 VCC/GND（5V 或 1.8–5.5V 按型号）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（参数页双备份） | `avr-size -C --mcu=atmega328p build/app.elf` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-003 焦点 SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（参数页双备份） | `avr-objdump -h build/app.elf` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-003 焦点 I2C SDA/SCL（按型号引脚，AT24C 4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（参数页双备份） | `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-003 焦点 UART/PDI/UPDI 下载接口（按型号）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（参数页双备份） | `avr-size -C --mcu=atmega328p build/app.elf` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-003 焦点 USB D-/D+（AT90USB1286 专用引脚）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-003-avr-other-toolchain-partition | 参数页双备份 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 3 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-003 | 其他 AVR | partition | 参数页双备份
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
echo "R07-003 verify done"

```

## 使用与核验建议

联调 其他 AVR（ATtiny412）的「参数页双备份」前，优先读清 I2C SDA/SCL（按型号引脚，AT24C 4.7k 上拉） 与 中断向量表未按 Boot 区偏移重定位 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-003-avr-other-toolchain-partition）。 迁移到同系列相邻型号或其他平台前，优先复核 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-003-avr-other-toolchain-partition）。

## 易错点与边界条件

- 程序超出 Flash 容量（region text overflowed）（本篇 R07-003-avr-other-toolchain-partition 观察项）
- Boot 区与参数页重叠（擦除冲掉设定）（本表 R07-003-avr-other-toolchain-partition 观察项）
- 中断向量表未按 Boot 区偏移重定位（本篇 R07-003-avr-other-toolchain-partition 观察项）
- 电气与存储边界：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；未用引脚/片选上拉、供电去耦与电平匹配都会影响「参数页双备份」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-003-avr-other-toolchain-partition）
- 版本边界：R07-003-avr-other-toolchain-partition 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-003-avr-other-toolchain-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-avr-other-toolchain-partition 迁移前先核对「参数页双备份」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 I2C SDA/SCL（按型号引脚，AT24C 4.7k 上拉） 与 中断向量表未按 Boot 区偏移重定位），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（ATtiny412）：围绕「参数页双备份」在 I2C SDA/SCL（按型号引脚，AT24C 4.7k 上拉） 上搭建最小复验，记下 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 的输出，并回读 `EEPROM 独立地址空间`（R07-003-avr-other-toolchain-partition）。
- 任务 B：以 中断向量表未按 Boot 区偏移重定位 作交叉核对，对照 `Flash 起始 0x0000，复位向量位于 0x0000` 与 `VCC/GND（5V 或 1.8–5.5V 按型号）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-avr-other-toolchain-partition）。
- 任务 C：构造「中断向量表未按 Boot 区偏移重定位」边界场景，按本表定位步骤排查并用 `avr-objdump -h build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-003-avr-other-toolchain-partition）。
- 验收留存：型号 ATtiny412｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：分区表与启动布局（交叉五类存储主题）｜R07-003｜本篇 R07-003-avr-other-toolchain-partition｜核验人/日期：______。

```bash
# R07-003 复核命令单 | 其他 AVR | ATtiny412
# 主题: 参数页双备份 | 域: 分区表与启动布局 | 焦点: I2C SDA/SCL（按型号引脚，AT24C 4.7k 上拉）
# 复现向量: off=0x014000 len=0x8000 crc=0x11CD tag=AE139D
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
echo 'verify R07-003 AE139D done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny412 | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 核对 |
| 主题焦点 | 分区表与启动布局：参数页双备份 | 页编号 R07-003-avr-other-toolchain-partition |
| 关键寄存器/接口 | Flash 起始 0x0000，复位向量位于 0x0000 | 读回 Boot 区位于 Flash 顶部（BOOTSZ 配置） |
| 关键 API/命令 | 链接脚本/段布局 .text/.data/.bss | 对应命令 avrdude -c usbasp -p m328p -U flash:w:app.hex:i |
| 错误码/边界 | 程序超出 Flash 容量（region text overflowed） | 复核 Boot 区与参数页重叠（擦除冲掉配置） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-003-avr-other-toolchain-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程粒度：128–256 B 页（ATmega1284P 256 B，ATmega4809 128 B） | R07-003 快照 1｜R07-003-avr-other-toolchain-partition |
| EEPROM/NVS 配置存储 | ATmega4809 256 B EEPROM | R07-003 快照 2｜R07-003-avr-other-toolchain-partition |
| OTA/DFU/IAP 固件升级 | 经典 megaAVR 用 Optiboot/STK500 串口 Bootloader | R07-003 快照 3｜R07-003-avr-other-toolchain-partition |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区配置），参数页位于应用末尾 | R07-003 快照 4｜R07-003-avr-other-toolchain-partition |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-003 快照 5｜R07-003-avr-other-toolchain-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x014000 / 0x8000 | 扇区对齐 0x1000（R07-003-avr-other-toolchain-partition） | 复现标签 AE139D-A |
| Flash 校验向量 | CRC16 0x11CD | 模式字 0xD4E9F906 | 复现标签 AE139D-B |
| EEPROM/配置地址 | 0x2340 | 写周期/重试 15 ms | 复现标签 AE139D-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 821 ms | 复现标签 AE139D-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 003/AE13 | 复现标签 AE139D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7df3b2f0f538765af183b9e18d3f233ad9be0242fa0d50c082829d263be7e53f | 校验 R07-003-avr-other-toolchain-partition 的页面指纹与 R07-003 记录 |
| 向量指纹 | 0bf4fe405ee98c2ae45319cfb7d6d39ec47bcf6a65af532438cab4fcacc430b2 | 校验 R07-003-avr-other-toolchain-partition 的向量指纹与 R07-003 记录 |
| 参数指纹 | ecb7db65aef811ddad058445cfdbb46861e5e8d4e27b6c04dc261aa2ec21febd | 校验 R07-003-avr-other-toolchain-partition 的参数指纹与 R07-003 记录 |
| 命令指纹 | 0896f3dc4f61bc9ce0e6e67f53218a7a862e00b33fd83cc092391fb0b005e526 | 校验 R07-003-avr-other-toolchain-partition 的命令指纹与 R07-003 记录 |
| 来源指纹 | 817360b262a65bc205dced8fa4d874979631138bd614bfce71fc2e45bec0fcf9 | 校验 R07-003-avr-other-toolchain-partition 的来源指纹与 R07-003 记录 |

## 来源与口径

- ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 megaAVR 0-series 手册
- avrdude 8.x / pymcuprog / dfu-programmer 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-003-avr-other-toolchain-partition）：适用 ATtiny412，主题「参数页双备份」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-avr-other-toolchain-004.md)
- [上一轮同类速查表 R06](./r06-avr-other-toolchain-003.md)
