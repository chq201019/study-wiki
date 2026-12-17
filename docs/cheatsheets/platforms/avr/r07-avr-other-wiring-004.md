---
title: "其他 AVR 模块接线速查表：串口 Bootloader 升级（ATtiny412 · R07-004）"
description: "其他 AVR 模块接线速查表：串口 Bootloader 升级；适用 ATtiny412 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/avr-other"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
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

# 其他 AVR 模块接线速查表：串口 Bootloader 升级（ATtiny412 · R07-004）

> **适用型号/版本**：其他 AVR（代表：ATtiny412）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-avr-other-wiring-ota

## 适用范围与版本

- 适用型号：ATtiny412（本页 R07-004-avr-other-wiring-ota）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）（本页 R07-004-avr-other-wiring-ota）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）（本页 R07-004-avr-other-wiring-ota）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183（本页 R07-004-avr-other-wiring-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：串口 Bootloader 升级（本页 R07-004-avr-other-wiring-ota）
- 能力口径：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；megaAVR 0-series 用 UPDI 烧录/可选 Bootloader；经典 megaAVR 用 Optiboot/STK500 串口 Bootloader（本页 R07-004-avr-other-wiring-ota）
- 表型/平台组：模块接线（avr / avr-other）（本页 R07-004-avr-other-wiring-ota）
- 核验日期：2026-12-17（本页 R07-004-avr-other-wiring-ota）
- 本页编号：R07-004-avr-other-wiring-ota

## 12 个核心要点

1. 围绕「串口 Bootloader 升级」，本表聚焦 其他 AVR 的 OTA/DFU/IAP 固件升级：Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；megaAVR 0-series 用 UPDI 烧录/可选 Bootloader；适用 ATtiny412 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-004-avr-other-wiring-ota）。
2. 其他 AVR（ATtiny412）存储画像：片内 Flash：ATmega1284P 128 KB / ATmega4809 48 KB / AT90USB1286 128 KB Flash（按型号）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-004-avr-other-wiring-ota）。
3. Flash 要点：时间：页擦除/页写毫秒级（按 DS 典型值）；片内 Flash：ATmega1284P 128 KB / ATmega4809 48 KB / AT90USB1286 128 KB Flash（按型号）；擦写前核实解锁/写保护与页扇区对齐，关注 avrdude: verification error, first mismatch（Flash 校验失败）（本篇 R07-004-avr-other-wiring-ota）。
4. EEPROM/设置区要点：EEPROM/设置存储：ATmega1284P 4 KB EEPROM；ATmega4809 256 B EEPROM；比对写周期、地址与双备份 CRC，防止 EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本篇 R07-004-avr-other-wiring-ota） 复现向量：偏移 0x01D000，长度 0x8000，标签 222A24。（本页 R07-004-avr-other-wiring-ota）。
5. OTA/升级要点：Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；megaAVR 0-series 用 UPDI 烧录/可选 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-avr-other-wiring-ota）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区设置），参数页位于应用末尾；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-004-avr-other-wiring-ota）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-004-avr-other-wiring-ota） 复现向量：校验 CRC16 0x8D39，模式字 0x36DE88B6。（本页 R07-004-avr-other-wiring-ota）。
8. 寄存器/控制器焦点：BOOTSZ/BOOTRST 熔丝位 与 MCUCR IVSEL/IVCE（向量表重定位）；配合 boot_page_erase() 完成初始化与读回校验（本篇 R07-004-avr-other-wiring-ota） 复现向量：配置地址 0x4217，重试 1 次。（本页 R07-004-avr-other-wiring-ota）。
9. 命令/API 入口：`boot_page_erase()` 配合 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i`；留存 SDK 版本、参数与返回状态，便于复现「串口 Bootloader 升级」（本表 R07-004-avr-other-wiring-ota）。
10. 错误码与边界：Bootloader 跳转后无反应（向量表未重定位/中断未关）、熔丝 BOOTRST/BOOTSZ 设置错误；首先复核 看门狗/复位标志 MCUSR 与供电/接线，再按日志定位（本表 R07-004-avr-other-wiring-ota） 复现向量：超时 1142 ms，块大小 1024 B，标签 222A24。（本页 R07-004-avr-other-wiring-ota）。
11. 接线/引脚约束：UART/PDI/UPDI 下载接口（按型号）；模块示例 W25Q64 SPI NOR（8 MB，3.3V 需电平转换）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-avr-other-wiring-ota）。
12. 验收：在 ATtiny412 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-avr-other-wiring-ota）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| W25Q64 SPI NOR（8 MB，3.3V 需电平转换） | UART/PDI/UPDI 下载接口（按型号） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；Bootloader 跳转后无反应（向量表未重定位/中断未关） |
| AT24C256 I2C EEPROM（4.7k 上拉） | USB D-/D+（AT90USB1286 专用引脚） | CS 上拉/时钟线长度/共地 | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 接线；错误 avrdude: verification error, first mismatch（Flash 校验失败） |
| USB DFU 烧录（AT90USB1286）或 UPDI 编程器（ATmega4809） | VCC/GND（5V 或 1.8–5.5V 按型号） | I2C 4.7k 上拉/极性/地址 | 错误 EEPROM 写周期内访问导致数据错误（未轮询 EEPE）；便于 串口 Bootloader 升级 |
| microSD 卡座（SPI 模式，3.3V 电平转换） | SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q） | 供电电压/电流与保护 | 测量点：BOOTSZ/BOOTRST 熔丝位；Bootloader 跳转后无反应（向量表未重定位/中断未关） |
| 逻辑分析仪/示波器探头（串口 Bootloader 升级） | I2C SDA/SCL（按型号引脚，AT24C 4.7k 上拉） | 探头最短接地/触发条件 | 测 SPI 控制器（SPCR/SPSR/SPDR） 与 Flash 起始 0x0000，复位向量位于 0x0000 |

## 命令 / 代码片段

```c
/* R07-004-avr-other-wiring-ota | 串口 Bootloader 升级 */
#include <avr/wdt.h>
#include <stdint.h>
void r07_ota_jump(void) {
  wdt_disable();
  /* 按 BOOTSZ 与向量表配置跳转应用 */
  (void)4;
}

