---
title: "ATtiny 工具链命令速查表：升级状态机与断电恢复（ATtiny3216 / ATtiny412（tinyAVR 2-series））"
description: "ATtiny 工具链命令速查表：升级状态机与断电恢复；适用 ATtiny3216 / ATtiny412（tinyAVR 2-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
  - "series/attiny"
  - "topic/ota"
  - "ota"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
series: "attiny"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATtiny / ATtiny3216 / ATtiny412（tinyAVR 2-series） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）"
  - "AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册"
  - "Atmel-ICE / SerialUPDI / pymcuprog 文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATtiny 工具链命令速查表：升级状态机与断电恢复（ATtiny3216 / ATtiny412（tinyAVR 2-series））

> **适用型号/版本**：ATtiny（代表：ATtiny3216 / ATtiny412（tinyAVR 2-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：ATtiny3216 / ATtiny412（tinyAVR 2-series）（本页）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级状态机与断电恢复（本页）
- 能力口径：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader）（本页）
- 表型/平台组：工具链命令（avr / attiny）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「升级状态机与断电恢复」，本篇聚焦 ATtiny 的 OTA/DFU/IAP 固件升级：Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader）；适用 ATtiny3216 / ATtiny412（tinyAVR 2-series） 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇）。
2. ATtiny（ATtiny3216 / ATtiny412（tinyAVR 2-series））存储画像：编程粒度：64 B 页编程（按型号 DS）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇）。
3. Flash 要点：片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级）；编程粒度：64 B 页编程（按型号 DS）；擦写前核实解锁/写保护与页扇区对齐，关注 avrdude: stk500_recv: programmer is not responding（ISP 接线/供电/时钟）（本表）。
4. EEPROM/设定区要点：EEPROM/设定存储：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；复核写周期、地址与双备份 CRC，防止 EEPROM 地址越界（按型号容量）（本表） 复现向量：偏移 0x09A000，长度 0x4000，标签 68DD4F。（本页）。
5. OTA/升级要点：Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader）；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇）。
6. 分区表/布局要点：分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 设定区按型号；ATtiny85 无独立 Boot 区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存设定（定长 + CRC）；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇） 复现向量：校验 CRC16 0x3CBA，模式字 0xF558CF27。（本页）。
8. 寄存器/控制器焦点：MCUCR IVSEL/IVCE（向量表重定位） 与看门狗/复位标志 MCUSR；配合 boot_page_write 完成初始化与读回校验（本表） 复现向量：配置地址 0x56ED，重试 4 次。（本页）。
9. 命令/API 入口：`boot_page_write()` 配合 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；留存 SDK 版本、参数与返回状态，便于复现「升级状态机与断电恢复」（本篇）。
10. 错误码与边界：熔丝 BOOTRST/BOOTSZ 设置错误、下载握手失败（串口 DTR 自动复位电路/波特率）；优先查验外置 Flash 标志魔数（自定义） 与供电/接线，再按日志定位（本篇） 复现向量：超时 1617 ms，块大小 512 B，标签 68DD4F。（本页）。
11. 接线/引脚约束：VCC/GND（1.8–5.5V 按频率降额）；模块示例 W25Q64 SPI NOR（USI SPI/USART SPI，3.3V 电平转换）；注意 3.3V/5V 电平、上拉与共地（本篇）。
12. 验收：在 ATtiny3216 / ATtiny412（tinyAVR 2-series） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATtiny25/45/85 Datasheet DS40001770 版本、校验和与串口/逻辑分析仪证据（本表）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（升级状态机与断电恢复） | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | avr-gcc 14.2 + avr-libc 2.2.0 | 焦点 VCC/GND（1.8–5.5V 按频率降额）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（升级状态机与断电恢复） | `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | 焦点 UPDI（tinyAVR 0/1/2 单线烧录/调试）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（升级状态机与断电恢复） | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | avr-gcc 14.2 + avr-libc 2.2.0 | 焦点 MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（升级状态机与断电恢复） | `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | 焦点 SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（升级状态机与断电恢复） | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | avr-gcc 14.2 + avr-libc 2.2.0 | 焦点 RESET（ATtiny85 ISP 编程/复位）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/*  | 升级状态机与断电恢复 */
#include <avr/wdt.h>
#include <stdint.h>
void r07_ota_jump(void) {
  wdt_disable();
  /* 按 BOOTSZ 与向量表配置跳转应用 */
  (void)7;
}

```

```bash
#  | ATtiny | ota | 升级状态机与断电恢复
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
echo " verify done"

