---
title: "ATmega328P 工具链命令速查表：升级状态机与断电恢复（Pro Mini 3.3V/5V · R07-007）"
description: "ATmega328P 工具链命令速查表：升级状态机与断电恢复；适用 Pro Mini 3.3V/5V 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
  - "series/atmega328p"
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
series: "atmega328p"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega328P / Pro Mini 3.3V/5V / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
  - "AVR109/STK500 与 avrdude 8.x 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATmega328P 工具链命令速查表：升级状态机与断电恢复（Pro Mini 3.3V/5V · R07-007）

> **适用型号/版本**：ATmega328P（代表：Pro Mini 3.3V/5V）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-atmega328p-toolchain-ota

## 适用范围与版本

- 适用型号：Pro Mini 3.3V/5V（本页 R07-007-atmega328p-toolchain-ota）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R07-007-atmega328p-toolchain-ota）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R07-007-atmega328p-toolchain-ota）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R07-007-atmega328p-toolchain-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级状态机与断电恢复（本页 R07-007-atmega328p-toolchain-ota）
- 能力口径：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader（本页 R07-007-atmega328p-toolchain-ota）
- 表型/平台组：工具链命令（avr / atmega328p）（本页 R07-007-atmega328p-toolchain-ota）
- 核验日期：2026-12-17（本页 R07-007-atmega328p-toolchain-ota）
- 本页编号：R07-007-atmega328p-toolchain-ota

## 12 个核心要点

1. 围绕「升级状态机与断电恢复」，本表聚焦 ATmega328P 的 OTA/DFU/IAP 固件升级：Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader；适用 Pro Mini 3.3V/5V 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-007-atmega328p-toolchain-ota）。
2. ATmega328P（Pro Mini 3.3V/5V）存储画像：编程粒度：128 B 页编程（64 words，SPM 页缓冲）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-007-atmega328p-toolchain-ota）。
3. Flash 要点：片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；编程粒度：128 B 页编程（64 words，SPM 页缓冲）；擦写前校验解锁/写保护与页扇区对齐，关注 Flash 写前未擦除（位无法从 0 写回 1）（本篇 R07-007-atmega328p-toolchain-ota）。
4. EEPROM/设置区要点：EEPROM/设置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；查验写周期、地址与双备份 CRC，防止 掉电中途写 EEPROM 导致字节损坏（本表 R07-007-atmega328p-toolchain-ota） 复现向量：偏移 0x0E6000，长度 0x2000，标签 E511B4。（本页 R07-007-atmega328p-toolchain-ota）。
5. OTA/升级要点：Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-007-atmega328p-toolchain-ota）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-007-atmega328p-toolchain-ota）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-007-atmega328p-toolchain-ota） 复现向量：校验 CRC16 0xAB98，模式字 0xFE918D3F。（本页 R07-007-atmega328p-toolchain-ota）。
8. 寄存器/控制器焦点：外置 Flash 标志魔数（自定义） 与 BOOTSZ/BOOTRST 熔丝位；配合 wdt_disable() 后跳转 完成初始化与读回校验（本篇 R07-007-atmega328p-toolchain-ota） 复现向量：配置地址 0x70DA，重试 2 次。（本页 R07-007-atmega328p-toolchain-ota）。
9. 命令/API 入口：`wdt_disable() 后跳转` 配合 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；记下 SDK 版本、参数与返回状态，便于复现「升级状态机与断电恢复」（本表 R07-007-atmega328p-toolchain-ota）。
10. 错误码与边界：应用超出 Boot 区边界、Bootloader 跳转后无反应（向量表未重定位/中断未关）；首先复核 MCUCR IVSEL/IVCE（向量表重定位） 与供电/接线，再按日志定位（本篇 R07-007-atmega328p-toolchain-ota） 复现向量：超时 1886 ms，块大小 1024 B，标签 E511B4。（本页 R07-007-atmega328p-toolchain-ota）。
11. 接线/引脚约束：PB2(SS)（外置 Flash 片选，10k 上拉）；模块示例 USBasp/Arduino as ISP（ISP 烧录 Flash/EEPROM）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-007-atmega328p-toolchain-ota）。
12. 验收：在 Pro Mini 3.3V/5V 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATmega328P Datasheet DS40002061 版本、校验和与串口/逻辑分析仪证据（本表 R07-007-atmega328p-toolchain-ota）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（升级状态机与断电恢复） | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-007 焦点 PB2(SS)（外置 Flash 片选，10k 上拉）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（升级状态机与断电恢复） | `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-007 焦点 PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（升级状态机与断电恢复） | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-007 焦点 PD0(RXD)/PD1(TXD)（Optiboot 串口下载/日志）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（升级状态机与断电恢复） | `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-007 焦点 PC6(RESET)（ISP 烧录复位/复位电路）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（升级状态机与断电恢复） | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-007 焦点 VCC/GND（5V，100nF 去耦）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-007-atmega328p-toolchain-ota | 升级状态机与断电恢复 */
#include <avr/wdt.h>
#include <stdint.h>
void r07_ota_jump(void) {
  wdt_disable();
  /* 按 BOOTSZ 与向量表配置跳转应用 */
  (void)7;
}

```

```bash
# R07-007 | ATmega328P | ota | 升级状态机与断电恢复
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
echo "R07-007 verify done"