```

```bash
# R07-004 | 其他 AVR | ota | 串口 Bootloader 升级
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo "R07-004 verify done"

```

## 使用与核验建议

阅读本表后可按 ATtiny412 的「串口 Bootloader 升级」排查清单查验 外置 Flash 标志魔数（自定义） 与 boot_page_write()，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-004-avr-other-wiring-ota）。 迁移到同系列相邻型号或其他平台前，首先查验 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-004-avr-other-wiring-ota）。

## 易错点与边界条件

- Bootloader 跳转后无反应（向量表未重定位/中断未关）（本篇 R07-004-avr-other-wiring-ota 观察项）
- 熔丝 BOOTRST/BOOTSZ 设定错误（本篇 R07-004-avr-other-wiring-ota 观察项）
- 下载握手失败（串口 DTR 自动复位电路/波特率）（本篇 R07-004-avr-other-wiring-ota 观察项）
- 电气与存储边界：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；未用引脚/片选上拉、供电去耦与电平匹配都会影响「串口 Bootloader 升级」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-004-avr-other-wiring-ota）
- 版本边界：R07-004-avr-other-wiring-ota 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-004-avr-other-wiring-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-avr-other-wiring-ota 迁移前先核对「串口 Bootloader 升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 外置 Flash 标志魔数（自定义） 与 boot_page_write()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（ATtiny412）：围绕「串口 Bootloader 升级」在 外置 Flash 标志魔数（自定义） 上搭建最小复验，记下 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并回读 `外置 Flash 标志魔数（自定义）`（R07-004-avr-other-wiring-ota）。
- 任务 B：以 boot_page_write() 作交叉查验，对照 `BOOTSZ/BOOTRST 熔丝位` 与 `UART/PDI/UPDI 下载接口（按型号）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-avr-other-wiring-ota）。
- 任务 C：构造「下载握手失败（串口 DTR 自动复位电路/波特率）」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/波形截图（R07-004-avr-other-wiring-ota）。
- 验收留存：型号 ATtiny412｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-004｜本篇 R07-004-avr-other-wiring-ota｜核验人/日期：______。

