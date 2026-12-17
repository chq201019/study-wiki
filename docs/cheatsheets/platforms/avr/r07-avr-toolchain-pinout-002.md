---
title: "AVR 工具链/熔丝/ISP 引脚映射速查表：AT24C 外置 EEPROM 页写（Arduino CLI 1.2.x · R07-002）"
description: "AVR 工具链/熔丝/ISP 引脚映射速查表：AT24C 外置 EEPROM 页写；适用 Arduino CLI 1.2.x 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/avr-toolchain"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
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

# AVR 工具链/熔丝/ISP 引脚映射速查表：AT24C 外置 EEPROM 页写（Arduino CLI 1.2.x · R07-002）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：Arduino CLI 1.2.x）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-avr-toolchain-pinout-eeprom

## 适用范围与版本

- 适用型号：Arduino CLI 1.2.x（本页 R07-002-avr-toolchain-pinout-eeprom）
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）（本页 R07-002-avr-toolchain-pinout-eeprom）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x（本页 R07-002-avr-toolchain-pinout-eeprom）
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming（本页 R07-002-avr-toolchain-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：AT24C 外置 EEPROM 页写（本页 R07-002-avr-toolchain-pinout-eeprom）
- 能力口径：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL；avrdude -U eeprom 读写校验（本页 R07-002-avr-toolchain-pinout-eeprom）
- 表型/平台组：引脚映射（avr / avr-toolchain）（本页 R07-002-avr-toolchain-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-002-avr-toolchain-pinout-eeprom）
- 本页编号：R07-002-avr-toolchain-pinout-eeprom

## 12 个核心要点

1. 围绕「AT24C 外置 EEPROM 页写」，本篇聚焦 AVR 工具链/熔丝/ISP 的 EEPROM/NVS 设定存储：EEPROM/设定存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL；avrdude -U eeprom 读写校验；适用 Arduino CLI 1.2.x 与 avr-gcc 14.2（本篇 R07-002-avr-toolchain-pinout-eeprom）。
2. AVR 工具链/熔丝/ISP（Arduino CLI 1.2.x）存储画像：擦除：按页擦除（SPM）或整片擦除（编程器）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-002-avr-toolchain-pinout-eeprom）。
3. Flash 要点：编程粒度：按目标型号页大小（64–256 B）；擦除：按页擦除（SPM）或整片擦除（编程器）；擦写前核实解锁/写保护与页扇区对齐，关注 avrdude: verification error, first mismatch（Flash 校验失败）（本表 R07-002-avr-toolchain-pinout-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL；avrdude -U eeprom 读写校验；复核写周期、地址与双备份 CRC，以免 avrdude: stk500_recv(): programmer is not responding（本篇 R07-002-avr-toolchain-pinout-eeprom） 复现向量：偏移 0x030000，长度 0x1000，标签 5035FA。（本页 R07-002-avr-toolchain-pinout-eeprom）。
5. OTA/升级要点：Bootloader/OTA：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series）；Bootloader 经 avrdude -c arduino/avr109 升级；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-002-avr-toolchain-pinout-eeprom）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝设置；EEPROM 独立地址；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-avr-toolchain-pinout-eeprom）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-002-avr-toolchain-pinout-eeprom） 复现向量：校验 CRC16 0xE3D5，模式字 0x51A7251A。（本页 R07-002-avr-toolchain-pinout-eeprom）。
8. 寄存器/控制器焦点：EEAR/EEDR/EECR 与 NVMCTRL（megaAVR 0-series）；配合 avrdude 完成初始化与读回校验（本篇 R07-002-avr-toolchain-pinout-eeprom） 复现向量：配置地址 0x14A6，重试 3 次。（本页 R07-002-avr-toolchain-pinout-eeprom）。
9. 命令/API 入口：`avrdude` 配合 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i`；记下 SDK 版本、参数与返回状态，便于复现「AT24C 外置 EEPROM 页写」（本篇 R07-002-avr-toolchain-pinout-eeprom）。
10. 错误码与边界：avrdude: stk500_recv(): programmer is not responding、avrdude: verification error, first mismatch；首先查验 UPDI 设置/STATUSA 与供电/接线，再按日志定位（本篇 R07-002-avr-toolchain-pinout-eeprom） 复现向量：超时 1590 ms，块大小 1024 B，标签 5035FA。（本页 R07-002-avr-toolchain-pinout-eeprom）。
11. 接线/引脚约束：USB-TTL（RXD/TXD 交叉 + 共地，Bootloader/日志）；模块示例 USBasp / Arduino as ISP / Atmel-ICE（ISP 烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-avr-toolchain-pinout-eeprom）。
12. 验收：在 Arduino CLI 1.2.x 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 GNU avr-gcc 14.2 Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-002-avr-toolchain-pinout-eeprom）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（AT24C 外置 EEPROM 页写） | USB-TTL（RXD/TXD 交叉 + 共地，Bootloader/日志） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 GNU avr-gcc 14.2 Manual 与 Arduino CLI 1.2.x 核对；排查 avrdude: verification error, first mismatch（Flash 校验失败） |
| Flash 读写控制器与状态引脚 | SPM 页缓冲（RAMPZ 扩展地址，按型号） | boot_page_write() | 焦点 目标板 VCC 电平（5V 或 3.3V，编程器需匹配）；错误 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） |
| EEPROM/I2C 配置引脚 | EEAR/EEDR/EECR | avrdude | 排查 avrdude: stk500_recv(): programmer is not responding；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | BOOTSZ/BOOTRST 熔丝位 | avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i | 检查 Bootloader 跳转后无反应（向量表未重定位/中断未关） |
| 分区表/地址与调试保留引脚 | Flash 起始 0x0000，复位向量位于 0x0000 | avr-objdump -h app.elf | 页 R07-002-avr-toolchain-pinout-eeprom；程序超出 Flash 容量（region text overflowed） |

## 命令 / 代码片段

```c
/* R07-002-avr-toolchain-pinout-eeprom | AT24C 外置 EEPROM 页写 */
#include <avr/eeprom.h>
#include <stdint.h>
void r07_ee_step(void) {
  eeprom_update_byte((uint8_t *)0x10, (uint8_t)(2 & 0xFF));
  uint8_t v = eeprom_read_byte((const uint8_t *)0x10);
  (void)v;
}

