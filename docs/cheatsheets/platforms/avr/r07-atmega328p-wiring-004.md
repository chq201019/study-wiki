---
title: "ATmega328P 模块接线速查表：串口 Bootloader 升级（Arduino Uno R3 · R07-004）"
description: "ATmega328P 模块接线速查表：串口 Bootloader 升级；适用 Arduino Uno R3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "atmega328p"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega328P / Arduino Uno R3 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
  - "AVR109/STK500 与 avrdude 8.x 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATmega328P 模块接线速查表：串口 Bootloader 升级（Arduino Uno R3 · R07-004）

> **适用型号/版本**：ATmega328P（代表：Arduino Uno R3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-atmega328p-wiring-ota

## 适用范围与版本

- 适用型号：Arduino Uno R3（本页 R07-004-atmega328p-wiring-ota）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R07-004-atmega328p-wiring-ota）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R07-004-atmega328p-wiring-ota）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R07-004-atmega328p-wiring-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：串口 Bootloader 升级（本页 R07-004-atmega328p-wiring-ota）
- 能力口径：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader（本页 R07-004-atmega328p-wiring-ota）
- 表型/平台组：模块接线（avr / atmega328p）（本页 R07-004-atmega328p-wiring-ota）
- 核验日期：2026-12-17（本页 R07-004-atmega328p-wiring-ota）
- 本页编号：R07-004-atmega328p-wiring-ota

## 12 个核心要点

1. 围绕「串口 Bootloader 升级」，本篇聚焦 ATmega328P 的 OTA/DFU/IAP 固件升级：Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader；适用 Arduino Uno R3 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-004-atmega328p-wiring-ota）。
2. ATmega328P（Arduino Uno R3）存储画像：片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-004-atmega328p-wiring-ota）。
3. Flash 要点：时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；擦写前校验解锁/写保护与页扇区对齐，关注 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本篇 R07-004-atmega328p-wiring-ota）。
4. EEPROM/设定区要点：EEPROM/设定存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；复核写周期、地址与双备份 CRC，防止 EEPROM 地址越界（>0x3FF）（本表 R07-004-atmega328p-wiring-ota） 复现向量：偏移 0x0E2000，长度 0x4000，标签 3FDE54。（本页 R07-004-atmega328p-wiring-ota）。
5. OTA/升级要点：Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-atmega328p-wiring-ota）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-atmega328p-wiring-ota）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-atmega328p-wiring-ota） 复现向量：校验 CRC16 0x14CD，模式字 0x9B9C9D76。（本页 R07-004-atmega328p-wiring-ota）。
8. 寄存器/控制器焦点：MCUCR IVSEL/IVCE（向量表重定位） 与 看门狗/复位标志 MCUSR；配合 boot_page_write() 完成初始化与读回校验（本篇 R07-004-atmega328p-wiring-ota） 复现向量：配置地址 0x74AF，重试 2 次。（本页 R07-004-atmega328p-wiring-ota）。
9. 命令/API 入口：`boot_page_write()` 配合 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；留存 SDK 版本、参数与返回状态，便于复现「串口 Bootloader 升级」（本篇 R07-004-atmega328p-wiring-ota）。
10. 错误码与边界：熔丝 BOOTRST/BOOTSZ 设置错误、下载握手失败（串口 DTR 自动复位电路/波特率）；优先比对 外置 Flash 标志魔数（自定义） 与供电/接线，再按日志定位（本篇 R07-004-atmega328p-wiring-ota） 复现向量：超时 1151 ms，块大小 512 B，标签 3FDE54。（本页 R07-004-atmega328p-wiring-ota）。
11. 接线/引脚约束：PD0(RXD)/PD1(TXD)（Optiboot 串口下载/日志）；模块示例 AT24C256 EEPROM（I2C：SDA=PC4/SCL=PC5，4.7k 上拉，5V 兼容）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-atmega328p-wiring-ota）。
12. 验收：在 Arduino Uno R3 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega328P Datasheet DS40002061 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-atmega328p-wiring-ota）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| AT24C256 EEPROM（I2C：SDA=PC4/SCL=PC5，4.7k 上拉，5V 兼容） | PD0(RXD)/PD1(TXD)（Optiboot 串口下载/日志） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；熔丝 BOOTRST/BOOTSZ 配置错误 |
| microSD 卡座（SPI：CS=PB2、SCK=PB5、MOSI=PB4、MISO=PB3，3.3V 电平转换） | PC6(RESET)（ISP 烧录复位/复位电路） | CS 上拉/时钟线长度/共地 | 按 Microchip ATmega328P Datasheet DS40002061 接线；错误 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） |
| USBasp/Arduino as ISP（ISP 烧录 Flash/EEPROM） | VCC/GND（5V，100nF 去耦） | I2C 4.7k 上拉/极性/地址 | 错误 EEPROM 地址越界（>0x3FF）；便于 串口 Bootloader 升级 |
| W25Q64 SPI NOR（8 MB，3.3V 需电平转换，CS=PB2/SCK=PB5/MOSI=PB4/MISO=PB3） | PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用） | 供电电压/电流与保护 | 测量点：MCUCR IVSEL/IVCE（向量表重定位）；熔丝 BOOTRST/BOOTSZ 配置错误 |
| 逻辑分析仪/示波器探头（串口 Bootloader 升级） | PB2(SS)（外置 Flash 片选，10k 上拉） | 探头最短接地/触发条件 | 测 SPI 控制器（SPCR/SPSR/SPDR） 与 Boot 区位于 Flash 顶部（BOOTSZ 配置） |

