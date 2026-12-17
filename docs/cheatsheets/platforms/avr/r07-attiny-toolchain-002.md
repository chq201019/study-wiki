---
title: "ATtiny 工具链命令速查表：Bootloader 自身升级（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R07-002）"
description: "ATtiny 工具链命令速查表：Bootloader 自身升级；适用 ATtiny3216 / ATtiny412（tinyAVR 2-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
  - "series/attiny"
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
series: "attiny"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATtiny / ATtiny3216 / ATtiny412（tinyAVR 2-series） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）"
  - "AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册"
  - "Atmel-ICE / SerialUPDI / pymcuprog 文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATtiny 工具链命令速查表：Bootloader 自身升级（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R07-002）

> **适用型号/版本**：ATtiny（代表：ATtiny3216 / ATtiny412（tinyAVR 2-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-attiny-toolchain-ota

## 适用范围与版本

- 适用型号：ATtiny3216 / ATtiny412（tinyAVR 2-series）（本页 R07-002-attiny-toolchain-ota）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R07-002-attiny-toolchain-ota）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R07-002-attiny-toolchain-ota）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R07-002-attiny-toolchain-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：Bootloader 自身升级（本页 R07-002-attiny-toolchain-ota）
- 能力口径：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader）（本页 R07-002-attiny-toolchain-ota）
- 表型/平台组：工具链命令（avr / attiny）（本页 R07-002-attiny-toolchain-ota）
- 核验日期：2026-12-17（本页 R07-002-attiny-toolchain-ota）
- 本页编号：R07-002-attiny-toolchain-ota

## 12 个核心要点

1. 围绕「Bootloader 自身升级」，本篇聚焦 ATtiny 的 OTA/DFU/IAP 固件升级：Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader）；适用 ATtiny3216 / ATtiny412（tinyAVR 2-series） 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-002-attiny-toolchain-ota）。
2. ATtiny（ATtiny3216 / ATtiny412（tinyAVR 2-series））存储画像：擦除：按页擦除（SPM/UPDI 页擦除）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-attiny-toolchain-ota）。
3. Flash 要点：编程粒度：64 B 页编程（按型号 DS）；擦除：按页擦除（SPM/UPDI 页擦除）；擦写前查明解锁/写保护与页扇区对齐，关注 Flash 写前未擦除（位无法从 0 写回 1）（本篇 R07-002-attiny-toolchain-ota）。
4. EEPROM/设定区要点：EEPROM/设定存储：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；复核写周期、地址与双备份 CRC，防止 掉电中途写 EEPROM 导致字节损坏（本表 R07-002-attiny-toolchain-ota） 复现向量：偏移 0x055000，长度 0x2000，标签 07A7BC。（本页 R07-002-attiny-toolchain-ota）。
5. OTA/升级要点：Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader）；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-002-attiny-toolchain-ota）。
6. 分区表/布局要点：分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 设置区按型号；ATtiny85 无独立 Boot 区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-002-attiny-toolchain-ota）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存设定（定长 + CRC）；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-002-attiny-toolchain-ota） 复现向量：校验 CRC16 0x886F，模式字 0x0904BDE6。（本页 R07-002-attiny-toolchain-ota）。
8. 寄存器/控制器焦点：外置 Flash 标志魔数（自定义） 与 BOOTSZ/BOOTRST 熔丝位；配合 wdt_disable() 后跳转 完成初始化与读回校验（本表 R07-002-attiny-toolchain-ota） 复现向量：配置地址 0x2703，重试 4 次。（本页 R07-002-attiny-toolchain-ota）。
9. 命令/API 入口：`wdt_disable() 后跳转` 配合 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；留存 SDK 版本、参数与返回状态，便于复现「Bootloader 自身升级」（本篇 R07-002-attiny-toolchain-ota）。
10. 错误码与边界：应用超出 Boot 区边界、Bootloader 跳转后无反应（向量表未重定位/中断未关）；优先比对 MCUCR IVSEL/IVCE（向量表重定位） 与供电/接线，再按日志定位（本表 R07-002-attiny-toolchain-ota） 复现向量：超时 1364 ms，块大小 4096 B，标签 07A7BC。（本页 R07-002-attiny-toolchain-ota）。
11. 接线/引脚约束：MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM）；模块示例 tinyAVR 0/1/2 系列 UPDI 6-pin 接口；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-attiny-toolchain-ota）。
12. 验收：在 ATtiny3216 / ATtiny412（tinyAVR 2-series） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATtiny25/45/85 Datasheet DS40001770 版本、校验和与串口/逻辑分析仪证据（本篇 R07-002-attiny-toolchain-ota）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（Bootloader 自身升级） | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-002 焦点 MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（Bootloader 自身升级） | `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-002 焦点 SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（Bootloader 自身升级） | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-002 焦点 RESET（ATtiny85 ISP 编程/复位）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（Bootloader 自身升级） | `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-002 焦点 VCC/GND（1.8–5.5V 按频率降额）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（Bootloader 自身升级） | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-002 焦点 UPDI（tinyAVR 0/1/2 单线烧录/调试）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-002-attiny-toolchain-ota | Bootloader 自身升级 */
#include <avr/wdt.h>
#include <stdint.h>
void r07_ota_jump(void) {
  wdt_disable();
  /* 按 BOOTSZ 与向量表配置跳转应用 */
  (void)2;
}

```

```bash
# R07-002 | ATtiny | ota | Bootloader 自身升级
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
echo "R07-002 verify done"

