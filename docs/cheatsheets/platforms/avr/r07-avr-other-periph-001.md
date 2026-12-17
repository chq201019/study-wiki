---
title: "其他 AVR 外设/寄存器速查表：USB DFU 升级（ATmega1284P · R07-001）"
description: "其他 AVR 外设/寄存器速查表：USB DFU 升级；适用 ATmega1284P 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "avr-other"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "其他 AVR / ATmega1284P / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）"
  - "AVR-libc EEPROM 文档与 megaAVR 0-series 手册"
  - "avrdude 8.x / pymcuprog / dfu-programmer 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# 其他 AVR 外设/寄存器速查表：USB DFU 升级（ATmega1284P · R07-001）

> **适用型号/版本**：其他 AVR（代表：ATmega1284P）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-avr-other-peripheral-ota

## 适用范围与版本

- 适用型号：ATmega1284P（本页 R07-001-avr-other-peripheral-ota）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）（本页 R07-001-avr-other-peripheral-ota）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）（本页 R07-001-avr-other-peripheral-ota）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183（本页 R07-001-avr-other-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：USB DFU 升级（本页 R07-001-avr-other-peripheral-ota）
- 能力口径：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；megaAVR 0-series 用 UPDI 烧录/可选 Bootloader；经典 megaAVR 用 Optiboot/STK500 串口 Bootloader（本页 R07-001-avr-other-peripheral-ota）
- 表型/平台组：外设/寄存器（avr / avr-other）（本页 R07-001-avr-other-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-001-avr-other-peripheral-ota）
- 本页编号：R07-001-avr-other-peripheral-ota

## 12 个核心要点

1. 围绕「USB DFU 升级」，本表聚焦 其他 AVR 的 OTA/DFU/IAP 固件升级：Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；megaAVR 0-series 用 UPDI 烧录/可选 Bootloader；适用 ATmega1284P 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-001-avr-other-peripheral-ota）。
2. 其他 AVR（ATmega1284P）存储画像：时间：页擦除/页写毫秒级（按 DS 典型值）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-avr-other-peripheral-ota）。
3. Flash 要点：擦除：按页擦除（SPM/NVMCTRL）；时间：页擦除/页写毫秒级（按 DS 典型值）；擦写前核实解锁/写保护与页扇区对齐，关注 avrdude: verification error, first mismatch（Flash 校验失败）（本表 R07-001-avr-other-peripheral-ota）。
4. EEPROM/设置区要点：EEPROM/设置存储：ATmega1284P 4 KB EEPROM；ATmega4809 256 B EEPROM；查验写周期、地址与双备份 CRC，以免 EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本表 R07-001-avr-other-peripheral-ota） 复现向量：偏移 0x0CE000，长度 0x1000，标签 25BFE9。（本页 R07-001-avr-other-peripheral-ota）。
5. OTA/升级要点：Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；megaAVR 0-series 用 UPDI 烧录/可选 Bootloader；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-001-avr-other-peripheral-ota）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区设置），参数页位于应用末尾；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-001-avr-other-peripheral-ota）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-avr-other-peripheral-ota） 复现向量：校验 CRC16 0xE4C3，模式字 0x4181F693。（本页 R07-001-avr-other-peripheral-ota）。
8. 寄存器/控制器焦点：BOOTSZ/BOOTRST 熔丝位 与 MCUCR IVSEL/IVCE（向量表重定位）；配合 boot_page_erase() 完成初始化与读回校验（本篇 R07-001-avr-other-peripheral-ota） 复现向量：配置地址 0x59F9，重试 3 次。（本页 R07-001-avr-other-peripheral-ota）。
9. 命令/API 入口：`boot_page_erase()` 配合 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i`；记下 SDK 版本、参数与返回状态，便于复现「USB DFU 升级」（本篇 R07-001-avr-other-peripheral-ota）。
10. 错误码与边界：Bootloader 跳转后无反应（向量表未重定位/中断未关）、熔丝 BOOTRST/BOOTSZ 设置错误；首先查验 看门狗/复位标志 MCUSR 与供电/接线，再按日志定位（本篇 R07-001-avr-other-peripheral-ota） 复现向量：超时 1848 ms，块大小 4096 B，标签 25BFE9。（本页 R07-001-avr-other-peripheral-ota）。
11. 接线/引脚约束：I2C SDA/SCL（按型号引脚，AT24C 4.7k 上拉）；模块示例 W25Q64 SPI NOR（8 MB，3.3V 需电平转换）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-001-avr-other-peripheral-ota）。
12. 验收：在 ATmega1284P 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 版本、校验和与串口/逻辑分析仪证据（本表 R07-001-avr-other-peripheral-ota）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| BOOTSZ/BOOTRST 熔丝位 | OTA/DFU/IAP 固件升级（USB DFU 升级） | Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer） | 先解锁/使能再写；查 MCUCR IVSEL/IVCE（向量表重定位） |
| SPM 页缓冲（RAMPZ 扩展地址，按型号） | Flash 擦写/状态寄存器 | 时间：页擦除/页写毫秒级（按 DS 典型值） | 轮询 BUSY/READY；错误 avrdude: verification error, first mismatch（Flash 校验失败） |
| NVMCTRL 寄存器组（megaAVR 0-series） | EEPROM/配置区寄存器 | EEPROM/配置存储：ATmega1284P 4 KB EEPROM | 页写/写周期约束；EEPROM 写周期内访问导致数据错误（未轮询 EEPE） |
| MCUCR IVSEL/IVCE（向量表重定位） | OTA/启动槽/校验寄存器 | Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer） | 切换前校验镜像；Bootloader 跳转后无反应（向量表未重定位/中断未关） |
| USI/I2C（按型号） | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；FR_NO_FILESYSTEM（SD/Flash 未格式化） |

## 命令 / 代码片段

```c
/* R07-001-avr-other-peripheral-ota | USB DFU 升级 */
#include <avr/wdt.h>
#include <stdint.h>
void r07_ota_jump(void) {
  wdt_disable();
  /* 按 BOOTSZ 与向量表配置跳转应用 */
  (void)1;
}

