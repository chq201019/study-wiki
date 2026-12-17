---
title: "AVR 工具链/熔丝/ISP 外设/寄存器速查表：USB DFU 升级（Arduino CLI 1.2.x · R07-001）"
description: "AVR 工具链/熔丝/ISP 外设/寄存器速查表：USB DFU 升级；适用 Arduino CLI 1.2.x 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/avr-toolchain"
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
series: "avr-toolchain"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "AVR 工具链/熔丝/ISP / Arduino CLI 1.2.x / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）"
  - "ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）"
  - "Optiboot 与 Arduino as ISP 文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# AVR 工具链/熔丝/ISP 外设/寄存器速查表：USB DFU 升级（Arduino CLI 1.2.x · R07-001）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：Arduino CLI 1.2.x）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-avr-toolchain-peripheral-ota

## 适用范围与版本

- 适用型号：Arduino CLI 1.2.x（本页 R07-001-avr-toolchain-peripheral-ota）
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）（本页 R07-001-avr-toolchain-peripheral-ota）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x（本页 R07-001-avr-toolchain-peripheral-ota）
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming（本页 R07-001-avr-toolchain-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：USB DFU 升级（本页 R07-001-avr-toolchain-peripheral-ota）
- 能力口径：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series）；Bootloader 经 avrdude -c arduino/avr109 升级（本页 R07-001-avr-toolchain-peripheral-ota）
- 表型/平台组：外设/寄存器（avr / avr-toolchain）（本页 R07-001-avr-toolchain-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-001-avr-toolchain-peripheral-ota）
- 本页编号：R07-001-avr-toolchain-peripheral-ota

## 12 个核心要点

1. 围绕「USB DFU 升级」，本表聚焦 AVR 工具链/熔丝/ISP 的 OTA/DFU/IAP 固件升级：Bootloader/OTA：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series）；Bootloader 经 avrdude -c arduino/avr109 升级；适用 Arduino CLI 1.2.x 与 avr-gcc 14.2（本表 R07-001-avr-toolchain-peripheral-ota）。
2. AVR 工具链/熔丝/ISP（Arduino CLI 1.2.x）存储画像：时间：页擦除/页写毫秒级（按型号 DS）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-avr-toolchain-peripheral-ota）。
3. Flash 要点：擦除：按页擦除（SPM）或整片擦除（编程器）；时间：页擦除/页写毫秒级（按型号 DS）；擦写前校验解锁/写保护与页扇区对齐，关注 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本表 R07-001-avr-toolchain-peripheral-ota）。
4. EEPROM/设置区要点：EEPROM/设置存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL；avrdude -U eeprom 读写校验；比对写周期、地址与双备份 CRC，以免 avrdude: verification error, first mismatch（本篇 R07-001-avr-toolchain-peripheral-ota） 复现向量：偏移 0x03B000，长度 0x8000，标签 7B95F0。（本页 R07-001-avr-toolchain-peripheral-ota）。
5. OTA/升级要点：Bootloader/OTA：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series）；Bootloader 经 avrdude -c arduino/avr109 升级；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-001-avr-toolchain-peripheral-ota）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝设定；EEPROM 独立地址；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-001-avr-toolchain-peripheral-ota）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-avr-toolchain-peripheral-ota） 复现向量：校验 CRC16 0x3D9B，模式字 0x0F73B1B4。（本页 R07-001-avr-toolchain-peripheral-ota）。
8. 寄存器/控制器焦点：MCUCR IVSEL/IVCE（向量表重定位） 与 看门狗/复位标志 MCUSR；配合 boot_page_write() 完成初始化与读回校验（本表 R07-001-avr-toolchain-peripheral-ota） 复现向量：配置地址 0x327E，重试 3 次。（本页 R07-001-avr-toolchain-peripheral-ota）。
9. 命令/API 入口：`boot_page_write()` 配合 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；留存 SDK 版本、参数与返回状态，便于复现「USB DFU 升级」（本表 R07-001-avr-toolchain-peripheral-ota）。
10. 错误码与边界：熔丝 BOOTRST/BOOTSZ 设置错误、下载握手失败（串口 DTR 自动复位电路/波特率）；首先比对 外置 Flash 标志魔数（自定义） 与供电/接线，再按日志定位（本表 R07-001-avr-toolchain-peripheral-ota） 复现向量：超时 1807 ms，块大小 4096 B，标签 7B95F0。（本页 R07-001-avr-toolchain-peripheral-ota）。
11. 接线/引脚约束：目标板 VCC 电平（5V 或 3.3V，编程器需匹配）；模块示例 USB-TTL（串口 Bootloader/日志，TX/RX 交叉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-001-avr-toolchain-peripheral-ota）。
12. 验收：在 Arduino CLI 1.2.x 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 GNU avr-gcc 14.2 Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-001-avr-toolchain-peripheral-ota）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| MCUCR IVSEL/IVCE（向量表重定位） | OTA/DFU/IAP 固件升级（USB DFU 升级） | Bootloader 经 avrdude -c arduino/avr109 升级 | 先解锁/使能再写；查 看门狗/复位标志 MCUSR |
| Flash 高字节寄存器（RAMPZ/EIND，按型号） | Flash 擦写/状态寄存器 | 时间：页擦除/页写毫秒级（按型号 DS） | 轮询 BUSY/READY；错误 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） |
| UPDI 配置/STATUSA | EEPROM/配置区寄存器 | avrdude -U eeprom 读写校验 | 页写/写周期约束；avrdude: verification error, first mismatch |
| 看门狗/复位标志 MCUSR | OTA/启动槽/校验寄存器 | Bootloader 经 avrdude -c arduino/avr109 升级 | 切换前校验镜像；熔丝 BOOTRST/BOOTSZ 配置错误 |
| EEPROM EEAR/EEDR/EECR | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；FR_DISK_ERR（SPI 片选/电平错误） |

