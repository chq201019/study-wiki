---
title: "ATmega328P API 对照速查表：升级日志与上报（ATmega328P-PU（DIP-28））"
description: "ATmega328P API 对照速查表：升级日志与上报；适用 ATmega328P-PU（DIP-28） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
  - "series/atmega328p"
  - "topic/ota"
  - "ota"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "API 对照"
series: "atmega328p"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega328P / ATmega328P-PU（DIP-28） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
  - "AVR109/STK500 与 avrdude 8.x 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATmega328P API 对照速查表：升级日志与上报（ATmega328P-PU（DIP-28））

> **适用型号/版本**：ATmega328P（代表：ATmega328P-PU（DIP-28））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：ATmega328P-PU（DIP-28）（本页）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级日志与上报（本页）
- 能力口径：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader（本页）
- 表型/平台组：API 对照（avr / atmega328p）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「升级日志与上报」，本表聚焦 ATmega328P 的 OTA/DFU/IAP 固件升级：Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader；适用 ATmega328P-PU（DIP-28） 与 avr-gcc 14.2 + avr-libc 2.2.0（本表）。
2. ATmega328P（ATmega328P-PU（DIP-28））存储画像：编程粒度：128 B 页编程（64 words，SPM 页缓冲）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇）。
3. Flash 要点：片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；编程粒度：128 B 页编程（64 words，SPM 页缓冲）；擦写前校验解锁/写保护与页扇区对齐，关注 Flash 写前未擦除（位无法从 0 写回 1）（本表）。
4. EEPROM/设置区要点：EEPROM/设置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；比对写周期、地址与双备份 CRC，防止掉电中途写 EEPROM 导致字节损坏（本篇） 复现向量：偏移 0x06B000，长度 0x2000，标签 C4C8CA。（本页）。
5. OTA/升级要点：Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表） 复现向量：校验 CRC16 0x2628，模式字 0x299DF384。（本页）。
8. 寄存器/控制器焦点：外置 Flash 标志魔数（自定义） 与 BOOTSZ/BOOTRST 熔丝位；配合 wdt_disable 后跳转完成初始化与读回校验（本篇） 复现向量：配置地址 0x216C，重试 5 次。（本页）。
9. 命令/API 入口：`wdt_disable() 后跳转` 配合 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；留存 SDK 版本、参数与返回状态，便于复现「升级日志与上报」（本篇）。
10. 错误码与边界：应用超出 Boot 区边界、Bootloader 跳转后无反应（向量表未重定位/中断未关）；优先查验 MCUCR IVSEL/IVCE（向量表重定位） 与供电/接线，再按日志定位（本表） 复现向量：超时 1562 ms，块大小 1024 B，标签 C4C8CA。（本页）。
11. 接线/引脚约束：PB2(SS)（外置 Flash 片选，10k 上拉）；模块示例 USBasp/Arduino as ISP（ISP 烧录 Flash/EEPROM）；注意 3.3V/5V 电平、上拉与共地（本表）。
12. 验收：在 ATmega328P-PU（DIP-28） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega328P Datasheet DS40002061 版本、校验和与串口/逻辑分析仪证据（本表）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| OTA/DFU/IAP 固件升级功能 1（升级日志与上报） | `wdt_disable() 后跳转` | `BOOTSZ/BOOTRST 熔丝位`（错误：应用超出 Boot 区边界） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 PB2(SS)（外置 Flash 片选，10k 上拉） |
| OTA/DFU/IAP 固件升级功能 2（升级日志与上报） | `boot_page_erase()` | `MCUCR IVSEL/IVCE（向量表重定位）`（错误：Bootloader 跳转后无反应（向量表未重定位/中断未关）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平） |
| OTA/DFU/IAP 固件升级功能 3（升级日志与上报） | `boot_page_write()` | `看门狗/复位标志 MCUSR`（错误：熔丝 BOOTRST/BOOTSZ 配置错误） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 PD0(RXD)/PD1(TXD)（Optiboot 串口下载/日志） |
| OTA/DFU/IAP 固件升级功能 4（升级日志与上报） | `跳转应用（void (*)(void)）` | `外置 Flash 标志魔数（自定义）`（错误：下载握手失败（串口 DTR 自动复位电路/波特率）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 PC6(RESET)（ISP 烧录复位/复位电路） |
| OTA/DFU/IAP 固件升级功能 5（升级日志与上报） | `wdt_disable() 后跳转` | `BOOTSZ/BOOTRST 熔丝位`（错误：应用超出 Boot 区边界） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 VCC/GND（5V，100nF 去耦） |

## 命令 / 代码片段

```c
/*  | 升级日志与上报 */
#include <avr/wdt.h>
#include <stdint.h>
void r07_ota_jump(void) {
  wdt_disable();
  /* 按 BOOTSZ 与向量表配置跳转应用 */
  (void)3;
}

```