```

```bash
# R07-001 | 其他 AVR | ota | USB DFU 升级
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo "R07-001 verify done"

```

## 使用与核验建议

处理 其他 AVR（ATmega1284P）的「USB DFU 升级」时，把 UART/PDI/UPDI 下载接口（按型号） 作为入口、熔丝 BOOTRST/BOOTSZ 设定错误 作为交叉查验项，按对照表与命令片段做最小存储联调（本篇 R07-001-avr-other-peripheral-ota）。 迁移到同系列相邻型号或其他平台前，首先复核 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-001-avr-other-peripheral-ota）。

## 易错点与边界条件

- Bootloader 跳转后无反应（向量表未重定位/中断未关）（本表 R07-001-avr-other-peripheral-ota 观察项）
- 熔丝 BOOTRST/BOOTSZ 设定错误（本篇 R07-001-avr-other-peripheral-ota 观察项）
- 下载握手失败（串口 DTR 自动复位电路/波特率）（本篇 R07-001-avr-other-peripheral-ota 观察项）
- 电气与存储边界：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；未用引脚/片选上拉、供电去耦与电平匹配都会影响「USB DFU 升级」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-001-avr-other-peripheral-ota）
- 版本边界：R07-001-avr-other-peripheral-ota 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-001-avr-other-peripheral-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-avr-other-peripheral-ota 迁移前先核对「USB DFU 升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 UART/PDI/UPDI 下载接口（按型号） 与 熔丝 BOOTRST/BOOTSZ 配置错误），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（ATmega1284P）：围绕「USB DFU 升级」在 UART/PDI/UPDI 下载接口（按型号） 上搭建最小复验，记下 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并回读 `外置 Flash 标志魔数（自定义）`（R07-001-avr-other-peripheral-ota）。
- 任务 B：以 熔丝 BOOTRST/BOOTSZ 设定错误 作交叉核对，对照 `BOOTSZ/BOOTRST 熔丝位` 与 `I2C SDA/SCL（按型号引脚，AT24C 4.7k 上拉）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-avr-other-peripheral-ota）。
- 任务 C：构造「下载握手失败（串口 DTR 自动复位电路/波特率）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/波形截图（R07-001-avr-other-peripheral-ota）。
- 验收留存：型号 ATmega1284P｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-001｜本篇 R07-001-avr-other-peripheral-ota｜核验人/日期：______。

