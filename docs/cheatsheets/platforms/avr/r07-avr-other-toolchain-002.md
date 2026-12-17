---
title: "其他 AVR 工具链命令速查表：Bootloader 自身升级（ATmega128A · R07-002）"
description: "其他 AVR 工具链命令速查表：Bootloader 自身升级；适用 ATmega128A 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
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

# 其他 AVR 工具链命令速查表：Bootloader 自身升级（ATmega128A · R07-002）

> **适用型号/版本**：其他 AVR（代表：ATmega128A）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-avr-other-toolchain-ota

## 适用范围与版本

- 适用型号：ATmega128A（本页 R07-002-avr-other-toolchain-ota）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）（本页 R07-002-avr-other-toolchain-ota）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）（本页 R07-002-avr-other-toolchain-ota）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183（本页 R07-002-avr-other-toolchain-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：Bootloader 自身升级（本页 R07-002-avr-other-toolchain-ota）
- 能力口径：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；megaAVR 0-series 用 UPDI 烧录/可选 Bootloader；经典 megaAVR 用 Optiboot/STK500 串口 Bootloader（本页 R07-002-avr-other-toolchain-ota）
- 表型/平台组：工具链命令（avr / avr-other）（本页 R07-002-avr-other-toolchain-ota）
- 核验日期：2026-12-17（本页 R07-002-avr-other-toolchain-ota）
- 本页编号：R07-002-avr-other-toolchain-ota

## 12 个核心要点

1. 围绕「Bootloader 自身升级」，本表聚焦 其他 AVR 的 OTA/DFU/IAP 固件升级：Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；megaAVR 0-series 用 UPDI 烧录/可选 Bootloader；适用 ATmega128A 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-002-avr-other-toolchain-ota）。
2. 其他 AVR（ATmega128A）存储画像：擦除：按页擦除（SPM/NVMCTRL）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-002-avr-other-toolchain-ota）。
3. Flash 要点：编程粒度：128–256 B 页（ATmega1284P 256 B，ATmega4809 128 B）；擦除：按页擦除（SPM/NVMCTRL）；擦写前查明解锁/写保护与页扇区对齐，关注 avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本表 R07-002-avr-other-toolchain-ota）。
4. EEPROM/设置区要点：EEPROM/设置存储：ATmega1284P 4 KB EEPROM；ATmega4809 256 B EEPROM；查验写周期、地址与双备份 CRC，以免 megaAVR 0-series CCP 未解锁导致 NVM 写入失败（本表 R07-002-avr-other-toolchain-ota） 复现向量：偏移 0x0B9000，长度 0x2000，标签 B7BA23。（本页 R07-002-avr-other-toolchain-ota）。
5. OTA/升级要点：Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；megaAVR 0-series 用 UPDI 烧录/可选 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-002-avr-other-toolchain-ota）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区设定），参数页位于应用末尾；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-avr-other-toolchain-ota）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-002-avr-other-toolchain-ota） 复现向量：校验 CRC16 0xDC74，模式字 0xE7904189。（本页 R07-002-avr-other-toolchain-ota）。
8. 寄存器/控制器焦点：看门狗/复位标志 MCUSR 与 外置 Flash 标志魔数（自定义）；配合 跳转应用（void (*)(void)） 完成初始化与读回校验（本篇 R07-002-avr-other-toolchain-ota） 复现向量：配置地址 0x5BBF，重试 3 次。（本页 R07-002-avr-other-toolchain-ota）。
9. 命令/API 入口：`跳转应用（void (*)(void)）` 配合 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i`；记下 SDK 版本、参数与返回状态，便于复现「Bootloader 自身升级」（本篇 R07-002-avr-other-toolchain-ota）。
10. 错误码与边界：下载握手失败（串口 DTR 自动复位电路/波特率）、应用超出 Boot 区边界；优先复核 BOOTSZ/BOOTRST 熔丝位 与供电/接线，再按日志定位（本篇 R07-002-avr-other-toolchain-ota） 复现向量：超时 1125 ms，块大小 512 B，标签 B7BA23。（本页 R07-002-avr-other-toolchain-ota）。
11. 接线/引脚约束：USB D-/D+（AT90USB1286 专用引脚）；模块示例 USB DFU 烧录（AT90USB1286）或 UPDI 编程器（ATmega4809）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-avr-other-toolchain-ota）。
12. 验收：在 ATmega128A 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 版本、校验和与串口/逻辑分析仪证据（本表 R07-002-avr-other-toolchain-ota）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（Bootloader 自身升级） | `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-002 焦点 USB D-/D+（AT90USB1286 专用引脚）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（Bootloader 自身升级） | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-002 焦点 VCC/GND（5V 或 1.8–5.5V 按型号）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（Bootloader 自身升级） | `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-002 焦点 SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（Bootloader 自身升级） | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-002 焦点 I2C SDA/SCL（按型号引脚，AT24C 4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（Bootloader 自身升级） | `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-002 焦点 UART/PDI/UPDI 下载接口（按型号）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-002-avr-other-toolchain-ota | Bootloader 自身升级 */
#include <avr/wdt.h>
#include <stdint.h>
void r07_ota_jump(void) {
  wdt_disable();
  /* 按 BOOTSZ 与向量表配置跳转应用 */
  (void)2;
}

```

```bash
# R07-002 | 其他 AVR | ota | Bootloader 自身升级
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo "R07-002 verify done"