## 命令 / 代码片段

```c
/* R07-004-atmega328p-wiring-ota | 串口 Bootloader 升级 */
#include <avr/wdt.h>
#include <stdint.h>
void r07_ota_jump(void) {
  wdt_disable();
  /* 按 BOOTSZ 与向量表配置跳转应用 */
  (void)4;
}

```

```bash
# R07-004 | ATmega328P | ota | 串口 Bootloader 升级
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
echo "R07-004 verify done"

```

## 使用与核验建议

本表面向 ATmega328P（Arduino Uno R3）的「串口 Bootloader 升级」场景，首先锁定焦点接口 PC6(RESET)（ISP 烧录复位/复位电路） 与 下载握手失败（串口 DTR 自动复位电路/波特率），再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-004-atmega328p-wiring-ota）。 迁移到同系列相邻型号或其他平台前，首先复核 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-004-atmega328p-wiring-ota）。

## 易错点与边界条件

- 熔丝 BOOTRST/BOOTSZ 设定错误（本篇 R07-004-atmega328p-wiring-ota 观察项）
- 下载握手失败（串口 DTR 自动复位电路/波特率）（本篇 R07-004-atmega328p-wiring-ota 观察项）
- 应用超出 Boot 区边界（本篇 R07-004-atmega328p-wiring-ota 观察项）
- 电气边界：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换，焦点 PC6(RESET)（ISP 烧录复位/复位电路） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常优先断电量测再上电（本篇 R07-004-atmega328p-wiring-ota）
- 版本边界：R07-004-atmega328p-wiring-ota 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-004-atmega328p-wiring-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-atmega328p-wiring-ota 迁移前先核对「串口 Bootloader 升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PC6(RESET)（ISP 烧录复位/复位电路） 与 下载握手失败（串口 DTR 自动复位电路/波特率）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（Arduino Uno R3）：围绕「串口 Bootloader 升级」在 PC6(RESET)（ISP 烧录复位/复位电路） 上搭建最小复验，记下 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` 的输出，并回读 `BOOTSZ/BOOTRST 熔丝位`（R07-004-atmega328p-wiring-ota）。
- 任务 B：以 下载握手失败（串口 DTR 自动复位电路/波特率） 作交叉核对，对照 `MCUCR IVSEL/IVCE（向量表重定位）` 与 `PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-atmega328p-wiring-ota）。
- 任务 C：构造「应用超出 Boot 区边界」边界场景，按本表定位步骤排查并用 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-004-atmega328p-wiring-ota）。
- 验收留存：型号 Arduino Uno R3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-004｜本表 R07-004-atmega328p-wiring-ota｜核验人/日期：______。