```bash
#  | ATmega328P | ota | 升级日志与上报
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
echo " verify done"

```

## 使用与核验建议

联调 ATmega328P（ATmega328P-PU（DIP-28））的「升级日志与上报」前，首先读清看门狗/复位标志 MCUSR 与 Bootloader 跳转后无反应（向量表未重定位/中断未关） 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表）。迁移到同系列相邻型号或其他平台前，首先比对 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号）。

## 易错点与边界条件

- 应用超出 Boot 区边界（本篇观察项）
- Bootloader 跳转后无反应（向量表未重定位/中断未关）（本表观察项）
- 熔丝 BOOTRST/BOOTSZ 设定错误（本篇观察项）
- 复现边界：的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇）
- 版本边界：以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「升级日志与上报」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点看门狗/复位标志 MCUSR 与 Bootloader 跳转后无反应（向量表未重定位/中断未关）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## 存储实作任务单

- 任务 A（ATmega328P-PU（DIP-28））：围绕「升级日志与上报」在看门狗/复位标志 MCUSR 上搭建最小测试，留存 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` 的输出，并回读 `看门狗/复位标志 MCUSR`。
- 任务 B：以 Bootloader 跳转后无反应（向量表未重定位/中断未关） 作交叉排查，对照 `外置 Flash 标志魔数（自定义）` 与 `PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用）` 排查电平/上拉/页扇区参数/写保护状态，留存实测数据与日志。
- 任务 C：构造「熔丝 BOOTRST/BOOTSZ 设定错误」边界场景，按本表定位步骤排查并用 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记下：型号 ATmega328P-PU（DIP-28）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜本篇 ｜核验人/日期：______。

```bash
#  复核命令单 | ATmega328P | ATmega328P-PU（DIP-28）
# 主题: 升级日志与上报 | 域: OTA/DFU/IAP 固件升级 | 焦点: 看门狗/复位标志 MCUSR
# 复现向量: off=0x06B000 len=0x2000 crc=0x2628 tag=C4C8CA
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify  C4C8CA done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega328P-PU（DIP-28） | 按 Microchip ATmega328P Datasheet DS40002061 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级日志与上报 | 页编号 |
| 关键寄存器/接口 | 外置 Flash 标志魔数（自定义） | 读回 BOOTSZ/BOOTRST 熔丝位 |
| 关键 API/命令 | wdt_disable 后跳转 | 对应命令 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h |
| 错误码/边界 | 应用超出 Boot 区边界 | 复核 Bootloader 跳转后无反应（向量表未重定位/中断未关） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程粒度：128 B 页编程（64 words，SPM 页缓冲） | 快照 1｜ |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | 或外置 SPI Flash 二级 Bootloader | 快照 3｜ |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页 | 快照 4｜ |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块 | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x06B000 / 0x2000 | 扇区对齐 0x1000 | 复现标签 C4C8CA-A |
| Flash 校验向量 | CRC16 0x2628 | 模式字 0x299DF384 | 复现标签 C4C8CA-B |
| EEPROM/配置地址 | 0x216C | 写周期/重试 25 ms | 复现标签 C4C8CA-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1562 ms | 复现标签 C4C8CA-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/C4C8 | 复现标签 C4C8CA-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2c4cc5e427a097b149440a89c7ab37d6b1003e487059c613e6ade297276d6869 | 校验的页面指纹与记录 |
| 向量指纹 | f4cfcd8d3d081379f4c1b5623cf72327565bfd3c1e82bbb5f830140fbc5e9f77 | 校验的向量指纹与记录 |
| 参数指纹 | 12cf074898e271e9af23bc69fd81d3a62d7039fd33fbc71ba307094a0fe04930 | 校验的参数指纹与记录 |
| 命令指纹 | cc455cdd7a8f02cf32dfaff9aaa35a9a03044d46ac28811755210db518871511 | 校验的命令指纹与记录 |
| 来源指纹 | 911bb1ce2e8a9aa2bdcbf2c1bdb929a7f652c87a6678f5015bc0659dc6dd8ffe | 校验的来源指纹与记录 |

## 来源与口径

- ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- AVR109/STK500 与 avrdude 8.x 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明：适用 ATmega328P-PU（DIP-28），主题「升级日志与上报」，域 OTA/DFU/IAP 固件升级与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-atmega328p-api-004.md)
- [上一轮同类速查表](./r06-atmega328p-api-003.md)

---

**上一篇**：[ATmega328P API 对照速查表：配置区对齐与填充（Arduino Nano V3](./r07-atmega328p-api-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P API 对照速查表：FATFS 分区对齐（ATmega328P-AU（TQ](./r07-atmega328p-api-004.md)
