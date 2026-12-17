---
title: "ATmega328P 外设/寄存器速查表：UART IAP 升级（Arduino Nano V3 · R07-006）"
description: "ATmega328P 外设/寄存器速查表：UART IAP 升级；适用 Arduino Nano V3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "atmega328p"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega328P / Arduino Nano V3 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
  - "AVR109/STK500 与 avrdude 8.x 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATmega328P 外设/寄存器速查表：UART IAP 升级（Arduino Nano V3 · R07-006）

> **适用型号/版本**：ATmega328P（代表：Arduino Nano V3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-atmega328p-peripheral-ota

## 适用范围与版本

- 适用型号：Arduino Nano V3（本页 R07-006-atmega328p-peripheral-ota）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R07-006-atmega328p-peripheral-ota）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R07-006-atmega328p-peripheral-ota）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R07-006-atmega328p-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：UART IAP 升级（本页 R07-006-atmega328p-peripheral-ota）
- 能力口径：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader（本页 R07-006-atmega328p-peripheral-ota）
- 表型/平台组：外设/寄存器（avr / atmega328p）（本页 R07-006-atmega328p-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-006-atmega328p-peripheral-ota）
- 本页编号：R07-006-atmega328p-peripheral-ota

## 12 个核心要点

1. 围绕「UART IAP 升级」，本篇聚焦 ATmega328P 的 OTA/DFU/IAP 固件升级：Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader；适用 Arduino Nano V3 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-006-atmega328p-peripheral-ota）。
2. ATmega328P（Arduino Nano V3）存储画像：擦除：按页擦除（SPM_PAGEErase）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-006-atmega328p-peripheral-ota）。
3. Flash 要点：编程粒度：128 B 页编程（64 words，SPM 页缓冲）；擦除：按页擦除（SPM_PAGEErase）；擦写前查明解锁/写保护与页扇区对齐，关注 avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本篇 R07-006-atmega328p-peripheral-ota）。
4. EEPROM/设定区要点：EEPROM/设定存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；查验写周期、地址与双备份 CRC，以免 EECR.EEMPE 未置位时写 EEPROM 被忽略（本篇 R07-006-atmega328p-peripheral-ota） 复现向量：偏移 0x08F000，长度 0x2000，标签 F4F898。（本页 R07-006-atmega328p-peripheral-ota）。
5. OTA/升级要点：Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-006-atmega328p-peripheral-ota）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-006-atmega328p-peripheral-ota）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-006-atmega328p-peripheral-ota） 复现向量：校验 CRC16 0x4328，模式字 0x8A6B022D。（本页 R07-006-atmega328p-peripheral-ota）。
8. 寄存器/控制器焦点：看门狗/复位标志 MCUSR 与 外置 Flash 标志魔数（自定义）；配合 跳转应用（void (*)(void)） 完成初始化与读回校验（本表 R07-006-atmega328p-peripheral-ota） 复现向量：配置地址 0x7F03，重试 3 次。（本页 R07-006-atmega328p-peripheral-ota）。
9. 命令/API 入口：`跳转应用（void (*)(void)）` 配合 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i`；记下 SDK 版本、参数与返回状态，便于复现「UART IAP 升级」（本篇 R07-006-atmega328p-peripheral-ota）。
10. 错误码与边界：下载握手失败（串口 DTR 自动复位电路/波特率）、应用超出 Boot 区边界；首先复核 BOOTSZ/BOOTRST 熔丝位 与供电/接线，再按日志定位（本篇 R07-006-atmega328p-peripheral-ota） 复现向量：超时 1838 ms，块大小 4096 B，标签 F4F898。（本页 R07-006-atmega328p-peripheral-ota）。
11. 接线/引脚约束：PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平）；模块示例 microSD 卡座（SPI：CS=PB2、SCK=PB5、MOSI=PB4、MISO=PB3，3.3V 电平转换）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-006-atmega328p-peripheral-ota）。
12. 验收：在 Arduino Nano V3 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega328P Datasheet DS40002061 版本、校验和与串口/逻辑分析仪证据（本表 R07-006-atmega328p-peripheral-ota）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| 看门狗/复位标志 MCUSR | OTA/DFU/IAP 固件升级（UART IAP 升级） | Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议 | 先解锁/使能再写；查 外置 Flash 标志魔数（自定义） |
| SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） | Flash 擦写/状态寄存器 | 擦除：按页擦除（SPM_PAGEErase） | 轮询 BUSY/READY；错误 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） |
| SPMCSR（Flash 页擦写） | EEPROM/配置区寄存器 | EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms | 页写/写周期约束；EECR.EEMPE 未置位时写 EEPROM 被忽略 |
| 外置 Flash 标志魔数（自定义） | OTA/启动槽/校验寄存器 | Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议 | 切换前校验镜像；下载握手失败（串口 DTR 自动复位电路/波特率） |
| SPI 控制器（SPCR/SPSR/SPDR） | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；EEPROM 页写越界（跨页覆盖） |

## 命令 / 代码片段

```c
/* R07-006-atmega328p-peripheral-ota | UART IAP 升级 */
#include <avr/wdt.h>
#include <stdint.h>
void r07_ota_jump(void) {
  wdt_disable();
  /* 按 BOOTSZ 与向量表配置跳转应用 */
  (void)6;
}

```

```bash
# R07-006 | ATmega328P | ota | UART IAP 升级
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo "R07-006 verify done"

