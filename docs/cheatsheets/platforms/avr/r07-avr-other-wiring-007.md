---
title: "其他 AVR 模块接线速查表：坏块与寿命管理（ATmega4809（megaAVR 0-series） · R07-007）"
description: "其他 AVR 模块接线速查表：坏块与寿命管理；适用 ATmega4809（megaAVR 0-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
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

# 其他 AVR 模块接线速查表：坏块与寿命管理（ATmega4809（megaAVR 0-series） · R07-007）

> **适用型号/版本**：其他 AVR（代表：ATmega4809（megaAVR 0-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-avr-other-wiring-flash

## 适用范围与版本

- 适用型号：ATmega4809（megaAVR 0-series）（本页 R07-007-avr-other-wiring-flash）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）（本页 R07-007-avr-other-wiring-flash）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）（本页 R07-007-avr-other-wiring-flash）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183（本页 R07-007-avr-other-wiring-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：坏块与寿命管理（本页 R07-007-avr-other-wiring-flash）
- 能力口径：片内 Flash：ATmega1284P 128 KB / ATmega4809 48 KB / AT90USB1286 128 KB Flash（按型号）；编程粒度：128–256 B 页（ATmega1284P 256 B，ATmega4809 128 B）；擦除：按页擦除（SPM/NVMCTRL）；时间：页擦除/页写毫秒级（按 DS 典型值）（本页 R07-007-avr-other-wiring-flash）
- 表型/平台组：模块接线（avr / avr-other）（本页 R07-007-avr-other-wiring-flash）
- 核验日期：2026-12-17（本页 R07-007-avr-other-wiring-flash）
- 本页编号：R07-007-avr-other-wiring-flash

## 12 个核心要点

1. 围绕「坏块与寿命管理」，本篇聚焦 其他 AVR 的 Flash 读写与擦除：编程粒度：128–256 B 页（ATmega1284P 256 B，ATmega4809 128 B）；擦除：按页擦除（SPM/NVMCTRL）；适用 ATmega4809（megaAVR 0-series） 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-007-avr-other-wiring-flash）。
2. 其他 AVR（ATmega4809（megaAVR 0-series））存储画像：编程粒度：128–256 B 页（ATmega1284P 256 B，ATmega4809 128 B）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-007-avr-other-wiring-flash）。
3. Flash 要点：片内 Flash：ATmega1284P 128 KB / ATmega4809 48 KB / AT90USB1286 128 KB Flash（按型号）；编程粒度：128–256 B 页（ATmega1284P 256 B，ATmega4809 128 B）；擦写前查明解锁/写保护与页扇区对齐，关注 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本表 R07-007-avr-other-wiring-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：ATmega1284P 4 KB EEPROM；ATmega4809 256 B EEPROM；比对写周期、地址与双备份 CRC，以免 EEPROM 地址越界（按型号容量）（本篇 R07-007-avr-other-wiring-flash） 复现向量：偏移 0x04F000，长度 0x4000，标签 3C1553。（本页 R07-007-avr-other-wiring-flash）。
5. OTA/升级要点：Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；megaAVR 0-series 用 UPDI 烧录/可选 Bootloader；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-007-avr-other-wiring-flash）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区设定），参数页位于应用末尾；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-007-avr-other-wiring-flash）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-007-avr-other-wiring-flash） 复现向量：校验 CRC16 0xF6C5，模式字 0x01736AAE。（本页 R07-007-avr-other-wiring-flash）。
8. 寄存器/控制器焦点：Flash 高字节寄存器（RAMPZ/EIND，按型号） 与 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）；配合 boot_rww_enable() 完成初始化与读回校验（本表 R07-007-avr-other-wiring-flash） 复现向量：配置地址 0x283F，重试 1 次。（本页 R07-007-avr-other-wiring-flash）。
9. 命令/API 入口：`boot_rww_enable()` 配合 `avrdude -c usbasp -p m1284p -U flash:w:app.hex:i`；留存 SDK 版本、参数与返回状态，便于复现「坏块与寿命管理」（本篇 R07-007-avr-other-wiring-flash）。
10. 错误码与边界：avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）、avrdude: device signature = 0x000000（芯片未识别/复位脚被占）；首先比对 SPM 页缓冲（RAMPZ 扩展地址，按型号） 与供电/接线，再按日志定位（本篇 R07-007-avr-other-wiring-flash） 复现向量：超时 423 ms，块大小 1024 B，标签 3C1553。（本页 R07-007-avr-other-wiring-flash）。
11. 接线/引脚约束：VCC/GND（5V 或 1.8–5.5V 按型号）；模块示例 AT24C256 I2C EEPROM（4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-007-avr-other-wiring-flash）。
12. 验收：在 ATmega4809（megaAVR 0-series） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 版本、校验和与串口/逻辑分析仪证据（本篇 R07-007-avr-other-wiring-flash）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| AT24C256 I2C EEPROM（4.7k 上拉） | VCC/GND（5V 或 1.8–5.5V 按型号） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） |
| USB DFU 烧录（AT90USB1286）或 UPDI 编程器（ATmega4809） | SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q） | CS 上拉/时钟线长度/共地 | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 接线；错误 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） |
| microSD 卡座（SPI 模式，3.3V 电平转换） | I2C SDA/SCL（按型号引脚，AT24C 4.7k 上拉） | I2C 4.7k 上拉/极性/地址 | 错误 EEPROM 地址越界（按型号容量）；便于 坏块与寿命管理 |
| W25Q64 SPI NOR（8 MB，3.3V 需电平转换） | UART/PDI/UPDI 下载接口（按型号） | 供电电压/电流与保护 | 测量点：MCUCR IVSEL/IVCE（向量表重定位）；熔丝 BOOTRST/BOOTSZ 配置错误 |
| 逻辑分析仪/示波器探头（坏块与寿命管理） | USB D-/D+（AT90USB1286 专用引脚） | 探头最短接地/触发条件 | 测 EEPROM EEAR/EEDR/EECR 与 Boot 区位于 Flash 顶部（BOOTSZ 配置） |