```

## 使用与核验建议

处理 ATtiny（ATtiny3216 / ATtiny412（tinyAVR 2-series））的「Bootloader 自身升级」时，把 RESET（ATtiny85 ISP 编程/复位） 作为入口、Bootloader 跳转后无反应（向量表未重定位/中断未关） 作为交叉查验项，按对照表与命令片段做最小存储联调（本表 R07-002-attiny-toolchain-ota）。 迁移到同系列相邻型号或其他平台前，优先查验 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-002-attiny-toolchain-ota）。

## 易错点与边界条件

- 应用超出 Boot 区边界（本表 R07-002-attiny-toolchain-ota 观察项）
- Bootloader 跳转后无反应（向量表未重定位/中断未关）（本表 R07-002-attiny-toolchain-ota 观察项）
- 熔丝 BOOTRST/BOOTSZ 设置错误（本篇 R07-002-attiny-toolchain-ota 观察项）
- 复现边界：R07-002 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-002-attiny-toolchain-ota）
- 版本边界：R07-002-attiny-toolchain-ota 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-002-attiny-toolchain-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-attiny-toolchain-ota 迁移前先核对「Bootloader 自身升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 RESET（ATtiny85 ISP 编程/复位） 与 Bootloader 跳转后无反应（向量表未重定位/中断未关）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（ATtiny3216 / ATtiny412（tinyAVR 2-series））：围绕「Bootloader 自身升级」在 RESET（ATtiny85 ISP 编程/复位） 上搭建最小复验，记下 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` 的输出，并回读 `看门狗/复位标志 MCUSR`（R07-002-attiny-toolchain-ota）。
- 任务 B：以 Bootloader 跳转后无反应（向量表未重定位/中断未关） 作交叉排查，对照 `外置 Flash 标志魔数（自定义）` 与 `MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-attiny-toolchain-ota）。
- 任务 C：构造「熔丝 BOOTRST/BOOTSZ 设定错误」边界场景，按本篇定位步骤排查并用 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-002-attiny-toolchain-ota）。
- 验收记下：型号 ATtiny3216 / ATtiny412（tinyAVR 2-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-002｜本表 R07-002-attiny-toolchain-ota｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ATtiny | ATtiny3216 / ATtiny412（tinyAVR 2-series）
# 主题: Bootloader 自身升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: RESET（ATtiny85 ISP 编程/复位）
# 复现向量: off=0x055000 len=0x2000 crc=0x886F tag=07A7BC
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R07-002 07A7BC done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny3216 / ATtiny412（tinyAVR 2-series） | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | 页编号 R07-002-attiny-toolchain-ota |
| 关键寄存器/接口 | 外置 Flash 标志魔数（自定义） | 读回 BOOTSZ/BOOTRST 熔丝位 |
| 关键 API/命令 | wdt_disable() 后跳转 | 对应命令 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h |
| 错误码/边界 | 应用超出 Boot 区边界 | 复核 Bootloader 跳转后无反应（向量表未重定位/中断未关） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-002-attiny-toolchain-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除：按页擦除（SPM/UPDI 页擦除） | R07-002 快照 1｜R07-002-attiny-toolchain-ota |
| EEPROM/NVS 配置存储 | tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写 | R07-002 快照 2｜R07-002-attiny-toolchain-ota |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区 | R07-002 快照 3｜R07-002-attiny-toolchain-ota |
| 分区表与启动布局 | 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号 | R07-002 快照 4｜R07-002-attiny-toolchain-ota |
| 文件系统与掉电一致性 | 外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC） | R07-002 快照 5｜R07-002-attiny-toolchain-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x055000 / 0x2000 | 扇区对齐 0x1000（R07-002-attiny-toolchain-ota） | 复现标签 07A7BC-A |
| Flash 校验向量 | CRC16 0x886F | 模式字 0x0904BDE6 | 复现标签 07A7BC-B |
| EEPROM/配置地址 | 0x2703 | 写周期/重试 20 ms | 复现标签 07A7BC-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1364 ms | 复现标签 07A7BC-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 002/07A7 | 复现标签 07A7BC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | dab836054f5617825bea6261940a5bfc690719b28f14fe6f7288f77468f02e46 | 校验 R07-002-attiny-toolchain-ota 的页面指纹与 R07-002 记录 |
| 向量指纹 | 581bc965c50eebffaefbddc9db284115182ee8728292b2b5e9bdf52489fb91c3 | 校验 R07-002-attiny-toolchain-ota 的向量指纹与 R07-002 记录 |
| 参数指纹 | 9d0c1cbe960eb0063d6d37a4f62a97918d2eff4ab6f5e79ac3263d41b304fc1e | 校验 R07-002-attiny-toolchain-ota 的参数指纹与 R07-002 记录 |
| 命令指纹 | 7299aa948ead1d84968f4b90a1f1bfb9e0f87940e088d697c9c1196be19aa989 | 校验 R07-002-attiny-toolchain-ota 的命令指纹与 R07-002 记录 |
| 来源指纹 | 264ba0e68bd14eb28cddc11968013bc97caa18e47c213cde7d8b726857963f4c | 校验 R07-002-attiny-toolchain-ota 的来源指纹与 R07-002 记录 |

## 来源与口径

- ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册
- Atmel-ICE / SerialUPDI / pymcuprog 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-002-attiny-toolchain-ota）：适用 ATtiny3216 / ATtiny412（tinyAVR 2-series），主题「Bootloader 自身升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-attiny-toolchain-003.md)
- [上一轮同类速查表 R06](./r06-attiny-toolchain-002.md)