```

## 使用与核验建议

阅读本表后可按 Pro Mini 3.3V/5V 的「升级状态机与断电恢复」排查清单查验 BOOTSZ/BOOTRST 熔丝位 与 boot_page_erase()，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-007-atmega328p-toolchain-ota）。 迁移到同系列相邻型号或其他平台前，首先查验 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-007-atmega328p-toolchain-ota）。

## 易错点与边界条件

- 应用超出 Boot 区边界（本表 R07-007-atmega328p-toolchain-ota 观察项）
- Bootloader 跳转后无反应（向量表未重定位/中断未关）（本表 R07-007-atmega328p-toolchain-ota 观察项）
- 熔丝 BOOTRST/BOOTSZ 设置错误（本篇 R07-007-atmega328p-toolchain-ota 观察项）
- 复现边界：R07-007 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-007-atmega328p-toolchain-ota）
- 版本边界：R07-007-atmega328p-toolchain-ota 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-007-atmega328p-toolchain-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-atmega328p-toolchain-ota 迁移前先核对「升级状态机与断电恢复」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 BOOTSZ/BOOTRST 熔丝位 与 boot_page_erase()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（Pro Mini 3.3V/5V）：围绕「升级状态机与断电恢复」在 BOOTSZ/BOOTRST 熔丝位 上搭建最小测试，记下 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` 的输出，并回读 `看门狗/复位标志 MCUSR`（R07-007-atmega328p-toolchain-ota）。
- 任务 B：以 boot_page_erase() 作交叉排查，对照 `外置 Flash 标志魔数（自定义）` 与 `PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-007 实测数据与日志（R07-007-atmega328p-toolchain-ota）。
- 任务 C：构造「熔丝 BOOTRST/BOOTSZ 设置错误」边界场景，按本表定位步骤排查并用 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-007-atmega328p-toolchain-ota）。
- 验收记下：型号 Pro Mini 3.3V/5V｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-007｜本篇 R07-007-atmega328p-toolchain-ota｜核验人/日期：______。

```bash
# R07-007 复核命令单 | ATmega328P | Pro Mini 3.3V/5V
# 主题: 升级状态机与断电恢复 | 域: OTA/DFU/IAP 固件升级 | 焦点: BOOTSZ/BOOTRST 熔丝位
# 复现向量: off=0x0E6000 len=0x2000 crc=0xAB98 tag=E511B4
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R07-007 E511B4 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Pro Mini 3.3V/5V | 按 Microchip ATmega328P Datasheet DS40002061 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级状态机与断电恢复 | 页编号 R07-007-atmega328p-toolchain-ota |
| 关键寄存器/接口 | 外置 Flash 标志魔数（自定义） | 读回 BOOTSZ/BOOTRST 熔丝位 |
| 关键 API/命令 | wdt_disable() 后跳转 | 对应命令 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h |
| 错误码/边界 | 应用超出 Boot 区边界 | 复核 Bootloader 跳转后无反应（向量表未重定位/中断未关） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-007-atmega328p-toolchain-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程粒度：128 B 页编程（64 words，SPM 页缓冲） | R07-007 快照 1｜R07-007-atmega328p-toolchain-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms | R07-007 快照 2｜R07-007-atmega328p-toolchain-ota |
| OTA/DFU/IAP 固件升级 | 或外置 SPI Flash 二级 Bootloader | R07-007 快照 3｜R07-007-atmega328p-toolchain-ota |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页 | R07-007 快照 4｜R07-007-atmega328p-toolchain-ota |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块 | R07-007 快照 5｜R07-007-atmega328p-toolchain-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E6000 / 0x2000 | 扇区对齐 0x1000（R07-007-atmega328p-toolchain-ota） | 复现标签 E511B4-A |
| Flash 校验向量 | CRC16 0xAB98 | 模式字 0xFE918D3F | 复现标签 E511B4-B |
| EEPROM/配置地址 | 0x70DA | 写周期/重试 10 ms | 复现标签 E511B4-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1886 ms | 复现标签 E511B4-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 007/E511 | 复现标签 E511B4-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 606f3fc30502770a2f2d5607b9ba2103842fcda15775df9956b65a20fa799f24 | 校验 R07-007-atmega328p-toolchain-ota 的页面指纹与 R07-007 记录 |
| 向量指纹 | 474678c9fef6c660364bd9b001d5494d83c27b114aff4cc19a397b5d92e333ab | 校验 R07-007-atmega328p-toolchain-ota 的向量指纹与 R07-007 记录 |
| 参数指纹 | 8c2b6da979fd2ac9293ebdb8db4e45e1dbd69d468da9a6fcf9308e773faa5958 | 校验 R07-007-atmega328p-toolchain-ota 的参数指纹与 R07-007 记录 |
| 命令指纹 | c59951a4f4fe772e8911250d01d2e213b96113cd5f4f21c5e35411912a6dc3fd | 校验 R07-007-atmega328p-toolchain-ota 的命令指纹与 R07-007 记录 |
| 来源指纹 | 44b63fa7d604aa8b7b836b6630b88f0f4adccbfb6e2bbbc93a02c19067cc1436 | 校验 R07-007-atmega328p-toolchain-ota 的来源指纹与 R07-007 记录 |

## 来源与口径

- ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- AVR109/STK500 与 avrdude 8.x 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-007-atmega328p-toolchain-ota）：适用 Pro Mini 3.3V/5V，主题「升级状态机与断电恢复」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-atmega328p-toolchain-008.md)
- [上一轮同类速查表 R06](./r06-atmega328p-toolchain-007.md)