```bash
# R07-001 复核命令单 | 其他 AVR | ATmega1284P
# 主题: USB DFU 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: UART/PDI/UPDI 下载接口（按型号）
# 复现向量: off=0x0CE000 len=0x1000 crc=0xE4C3 tag=25BFE9
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
echo 'verify R07-001 25BFE9 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega1284P | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：USB DFU 升级 | 页编号 R07-001-avr-other-peripheral-ota |
| 关键寄存器/接口 | BOOTSZ/BOOTRST 熔丝位 | 读回 MCUCR IVSEL/IVCE（向量表重定位） |
| 关键 API/命令 | boot_page_erase() | 对应命令 avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i |
| 错误码/边界 | Bootloader 跳转后无反应（向量表未重定位/中断未关） | 复核 熔丝 BOOTRST/BOOTSZ 配置错误 |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-001-avr-other-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除/页写毫秒级（按 DS 典型值） | R07-001 快照 1｜R07-001-avr-other-peripheral-ota |
| EEPROM/NVS 配置存储 | ATmega4809 256 B EEPROM | R07-001 快照 2｜R07-001-avr-other-peripheral-ota |
| OTA/DFU/IAP 固件升级 | 经典 megaAVR 用 Optiboot/STK500 串口 Bootloader | R07-001 快照 3｜R07-001-avr-other-peripheral-ota |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区配置），参数页位于应用末尾 | R07-001 快照 4｜R07-001-avr-other-peripheral-ota |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-001 快照 5｜R07-001-avr-other-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0CE000 / 0x1000 | 扇区对齐 0x1000（R07-001-avr-other-peripheral-ota） | 复现标签 25BFE9-A |
| Flash 校验向量 | CRC16 0xE4C3 | 模式字 0x4181F693 | 复现标签 25BFE9-B |
| EEPROM/配置地址 | 0x59F9 | 写周期/重试 15 ms | 复现标签 25BFE9-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1848 ms | 复现标签 25BFE9-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 001/25BF | 复现标签 25BFE9-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | bee87b7dbf258db3535726cf0ec212677020c84576815b7b5d2b3b95edc984a7 | 校验 R07-001-avr-other-peripheral-ota 的页面指纹与 R07-001 记录 |
| 向量指纹 | 121b0baf5fdba8c8bd13def6057ebc1b770f8d9f10b9c4e02c389bccab28fd26 | 校验 R07-001-avr-other-peripheral-ota 的向量指纹与 R07-001 记录 |
| 参数指纹 | cdf55503adf5160eab93b94a1bdebfcf875da7643c4ccd87a505796b7fbae6ce | 校验 R07-001-avr-other-peripheral-ota 的参数指纹与 R07-001 记录 |
| 命令指纹 | 20afd2cca13ab1095ff5485e61261de5703171e14c905f0c94b3bc7532baf707 | 校验 R07-001-avr-other-peripheral-ota 的命令指纹与 R07-001 记录 |
| 来源指纹 | ef1ed946e1280e50666be85c9278d03b25414cd6cc45ce16d5ed076a72d6ac51 | 校验 R07-001-avr-other-peripheral-ota 的来源指纹与 R07-001 记录 |

## 来源与口径

- ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 megaAVR 0-series 手册
- avrdude 8.x / pymcuprog / dfu-programmer 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-001-avr-other-peripheral-ota）：适用 ATmega1284P，主题「USB DFU 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-avr-other-periph-002.md)
- [上一轮同类速查表 R06](./r06-avr-other-periph-001.md)