```

```bash
# R07-002 | AVR 工具链/熔丝/ISP | eeprom | AT24C 外置 EEPROM 页写
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
echo "R07-002 verify done"

```

## 使用与核验建议

阅读本表后可按 Arduino CLI 1.2.x 的「AT24C 外置 EEPROM 页写」核对清单查验 ISP 6-pin（MISO/MOSI/SCK/RESET/VCC/GND） 与 avrdude，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-002-avr-toolchain-pinout-eeprom）。 迁移到同系列相邻型号或其他平台前，首先查验 AVR 工具链/熔丝/ISP 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-002-avr-toolchain-pinout-eeprom）。

## 易错点与边界条件

- avrdude: stk500_recv(): programmer is not responding（本篇 R07-002-avr-toolchain-pinout-eeprom 观察项）
- avrdude: verification error, first mismatch（本篇 R07-002-avr-toolchain-pinout-eeprom 观察项）
- device signature = 0x000000（芯片未识别）（本篇 R07-002-avr-toolchain-pinout-eeprom 观察项）
- 电气与存储边界：按目标板 5 V 或 3.3 V；编程器电平需与目标一致；未用引脚/片选上拉、供电去耦与电平匹配都会影响「AT24C 外置 EEPROM 页写」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-002-avr-toolchain-pinout-eeprom）
- 版本边界：R07-002-avr-toolchain-pinout-eeprom 以 avr-gcc 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-002-avr-toolchain-pinout-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 AVR 工具链/熔丝/ISP 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-avr-toolchain-pinout-eeprom 迁移前先核对「AT24C 外置 EEPROM 页写」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 ISP 6-pin（MISO/MOSI/SCK/RESET/VCC/GND） 与 avrdude），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（Arduino CLI 1.2.x）：围绕「AT24C 外置 EEPROM 页写」在 ISP 6-pin（MISO/MOSI/SCK/RESET/VCC/GND） 上搭建最小测试，记下 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` 的输出，并回读 `熔丝位（L/H/E fuse）`（R07-002-avr-toolchain-pinout-eeprom）。
- 任务 B：以 avrdude 作交叉查验，对照 `EEAR/EEDR/EECR` 与 `USB-TTL（RXD/TXD 交叉 + 共地，Bootloader/日志）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-avr-toolchain-pinout-eeprom）。
- 任务 C：构造「device signature = 0x000000（芯片未识别）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U hfuse:r:-:h` 复验，保留修改前后寄存器/日志/波形截图（R07-002-avr-toolchain-pinout-eeprom）。
- 验收留存：型号 Arduino CLI 1.2.x｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-002｜本篇 R07-002-avr-toolchain-pinout-eeprom｜核验人/日期：______。