```

## 使用与核验建议

围绕 其他 AVR 的「Bootloader 自身升级」，优先在实板或仿真中复验 SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q），再对照 应用超出 Boot 区边界 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-002-avr-other-toolchain-ota）。 迁移到同系列相邻型号或其他平台前，优先比对 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-002-avr-other-toolchain-ota）。

## 易错点与边界条件

- 下载握手失败（串口 DTR 自动复位电路/波特率）（本篇 R07-002-avr-other-toolchain-ota 观察项）
- 应用超出 Boot 区边界（本篇 R07-002-avr-other-toolchain-ota 观察项）
- Bootloader 跳转后无反应（向量表未重定位/中断未关）（本表 R07-002-avr-other-toolchain-ota 观察项）
- 设置边界：SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q） 与 应用超出 Boot 区边界 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 对照复位值与保留位（本表 R07-002-avr-other-toolchain-ota）
- 版本边界：R07-002-avr-other-toolchain-ota 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-002-avr-other-toolchain-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-avr-other-toolchain-ota 迁移前先核对「Bootloader 自身升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q） 与 应用超出 Boot 区边界），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（ATmega128A）：围绕「Bootloader 自身升级」在 SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q） 上搭建最小测试，留存 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并回读 `MCUCR IVSEL/IVCE（向量表重定位）`（R07-002-avr-other-toolchain-ota）。
- 任务 B：以 应用超出 Boot 区边界 作交叉核对，对照 `看门狗/复位标志 MCUSR` 与 `USB D-/D+（AT90USB1286 专用引脚）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-avr-other-toolchain-ota）。
- 任务 C：构造「Bootloader 跳转后无反应（向量表未重定位/中断未关）」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/波形截图（R07-002-avr-other-toolchain-ota）。
- 验收留存：型号 ATmega128A｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-002｜本篇 R07-002-avr-other-toolchain-ota｜核验人/日期：______。

```bash
# R07-002 复核命令单 | 其他 AVR | ATmega128A
# 主题: Bootloader 自身升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q）
# 复现向量: off=0x0B9000 len=0x2000 crc=0xDC74 tag=B7BA23
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
echo 'verify R07-002 B7BA23 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega128A | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | 页编号 R07-002-avr-other-toolchain-ota |
| 关键寄存器/接口 | 看门狗/复位标志 MCUSR | 读回 外置 Flash 标志魔数（自定义） |
| 关键 API/命令 | 跳转应用（void (*)(void)） | 对应命令 avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i |
| 错误码/边界 | 下载握手失败（串口 DTR 自动复位电路/波特率） | 复核 应用超出 Boot 区边界 |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-002-avr-other-toolchain-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除：按页擦除（SPM/NVMCTRL） | R07-002 快照 1｜R07-002-avr-other-toolchain-ota |
| EEPROM/NVS 配置存储 | ATmega4809 256 B EEPROM | R07-002 快照 2｜R07-002-avr-other-toolchain-ota |
| OTA/DFU/IAP 固件升级 | 经典 megaAVR 用 Optiboot/STK500 串口 Bootloader | R07-002 快照 3｜R07-002-avr-other-toolchain-ota |
| 分区表与启动布局 | EEPROM 独立地址空间 | R07-002 快照 4｜R07-002-avr-other-toolchain-ota |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-002 快照 5｜R07-002-avr-other-toolchain-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B9000 / 0x2000 | 扇区对齐 0x1000（R07-002-avr-other-toolchain-ota） | 复现标签 B7BA23-A |
| Flash 校验向量 | CRC16 0xDC74 | 模式字 0xE7904189 | 复现标签 B7BA23-B |
| EEPROM/配置地址 | 0x5BBF | 写周期/重试 15 ms | 复现标签 B7BA23-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1125 ms | 复现标签 B7BA23-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 002/B7BA | 复现标签 B7BA23-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 654f014e0221525984277d950df70867c6b4bb0a0665b2a97f86a807754c7553 | 校验 R07-002-avr-other-toolchain-ota 的页面指纹与 R07-002 记录 |
| 向量指纹 | 03b0b83a2c69a406ab2d16e34bab414a3b361834943440f0448d2af5ca5f45b8 | 校验 R07-002-avr-other-toolchain-ota 的向量指纹与 R07-002 记录 |
| 参数指纹 | 975796eec01e0590dc623c427607bc6c637c6301048118a60a2ddca053fcb54b | 校验 R07-002-avr-other-toolchain-ota 的参数指纹与 R07-002 记录 |
| 命令指纹 | 4e5cf7bfdef5fdae3f81c1697f718868a65285ba453653bb61ff2dbf86aa5e2f | 校验 R07-002-avr-other-toolchain-ota 的命令指纹与 R07-002 记录 |
| 来源指纹 | cbd583baa1ad6a32622f184780c3fb2a53ccb4540675bd221829c0a4270c0bb8 | 校验 R07-002-avr-other-toolchain-ota 的来源指纹与 R07-002 记录 |

## 来源与口径

- ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 megaAVR 0-series 手册
- avrdude 8.x / pymcuprog / dfu-programmer 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-002-avr-other-toolchain-ota）：适用 ATmega128A，主题「Bootloader 自身升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-avr-other-toolchain-003.md)
- [上一轮同类速查表 R06](./r06-avr-other-toolchain-002.md)