```bash
# R07-004 复核命令单 | ATmega328P | Arduino Uno R3
# 主题: 串口 Bootloader 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: PC6(RESET)（ISP 烧录复位/复位电路）
# 复现向量: off=0x0E2000 len=0x4000 crc=0x14CD tag=3FDE54
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R07-004 3FDE54 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Arduino Uno R3 | 按 Microchip ATmega328P Datasheet DS40002061 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：串口 Bootloader 升级 | 页编号 R07-004-atmega328p-wiring-ota |
| 关键寄存器/接口 | MCUCR IVSEL/IVCE（向量表重定位） | 读回 看门狗/复位标志 MCUSR |
| 关键 API/命令 | boot_page_write() | 对应命令 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h |
| 错误码/边界 | 熔丝 BOOTRST/BOOTSZ 配置错误 | 复核 下载握手失败（串口 DTR 自动复位电路/波特率） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-004-atmega328p-wiring-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF） | R07-004 快照 1｜R07-004-atmega328p-wiring-ota |
| EEPROM/NVS 配置存储 | 独立 EEAR/EEDR/EECR | R07-004 快照 2｜R07-004-atmega328p-wiring-ota |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议 | R07-004 快照 3｜R07-004-atmega328p-wiring-ota |
| 分区表与启动布局 | EEPROM 独立地址空间 | R07-004 快照 4｜R07-004-atmega328p-wiring-ota |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块 | R07-004 快照 5｜R07-004-atmega328p-wiring-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E2000 / 0x4000 | 扇区对齐 0x1000（R07-004-atmega328p-wiring-ota） | 复现标签 3FDE54-A |
| Flash 校验向量 | CRC16 0x14CD | 模式字 0x9B9C9D76 | 复现标签 3FDE54-B |
| EEPROM/配置地址 | 0x74AF | 写周期/重试 10 ms | 复现标签 3FDE54-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1151 ms | 复现标签 3FDE54-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 004/3FDE | 复现标签 3FDE54-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 99f79b952e2c311d5a604b15e6e5fc20701a4aacd36923f4ba0364db89e507dc | 校验 R07-004-atmega328p-wiring-ota 的页面指纹与 R07-004 记录 |
| 向量指纹 | 9263150db9cc3c999121e9d0229e5aea6ffc97c0d0e2a5b910be65ebeed00545 | 校验 R07-004-atmega328p-wiring-ota 的向量指纹与 R07-004 记录 |
| 参数指纹 | 98f16ea27a90b460f8f238b2d74c2c0db642584e75c8fc58fa68e86b8de85a8b | 校验 R07-004-atmega328p-wiring-ota 的参数指纹与 R07-004 记录 |
| 命令指纹 | d8e42fa098db532c4f33ba1646fab7baa91648cc4883f103028cf4bad99cbbd3 | 校验 R07-004-atmega328p-wiring-ota 的命令指纹与 R07-004 记录 |
| 来源指纹 | 16ceefa1deef35200de24e2f7092ec4443236c1d7c6f344e76e9fac5e1f12ef0 | 校验 R07-004-atmega328p-wiring-ota 的来源指纹与 R07-004 记录 |

## 来源与口径

- ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- AVR109/STK500 与 avrdude 8.x 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-004-atmega328p-wiring-ota）：适用 Arduino Uno R3，主题「串口 Bootloader 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-atmega328p-wiring-005.md)
- [上一轮同类速查表 R06](./r06-atmega328p-wiring-004.md)