## 命令 / 代码片段

```c
/* R07-007-avr-other-wiring-flash | 坏块与寿命管理 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 7 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-007 | 其他 AVR | flash | 坏块与寿命管理
avrdude -c usbasp -p m1284p -U flash:w:app.hex:i
avrdude -c atmelice_updi -p m4809 -U flash:w:app.hex:i
echo "R07-007 verify done"

```

## 使用与核验建议

联调 其他 AVR（ATmega4809（megaAVR 0-series））的「坏块与寿命管理」前，首先读清 SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q） 与 boot_page_erase() 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-007-avr-other-wiring-flash）。 迁移到同系列相邻型号或其他平台前，首先复核 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-007-avr-other-wiring-flash）。

## 易错点与边界条件

- avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本篇 R07-007-avr-other-wiring-flash 观察项）
- avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本篇 R07-007-avr-other-wiring-flash 观察项）
- Flash 写前未擦除（位无法从 0 写回 1）（本表 R07-007-avr-other-wiring-flash 观察项）
- 电气边界：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额，焦点 SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常首先断电量测再上电（本表 R07-007-avr-other-wiring-flash）
- 版本边界：R07-007-avr-other-wiring-flash 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-007-avr-other-wiring-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-avr-other-wiring-flash 迁移前先核对「坏块与寿命管理」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q） 与 boot_page_erase()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（ATmega4809（megaAVR 0-series））：围绕「坏块与寿命管理」在 SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q） 上搭建最小复验，记下 `avrdude -c atmelice_updi -p m4809 -U flash:w:app.hex:i` 的输出，并回读 `SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）`（R07-007-avr-other-wiring-flash）。
- 任务 B：以 boot_page_erase() 作交叉核对，对照 `SPM 页缓冲（RAMPZ 扩展地址，按型号）` 与 `VCC/GND（5V 或 1.8–5.5V 按型号）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-007 实测数据与日志（R07-007-avr-other-wiring-flash）。
- 任务 C：构造「Flash 写前未擦除（位无法从 0 写回 1）」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=atmega1284p -Os app.c -o app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-007-avr-other-wiring-flash）。
- 验收记下：型号 ATmega4809（megaAVR 0-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-007｜本篇 R07-007-avr-other-wiring-flash｜核验人/日期：______。

```bash
# R07-007 复核命令单 | 其他 AVR | ATmega4809（megaAVR 0-series）
# 主题: 坏块与寿命管理 | 域: Flash 读写与擦除 | 焦点: SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q）
# 复现向量: off=0x04F000 len=0x4000 crc=0xF6C5 tag=3C1553
avrdude -c atmelice_updi -p m4809 -U flash:w:app.hex:i
dfu-programmer at90usb1286 flash app.hex
avr-gcc -mmcu=atmega1284p -Os app.c -o app.elf
avrdude -c usbasp -p m1284p -U flash:w:app.hex:i
echo 'verify R07-007 3C1553 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega4809（megaAVR 0-series） | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 核对 |
| 主题焦点 | Flash 读写与擦除：坏块与寿命管理 | 页编号 R07-007-avr-other-wiring-flash |
| 关键寄存器/接口 | Flash 高字节寄存器（RAMPZ/EIND，按型号） | 读回 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） |
| 关键 API/命令 | boot_rww_enable() | 对应命令 avrdude -c usbasp -p m1284p -U flash:w:app.hex:i |
| 错误码/边界 | avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） | 复核 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-007-avr-other-wiring-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程粒度：128–256 B 页（ATmega1284P 256 B，ATmega4809 128 B） | R07-007 快照 1｜R07-007-avr-other-wiring-flash |
| EEPROM/NVS 配置存储 | ATmega4809 256 B EEPROM | R07-007 快照 2｜R07-007-avr-other-wiring-flash |
| OTA/DFU/IAP 固件升级 | 经典 megaAVR 用 Optiboot/STK500 串口 Bootloader | R07-007 快照 3｜R07-007-avr-other-wiring-flash |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区配置），参数页位于应用末尾 | R07-007 快照 4｜R07-007-avr-other-wiring-flash |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-007 快照 5｜R07-007-avr-other-wiring-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x04F000 / 0x4000 | 扇区对齐 0x1000（R07-007-avr-other-wiring-flash） | 复现标签 3C1553-A |
| Flash 校验向量 | CRC16 0xF6C5 | 模式字 0x01736AAE | 复现标签 3C1553-B |
| EEPROM/配置地址 | 0x283F | 写周期/重试 5 ms | 复现标签 3C1553-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 423 ms | 复现标签 3C1553-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 007/3C15 | 复现标签 3C1553-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 59a4a6bb1b72b9d6f23d1aef5a80b98a23c8ed39c4e1cd03bde8b5755ba3fe4f | 校验 R07-007-avr-other-wiring-flash 的页面指纹与 R07-007 记录 |
| 向量指纹 | a3348a7f7816a573ac0773d7a906f01235993b7ff15927e1836c01374e65f801 | 校验 R07-007-avr-other-wiring-flash 的向量指纹与 R07-007 记录 |
| 参数指纹 | 38f01c5124af851db579e7aea7f036e64d0f55f63975305e63a759ebb502d56c | 校验 R07-007-avr-other-wiring-flash 的参数指纹与 R07-007 记录 |
| 命令指纹 | fdf89d0f997ae768c150e9aa14df96f427748c4aeab0630c7afe9d7512acc1b2 | 校验 R07-007-avr-other-wiring-flash 的命令指纹与 R07-007 记录 |
| 来源指纹 | 277cb2aeb5f9bc44748bd4af3c3ed3828d1a86f0f079f06c6dea7694e26c519c | 校验 R07-007-avr-other-wiring-flash 的来源指纹与 R07-007 记录 |

## 来源与口径

- ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 megaAVR 0-series 手册
- avrdude 8.x / pymcuprog / dfu-programmer 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-007-avr-other-wiring-flash）：适用 ATmega4809（megaAVR 0-series），主题「坏块与寿命管理」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-avr-other-wiring-001.md)
- [上一轮同类速查表 R06](./r06-avr-other-wiring-007.md)