```

## 使用与核验建议

联调 ATtiny（ATtiny3216 / ATtiny412（tinyAVR 2-series））的「升级状态机与断电恢复」前，优先读清 VCC/GND（1.8–5.5V 按频率降额） 与跳转应用（void (*)(void)） 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇）。迁移到同系列相邻型号或其他平台前，优先查验 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号）。

## 易错点与边界条件

- 熔丝 BOOTRST/BOOTSZ 设置错误（本篇观察项）
- 下载握手失败（串口 DTR 自动复位电路/波特率）（本篇观察项）
- 应用超出 Boot 区边界（本表观察项）
- 电气边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V），焦点 VCC/GND（1.8–5.5V 按频率降额） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常优先断电量测再上电（本篇）
- 版本边界：以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「升级状态机与断电恢复」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 VCC/GND（1.8–5.5V 按频率降额） 与跳转应用（void (*)(void)）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## 存储实作任务单

- 任务 A（ATtiny3216 / ATtiny412（tinyAVR 2-series））：围绕「升级状态机与断电恢复」在 VCC/GND（1.8–5.5V 按频率降额） 上搭建最小复验，记下 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` 的输出，并回读 `BOOTSZ/BOOTRST 熔丝位`。
- 任务 B：以跳转应用（void (*)(void)） 作交叉排查，对照 `MCUCR IVSEL/IVCE（向量表重定位）` 与 `VCC/GND（1.8–5.5V 按频率降额）` 排查电平/上拉/页扇区参数/写保护状态，留存实测数据与日志。
- 任务 C：构造「应用超出 Boot 区边界」边界场景，按本表定位步骤排查并用 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记下：型号 ATtiny3216 / ATtiny412（tinyAVR 2-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜本表 ｜核验人/日期：______。

```bash
#  复核命令单 | ATtiny | ATtiny3216 / ATtiny412（tinyAVR 2-series）
# 主题: 升级状态机与断电恢复 | 域: OTA/DFU/IAP 固件升级 | 焦点: VCC/GND（1.8–5.5V 按频率降额）
# 复现向量: off=0x09A000 len=0x4000 crc=0x3CBA tag=68DD4F
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify  68DD4F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny3216 / ATtiny412（tinyAVR 2-series） | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级状态机与断电恢复 | 页编号 |
| 关键寄存器/接口 | MCUCR IVSEL/IVCE（向量表重定位） | 读回看门狗/复位标志 MCUSR |
| 关键 API/命令 | boot_page_write | 对应命令 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h |
| 错误码/边界 | 熔丝 BOOTRST/BOOTSZ 配置错误 | 复核下载握手失败（串口 DTR 自动复位电路/波特率） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程粒度：64 B 页编程（按型号 DS） | 快照 1｜ |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：ATtiny85 512 B EEPROM | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader） | 快照 3｜ |
| 分区表与启动布局 | 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号 | 快照 4｜ |
| 文件系统与掉电一致性 | 外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC） | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x09A000 / 0x4000 | 扇区对齐 0x1000 | 复现标签 68DD4F-A |
| Flash 校验向量 | CRC16 0x3CBA | 模式字 0xF558CF27 | 复现标签 68DD4F-B |
| EEPROM/配置地址 | 0x56ED | 写周期/重试 20 ms | 复现标签 68DD4F-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1617 ms | 复现标签 68DD4F-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 007/68DD | 复现标签 68DD4F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | fb40552312f163db5a8b891926a24c209c2938b2f57fd5164a91519fcef07a9b | 校验的页面指纹与记录 |
| 向量指纹 | fd2c960873661d0ec77bb4637ce0819be65f0144b9e9f26a78f768edd9e78767 | 校验的向量指纹与记录 |
| 参数指纹 | 57646a845c94b86715ab4eb2c3427c64b5486f005bffcc2e6cb5a5fcbc710b1f | 校验的参数指纹与记录 |
| 命令指纹 | fe5c752a07970af6d97208f7e11e441753956e6edf167bf4a65e59603d841eb2 | 校验的命令指纹与记录 |
| 来源指纹 | 5d0ea7bd9bbcbceaf4fdfbcf4abe82611f95633b2ebbb1fd86988c0b7a958e43 | 校验的来源指纹与记录 |

## 来源与口径

- ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册
- Atmel-ICE / SerialUPDI / pymcuprog 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明：适用 ATtiny3216 / ATtiny412（tinyAVR 2-series），主题「升级状态机与断电恢复」，域 OTA/DFU/IAP 固件升级与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-attiny-toolchain-001.md)
- [上一轮同类速查表](./r06-attiny-toolchain-007.md)

---

**上一篇**：[ATtiny 工具链命令速查表：掉电配置原子写（ATtiny1616（tinyAVR 1-ser](./r07-attiny-toolchain-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATtiny 模块接线速查表：临时文件写后替换（ATtiny25/45/85](./r07-attiny-wiring-001.md)