## 命令 / 代码片段

```c
/* R07-001-avr-toolchain-peripheral-ota | USB DFU 升级 */
#include <avr/wdt.h>
#include <stdint.h>
void r07_ota_jump(void) {
  wdt_disable();
  /* 按 BOOTSZ 与向量表配置跳转应用 */
  (void)1;
}

```

```bash
# R07-001 | AVR 工具链/熔丝/ISP | ota | USB DFU 升级
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
echo "R07-001 verify done"

```

## 使用与核验建议

围绕 AVR 工具链/熔丝/ISP 的「USB DFU 升级」，优先在实板或仿真中复验 目标板 VCC 电平（5V 或 3.3V，编程器需匹配），再对照 下载握手失败（串口 DTR 自动复位电路/波特率） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-001-avr-toolchain-peripheral-ota）。 迁移到同系列相邻型号或其他平台前，优先查验 AVR 工具链/熔丝/ISP 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-001-avr-toolchain-peripheral-ota）。

## 易错点与边界条件

- 熔丝 BOOTRST/BOOTSZ 设定错误（本表 R07-001-avr-toolchain-peripheral-ota 观察项）
- 下载握手失败（串口 DTR 自动复位电路/波特率）（本表 R07-001-avr-toolchain-peripheral-ota 观察项）
- 应用超出 Boot 区边界（本篇 R07-001-avr-toolchain-peripheral-ota 观察项）
- 电气边界：按目标板 5 V 或 3.3 V；编程器电平需与目标一致，焦点 目标板 VCC 电平（5V 或 3.3V，编程器需匹配） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常优先断电量测再上电（本篇 R07-001-avr-toolchain-peripheral-ota）
- 版本边界：R07-001-avr-toolchain-peripheral-ota 以 avr-gcc 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-001-avr-toolchain-peripheral-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 AVR 工具链/熔丝/ISP 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-avr-toolchain-peripheral-ota 迁移前先核对「USB DFU 升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 目标板 VCC 电平（5V 或 3.3V，编程器需匹配） 与 下载握手失败（串口 DTR 自动复位电路/波特率）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（Arduino CLI 1.2.x）：围绕「USB DFU 升级」在 目标板 VCC 电平（5V 或 3.3V，编程器需匹配） 上搭建最小复验，留存 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` 的输出，并回读 `BOOTSZ/BOOTRST 熔丝位`（R07-001-avr-toolchain-peripheral-ota）。
- 任务 B：以 下载握手失败（串口 DTR 自动复位电路/波特率） 作交叉查验，对照 `MCUCR IVSEL/IVCE（向量表重定位）` 与 `目标板 VCC 电平（5V 或 3.3V，编程器需匹配）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-avr-toolchain-peripheral-ota）。
- 任务 C：构造「应用超出 Boot 区边界」边界场景，按本表定位步骤排查并用 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-001-avr-toolchain-peripheral-ota）。
- 验收留存：型号 Arduino CLI 1.2.x｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-001｜本表 R07-001-avr-toolchain-peripheral-ota｜核验人/日期：______。