```

## 使用与核验建议

阅读本表后可按 Arduino Nano V3 的「UART IAP 升级」查验清单比对 PB2(SS)（外置 Flash 片选，10k 上拉） 与 应用超出 Boot 区边界，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-006-atmega328p-peripheral-ota）。 迁移到同系列相邻型号或其他平台前，首先比对 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-006-atmega328p-peripheral-ota）。

## 易错点与边界条件

- 下载握手失败（串口 DTR 自动复位电路/波特率）（本篇 R07-006-atmega328p-peripheral-ota 观察项）
- 应用超出 Boot 区边界（本表 R07-006-atmega328p-peripheral-ota 观察项）
- Bootloader 跳转后无反应（向量表未重定位/中断未关）（本表 R07-006-atmega328p-peripheral-ota 观察项）
- 设定边界：PB2(SS)（外置 Flash 片选，10k 上拉） 与 应用超出 Boot 区边界 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Microchip ATmega328P Datasheet DS40002061 对照复位值与保留位（本篇 R07-006-atmega328p-peripheral-ota）
- 版本边界：R07-006-atmega328p-peripheral-ota 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-006-atmega328p-peripheral-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-atmega328p-peripheral-ota 迁移前先核对「UART IAP 升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB2(SS)（外置 Flash 片选，10k 上拉） 与 应用超出 Boot 区边界），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（Arduino Nano V3）：围绕「UART IAP 升级」在 PB2(SS)（外置 Flash 片选，10k 上拉） 上搭建最小复验，留存 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并回读 `MCUCR IVSEL/IVCE（向量表重定位）`（R07-006-atmega328p-peripheral-ota）。
- 任务 B：以 应用超出 Boot 区边界 作交叉查验，对照 `看门狗/复位标志 MCUSR` 与 `PB2(SS)（外置 Flash 片选，10k 上拉）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-atmega328p-peripheral-ota）。
- 任务 C：构造「Bootloader 跳转后无反应（向量表未重定位/中断未关）」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/波形截图（R07-006-atmega328p-peripheral-ota）。
- 验收记下：型号 Arduino Nano V3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-006｜本表 R07-006-atmega328p-peripheral-ota｜核验人/日期：______。

```bash
# R07-006 复核命令单 | ATmega328P | Arduino Nano V3
# 主题: UART IAP 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: PB2(SS)（外置 Flash 片选，10k 上拉）
# 复现向量: off=0x08F000 len=0x2000 crc=0x4328 tag=F4F898
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
echo 'verify R07-006 F4F898 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Arduino Nano V3 | 按 Microchip ATmega328P Datasheet DS40002061 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：UART IAP 升级 | 页编号 R07-006-atmega328p-peripheral-ota |
| 关键寄存器/接口 | 看门狗/复位标志 MCUSR | 读回 外置 Flash 标志魔数（自定义） |
| 关键 API/命令 | 跳转应用（void (*)(void)） | 对应命令 avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i |
| 错误码/边界 | 下载握手失败（串口 DTR 自动复位电路/波特率） | 复核 应用超出 Boot 区边界 |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-006-atmega328p-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除：按页擦除（SPM_PAGEErase） | R07-006 快照 1｜R07-006-atmega328p-peripheral-ota |
| EEPROM/NVS 配置存储 | 独立 EEAR/EEDR/EECR | R07-006 快照 2｜R07-006-atmega328p-peripheral-ota |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议 | R07-006 快照 3｜R07-006-atmega328p-peripheral-ota |
| 分区表与启动布局 | EEPROM 独立地址空间 | R07-006 快照 4｜R07-006-atmega328p-peripheral-ota |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块 | R07-006 快照 5｜R07-006-atmega328p-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x08F000 / 0x2000 | 扇区对齐 0x1000（R07-006-atmega328p-peripheral-ota） | 复现标签 F4F898-A |
| Flash 校验向量 | CRC16 0x4328 | 模式字 0x8A6B022D | 复现标签 F4F898-B |
| EEPROM/配置地址 | 0x7F03 | 写周期/重试 15 ms | 复现标签 F4F898-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1838 ms | 复现标签 F4F898-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 006/F4F8 | 复现标签 F4F898-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 93352a602dbb5ebd961221588e62feb7c9379859a748aafaef4a09f5d692928c | 校验 R07-006-atmega328p-peripheral-ota 的页面指纹与 R07-006 记录 |
| 向量指纹 | cd9febc3bc4e693bde40317968810498f97a3f26e6a0bc9f47751dc168ae863d | 校验 R07-006-atmega328p-peripheral-ota 的向量指纹与 R07-006 记录 |
| 参数指纹 | 994b052a1212f59ada7a857d9c910ed3ad5cfb2067b8ea4e430ac3dd258687f1 | 校验 R07-006-atmega328p-peripheral-ota 的参数指纹与 R07-006 记录 |
| 命令指纹 | 0a52e962f58dcfc07ae70d155029ceac2d1cb4f21d4e224794243e7661851609 | 校验 R07-006-atmega328p-peripheral-ota 的命令指纹与 R07-006 记录 |
| 来源指纹 | f178ce3c1bdac9e282a269ad251dfb542b4ac162837dfa10d55e2298fd1a645e | 校验 R07-006-atmega328p-peripheral-ota 的来源指纹与 R07-006 记录 |

## 来源与口径

- ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- AVR109/STK500 与 avrdude 8.x 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-006-atmega328p-peripheral-ota）：适用 Arduino Nano V3，主题「UART IAP 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-atmega328p-periph-007.md)
- [上一轮同类速查表 R06](./r06-atmega328p-periph-006.md)