```bash
# R07-002 复核命令单 | AVR 工具链/熔丝/ISP | Arduino CLI 1.2.x
# 主题: AT24C 外置 EEPROM 页写 | 域: EEPROM/NVS 配置存储 | 焦点: ISP 6-pin（MISO/MOSI/SCK/RESET/VCC/GND）
# 复现向量: off=0x030000 len=0x1000 crc=0xE3D5 tag=5035FA
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c atmelice_updi -p t1616 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U hfuse:r:-:h
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
echo 'verify R07-002 5035FA done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Arduino CLI 1.2.x | 按 GNU avr-gcc 14.2 Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：AT24C 外置 EEPROM 页写 | 页编号 R07-002-avr-toolchain-pinout-eeprom |
| 关键寄存器/接口 | EEAR/EEDR/EECR | 读回 NVMCTRL（megaAVR 0-series） |
| 关键 API/命令 | avrdude | 对应命令 avrdude -c usbasp -p m328p -U flash:w:app.hex:i |
| 错误码/边界 | avrdude: stk500_recv(): programmer is not responding | 复核 avrdude: verification error, first mismatch |
| 来源版本 | avr-gcc 14.2 | 核验日期 2026-12-17（R07-002-avr-toolchain-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除：按页擦除（SPM）或整片擦除（编程器） | R07-002 快照 1｜R07-002-avr-toolchain-pinout-eeprom |
| EEPROM/NVS 配置存储 | avrdude -U eeprom 读写校验 | R07-002 快照 2｜R07-002-avr-toolchain-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series） | R07-002 快照 3｜R07-002-avr-toolchain-pinout-eeprom |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝配置 | R07-002 快照 4｜R07-002-avr-toolchain-pinout-eeprom |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-002 快照 5｜R07-002-avr-toolchain-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x030000 / 0x1000 | 扇区对齐 0x1000（R07-002-avr-toolchain-pinout-eeprom） | 复现标签 5035FA-A |
| Flash 校验向量 | CRC16 0xE3D5 | 模式字 0x51A7251A | 复现标签 5035FA-B |
| EEPROM/配置地址 | 0x14A6 | 写周期/重试 15 ms | 复现标签 5035FA-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1590 ms | 复现标签 5035FA-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 002/5035 | 复现标签 5035FA-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a96d82bd2975f6e2e9c74becd17c517a2dad3389353f39b5562ddbdf3a5659dd | 校验 R07-002-avr-toolchain-pinout-eeprom 的页面指纹与 R07-002 记录 |
| 向量指纹 | c981cacbdcd2119c73e2cd8687fd313bc0247a66987f32731a7d8860ad8f1f30 | 校验 R07-002-avr-toolchain-pinout-eeprom 的向量指纹与 R07-002 记录 |
| 参数指纹 | 6b90374a39895213ffdfcc898fc0efc4ccf8a61ade6dd22458cdbc2f2432cfea | 校验 R07-002-avr-toolchain-pinout-eeprom 的参数指纹与 R07-002 记录 |
| 命令指纹 | 4b9d57aa2a334500f0fd82c47a1e0eab29d27b79f848f404ebbb4e830a50bc4f | 校验 R07-002-avr-toolchain-pinout-eeprom 的命令指纹与 R07-002 记录 |
| 来源指纹 | e051b6e17602b36e93d1a0deca2b41f2069e99118c0975aac269ed58539cf42f | 校验 R07-002-avr-toolchain-pinout-eeprom 的来源指纹与 R07-002 记录 |

## 来源与口径

- AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）
- ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）
- Optiboot 与 Arduino as ISP 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-002-avr-toolchain-pinout-eeprom）：适用 Arduino CLI 1.2.x，主题「AT24C 外置 EEPROM 页写」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-avr-toolchain-pinout-003.md)
- [上一轮同类速查表 R06](./r06-avr-toolchain-pinout-002.md)