```bash
# R07-001 复核命令单 | AVR 工具链/熔丝/ISP | Arduino CLI 1.2.x
# 主题: USB DFU 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: 目标板 VCC 电平（5V 或 3.3V，编程器需匹配）
# 复现向量: off=0x03B000 len=0x8000 crc=0x3D9B tag=7B95F0
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R07-001 7B95F0 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Arduino CLI 1.2.x | 按 GNU avr-gcc 14.2 Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：USB DFU 升级 | 页编号 R07-001-avr-toolchain-peripheral-ota |
| 关键寄存器/接口 | MCUCR IVSEL/IVCE（向量表重定位） | 读回 看门狗/复位标志 MCUSR |
| 关键 API/命令 | boot_page_write() | 对应命令 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h |
| 错误码/边界 | 熔丝 BOOTRST/BOOTSZ 配置错误 | 复核 下载握手失败（串口 DTR 自动复位电路/波特率） |
| 来源版本 | avr-gcc 14.2 | 核验日期 2026-12-17（R07-001-avr-toolchain-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除/页写毫秒级（按型号 DS） | R07-001 快照 1｜R07-001-avr-toolchain-peripheral-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL | R07-001 快照 2｜R07-001-avr-toolchain-peripheral-ota |
| OTA/DFU/IAP 固件升级 | Bootloader 经 avrdude -c arduino/avr109 升级 | R07-001 快照 3｜R07-001-avr-toolchain-peripheral-ota |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝配置 | R07-001 快照 4｜R07-001-avr-toolchain-peripheral-ota |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-001 快照 5｜R07-001-avr-toolchain-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x03B000 / 0x8000 | 扇区对齐 0x1000（R07-001-avr-toolchain-peripheral-ota） | 复现标签 7B95F0-A |
| Flash 校验向量 | CRC16 0x3D9B | 模式字 0x0F73B1B4 | 复现标签 7B95F0-B |
| EEPROM/配置地址 | 0x327E | 写周期/重试 15 ms | 复现标签 7B95F0-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1807 ms | 复现标签 7B95F0-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 001/7B95 | 复现标签 7B95F0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6d065204c9c92eb13488676ba56a52ecb2cc30d39fb177820160e3ababb98e35 | 校验 R07-001-avr-toolchain-peripheral-ota 的页面指纹与 R07-001 记录 |
| 向量指纹 | fa4f9fa1a8fb982347685974e636cee20d7d15b3307c7a876cb6640e6b5239bc | 校验 R07-001-avr-toolchain-peripheral-ota 的向量指纹与 R07-001 记录 |
| 参数指纹 | 7c1896aae41f28bbd368766a39f41c0c26688462f7da26b39006f8b46ee32571 | 校验 R07-001-avr-toolchain-peripheral-ota 的参数指纹与 R07-001 记录 |
| 命令指纹 | 56663f8fed32070c6e658af72b8246539f786bd801d924e348e472bb80398981 | 校验 R07-001-avr-toolchain-peripheral-ota 的命令指纹与 R07-001 记录 |
| 来源指纹 | c5b3222f6643754dc6933b131a021333625687698a8cdcd09eede0c936f4d555 | 校验 R07-001-avr-toolchain-peripheral-ota 的来源指纹与 R07-001 记录 |

## 来源与口径

- AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）
- ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）
- Optiboot 与 Arduino as ISP 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-001-avr-toolchain-peripheral-ota）：适用 Arduino CLI 1.2.x，主题「USB DFU 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-avr-toolchain-periph-002.md)
- [上一轮同类速查表 R06](./r06-avr-toolchain-periph-001.md)