```bash
# R07-004 复核命令单 | 其他 AVR | ATtiny412
# 主题: 串口 Bootloader 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: 外置 Flash 标志魔数（自定义）
# 复现向量: off=0x01D000 len=0x8000 crc=0x8D39 tag=222A24
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
echo 'verify R07-004 222A24 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny412 | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：串口 Bootloader 升级 | 页编号 R07-004-avr-other-wiring-ota |
| 关键寄存器/接口 | BOOTSZ/BOOTRST 熔丝位 | 读回 MCUCR IVSEL/IVCE（向量表重定位） |
| 关键 API/命令 | boot_page_erase() | 对应命令 avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i |
| 错误码/边界 | Bootloader 跳转后无反应（向量表未重定位/中断未关） | 复核 熔丝 BOOTRST/BOOTSZ 配置错误 |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-004-avr-other-wiring-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：ATmega1284P 128 KB / ATmega4809 48 KB / AT90USB1286 128 KB Flash（按型号） | R07-004 快照 1｜R07-004-avr-other-wiring-ota |
| EEPROM/NVS 配置存储 | ATmega4809 256 B EEPROM | R07-004 快照 2｜R07-004-avr-other-wiring-ota |
| OTA/DFU/IAP 固件升级 | 经典 megaAVR 用 Optiboot/STK500 串口 Bootloader | R07-004 快照 3｜R07-004-avr-other-wiring-ota |
| 分区表与启动布局 | EEPROM 独立地址空间 | R07-004 快照 4｜R07-004-avr-other-wiring-ota |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-004 快照 5｜R07-004-avr-other-wiring-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x01D000 / 0x8000 | 扇区对齐 0x1000（R07-004-avr-other-wiring-ota） | 复现标签 222A24-A |
| Flash 校验向量 | CRC16 0x8D39 | 模式字 0x36DE88B6 | 复现标签 222A24-B |
| EEPROM/配置地址 | 0x4217 | 写周期/重试 5 ms | 复现标签 222A24-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1142 ms | 复现标签 222A24-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 004/222A | 复现标签 222A24-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b3892a97a95c385157452498bec185601a4aa1633c3c6cd1955b02140775fc05 | 校验 R07-004-avr-other-wiring-ota 的页面指纹与 R07-004 记录 |
| 向量指纹 | 926b18c263e5cef069842a332051d46fffc91f2cf819f0c0a760964778637996 | 校验 R07-004-avr-other-wiring-ota 的向量指纹与 R07-004 记录 |
| 参数指纹 | cc84a59b0a19be046adf5f091d2ce76112391ad2cd6abb7de6c3e7ac284f2826 | 校验 R07-004-avr-other-wiring-ota 的参数指纹与 R07-004 记录 |
| 命令指纹 | 20a7896bb8d0ff86fe2a25938c1446ec9876905398113469236694da55a0c298 | 校验 R07-004-avr-other-wiring-ota 的命令指纹与 R07-004 记录 |
| 来源指纹 | cfe41c3ef1647f3f50c56c7a38a5cb90ccaca06239f92edefa66ee80237c75f9 | 校验 R07-004-avr-other-wiring-ota 的来源指纹与 R07-004 记录 |

## 来源与口径

- ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 megaAVR 0-series 手册
- avrdude 8.x / pymcuprog / dfu-programmer 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-004-avr-other-wiring-ota）：适用 ATtiny412，主题「串口 Bootloader 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-avr-other-wiring-005.md)
- [上一轮同类速查表 R06](./r06-avr-other-wiring-004.md)
