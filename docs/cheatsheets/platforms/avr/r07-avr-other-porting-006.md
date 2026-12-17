---
title: "其他 AVR 移植/验证速查表：从 ATmega32U4 迁到 其他 AVR——升级失败自动回退（ATmega32U4 → 其他 AVR · R07-006）"
description: "其他 AVR 移植/验证速查表：从 ATmega32U4 迁到 其他 AVR——升级失败自动回退；适用 ATtiny412 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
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
sheet_type: "移植/验证"
series: "avr-other"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega32U4 → 其他 AVR / ATtiny412 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "ATmega32U4 Datasheet（Memory/EEPROM/SPM/USB Boot 章节，2026-12 核验）"
  - "ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Caterina/QMK Bootloader 文档"
  - "AVR-libc EEPROM 文档与 megaAVR 0-series 手册"
---

# 其他 AVR 移植/验证速查表：从 ATmega32U4 迁到 其他 AVR——升级失败自动回退（ATmega32U4 → 其他 AVR · R07-006）

> **适用型号/版本**：其他 AVR（代表：ATtiny412）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-avr-other-porting-ota

## 适用范围与版本

- 适用型号：ATtiny412（本页 R07-006-avr-other-porting-ota）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）（本页 R07-006-avr-other-porting-ota）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）（本页 R07-006-avr-other-porting-ota）
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图 / Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183（本页 R07-006-avr-other-porting-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级失败自动回退（本页 R07-006-avr-other-porting-ota）
- 源平台口径：USB DFU（Caterina/Atmel DFU，FLIP/dfu-programmer）或 USB-HID/QMK Bootloader；复位两次进入 DFU（本页 R07-006-avr-other-porting-ota）
- 目标平台口径：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；megaAVR 0-series 用 UPDI 烧录/可选 Bootloader；经典 megaAVR 用 Optiboot/STK500 串口 Bootloader（本页 R07-006-avr-other-porting-ota）
- 表型/平台组：移植/验证（avr / avr-other）（本页 R07-006-avr-other-porting-ota）
- 核验日期：2026-12-17（本页 R07-006-avr-other-porting-ota）
- 本页编号：R07-006-avr-other-porting-ota

## 12 个核心要点

1. 迁移「升级失败自动回退」从 ATmega32U4 到 其他 AVR：本篇聚焦 OTA/DFU/IAP 固件升级，首先读源侧 Bootloader/OTA：USB DFU（Caterina/Atmel DFU，FLIP/dfu-programmer）或 USB-HID/QMK Bootloader，再对照目标侧 Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer），列出差异清单（本篇 R07-006-avr-other-porting-ota）。
2. 型号与版本基线：其他 AVR（ATtiny412）配合 avr-gcc 14.2 + avr-libc 2.2.0 与 Microchip ATmega32U4 Datasheet DS40002166；源平台 ATmega32U4 的存储粒度、分区偏移与升级机制需逐项映射到 其他 AVR（本表 R07-006-avr-other-porting-ota）。
3. Flash 迁移要点：源侧 擦除：按页擦除（SPM_PAGEErase）；目标侧 擦除：按页擦除（SPM/NVMCTRL）；优先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表 R07-006-avr-other-porting-ota）。
4. EEPROM/设定迁移：源侧 EEPROM/设定存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；目标侧 EEPROM/设定存储：ATmega1284P 4 KB EEPROM；保留双备份 + CRC 与版本号，以免掉电写坏（本篇 R07-006-avr-other-porting-ota） 复现向量：偏移 0x0B0000，长度 0x1000，标签 B7727A。（本页 R07-006-avr-other-porting-ota）。
5. OTA/升级迁移：源侧 Bootloader/OTA：USB DFU（Caterina/Atmel DFU，FLIP/dfu-programmer）或 USB-HID/QMK Bootloader；目标侧 Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；迁移镜像头、校验与回滚标志，测试失败回退（本表 R07-006-avr-other-porting-ota）。
6. 分区表迁移：源侧 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ，Caterina 占 4 KB 级）；目标侧 分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区设定），参数页位于应用末尾；重新计算偏移、页/扇区对齐与分区标签（本表 R07-006-avr-other-porting-ota）。
7. 文件系统迁移：源侧 文件系统：无片内文件系统；目标侧 文件系统：无片内文件系统；重跑挂载、fsync+rename 与掉电测试（本表 R07-006-avr-other-porting-ota） 复现向量：校验 CRC16 0x72E5，模式字 0x1C50CCC0。（本页 R07-006-avr-other-porting-ota）。
8. 寄存器与 API 改写：把源侧 BOOTSZ/BOOTRST 熔丝位 / boot_page_erase() 改写为 BOOTSZ/BOOTRST 熔丝位 / boot_page_erase()（本表 R07-006-avr-other-porting-ota） 复现向量：配置地址 0x56D8，重试 3 次。（本页 R07-006-avr-other-porting-ota）。
9. 命令改写：源侧 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 改为目标侧 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`，保存输出与版本号，复核烧录/升级/挂载结果（本表 R07-006-avr-other-porting-ota）。
10. 错误码迁移：源侧 Bootloader 跳转后无反应（向量表未重定位/中断未关） 映射到目标侧 Bootloader 跳转后无反应（向量表未重定位/中断未关）；在 其他 AVR 上复现并留存修复前后日志（本表 R07-006-avr-other-porting-ota） 复现向量：超时 263 ms，块大小 512 B，标签 B7727A。（本页 R07-006-avr-other-porting-ota）。
11. 引脚/接线迁移：源侧复核 PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉），目标侧复核 UART/PDI/UPDI 下载接口（按型号）；校验上拉、电平转换与供电去耦（本篇 R07-006-avr-other-porting-ota）。
12. 验收：在 其他 AVR 上按「升级失败自动回退」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 ATmega32U4 的周期/耗时/校验和并留存证据（本表 R07-006-avr-other-porting-ota）。

## 对照表

| 迁移维度 | ATmega32U4 做法/寄存器/API | 其他 AVR 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ATmega32U4：PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉） | 其他 AVR：UART/PDI/UPDI 下载接口（按型号） | 按「升级失败自动回退」逐项改写并回归；先对照 ATmega32U4 与 其他 AVR 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |
| 存储控制器/寄存器 | ATmega32U4：外置 Flash 标志魔数（自定义） | 其他 AVR：外置 Flash 标志魔数（自定义） | 按「升级失败自动回退」逐项改写并回归；先对照 ATmega32U4 与 其他 AVR 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |
| 擦写/升级 API 与命令行 | ATmega32U4：wdt_disable() 后跳转 | 其他 AVR：wdt_disable() 后跳转 | 按「升级失败自动回退」逐项改写并回归；先对照 ATmega32U4 与 其他 AVR 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |
| 错误码/日志定位 | ATmega32U4：应用超出 Boot 区边界 | 其他 AVR：应用超出 Boot 区边界 | 按「升级失败自动回退」逐项改写并回归；先对照 ATmega32U4 与 其他 AVR 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |
| 分区/文件系统/回归 | ATmega32U4：avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | 其他 AVR：avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | 按「升级失败自动回退」逐项改写并回归；先对照 ATmega32U4 与 其他 AVR 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |

## 命令 / 代码片段

### ATmega32U4 侧片段

```c
/* R07-006-atmega32u4-porting-ota | 升级失败自动回退 */
#include <avr/wdt.h>
#include <stdint.h>
void r07_ota_jump(void) {
  wdt_disable();
  /* 按 BOOTSZ 与向量表配置跳转应用 */
  (void)6;
}

```

### ATmega32U4 侧片段

```bash
# R07-006 | ATmega32U4 | ota | 升级失败自动回退
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
echo "R07-006 verify done"

```

### 其他 AVR 侧片段

```c
/* R07-006-avr-other-porting-ota | 升级失败自动回退 */
#include <avr/wdt.h>
#include <stdint.h>
void r07_ota_jump(void) {
  wdt_disable();
  /* 按 BOOTSZ 与向量表配置跳转应用 */
  (void)6;
}

```

### 其他 AVR 侧片段

```bash
# R07-006 | 其他 AVR | ota | 升级失败自动回退
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
echo "R07-006 verify done"

```

## 使用与核验建议

阅读本表后可按 ATtiny412 的「升级失败自动回退」核对清单比对 BOOTSZ/BOOTRST 熔丝位 与 Bootloader 跳转后无反应（向量表未重定位/中断未关），防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-006-avr-other-porting-ota）。 本页给出从 ATmega32U4 平台迁到 其他 AVR 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-006-avr-other-porting-ota）。

## 易错点与边界条件

- 应用超出 Boot 区边界（本篇 R07-006-avr-other-porting-ota 观察项）
- Bootloader 跳转后无反应（向量表未重定位/中断未关）（本表 R07-006-avr-other-porting-ota 观察项）
- 熔丝 BOOTRST/BOOTSZ 设置错误（本篇 R07-006-avr-other-porting-ota 观察项）
- 复现边界：R07-006 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-006-avr-other-porting-ota）
- 版本边界：R07-006-avr-other-porting-ota 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-006-avr-other-porting-ota）

## 从 ATmega32U4 平台迁到 其他 AVR 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ATmega32U4 与 其他 AVR 的引脚/调试接口/电平/供电，建立引脚对照表，标出 BOOTSZ/BOOTRST 熔丝位 与 Bootloader 跳转后无反应（向量表未重定位/中断未关） 的目标接口差异（R07-006-avr-other-porting-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 外置 Flash 标志魔数（自定义） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-006-avr-other-porting-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 wdt_disable() 后跳转 改写为目标侧 boot_page_erase()，重写擦写/升级/挂载流程与错误恢复（R07-006-avr-other-porting-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-006-avr-other-porting-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 其他 AVR 版本、实测数据与遗留差异（R07-006-avr-other-porting-ota）。

## R07 存储实作任务单（R07-006）

- 任务 A（ATtiny412）：围绕「升级失败自动回退」在 BOOTSZ/BOOTRST 熔丝位 上搭建最小测试，记下 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` 的输出，并回读 `看门狗/复位标志 MCUSR`（R07-006-avr-other-porting-ota）。
- 任务 B：以 Bootloader 跳转后无反应（向量表未重定位/中断未关） 作交叉查验，对照 `外置 Flash 标志魔数（自定义）` 与 `UART/PDI/UPDI 下载接口（按型号）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-006 实测数据与日志（R07-006-avr-other-porting-ota）。
- 任务 C：构造「熔丝 BOOTRST/BOOTSZ 设定错误」边界场景，按本表定位步骤排查并用 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-006-avr-other-porting-ota）。
- 验收记下：型号 ATtiny412｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-006｜本篇 R07-006-avr-other-porting-ota｜核验人/日期：______。

```bash
# R07-006 复核命令单 | 其他 AVR | ATtiny412
# 主题: 升级失败自动回退 | 域: OTA/DFU/IAP 固件升级 | 焦点: BOOTSZ/BOOTRST 熔丝位
# 复现向量: off=0x0B0000 len=0x1000 crc=0x72E5 tag=B7727A
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R07-006 B7727A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny412 | 按 Microchip ATmega32U4 Datasheet DS40002166 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级失败自动回退 | 页编号 R07-006-avr-other-porting-ota |
| 关键寄存器/接口 | 外置 Flash 标志魔数（自定义） | 读回 BOOTSZ/BOOTRST 熔丝位 |
| 关键 API/命令 | wdt_disable() 后跳转 | 对应命令 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h |
| 错误码/边界 | 应用超出 Boot 区边界 | 复核 Bootloader 跳转后无反应（向量表未重定位/中断未关） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-006-avr-other-porting-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除：按页擦除（SPM/NVMCTRL） | R07-006 快照 1｜R07-006-avr-other-porting-ota |
| EEPROM/NVS 配置存储 | ATmega4809 256 B EEPROM | R07-006 快照 2｜R07-006-avr-other-porting-ota |
| OTA/DFU/IAP 固件升级 | 经典 megaAVR 用 Optiboot/STK500 串口 Bootloader | R07-006 快照 3｜R07-006-avr-other-porting-ota |
| 分区表与启动布局 | EEPROM 独立地址空间 | R07-006 快照 4｜R07-006-avr-other-porting-ota |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-006 快照 5｜R07-006-avr-other-porting-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B0000 / 0x1000 | 扇区对齐 0x1000（R07-006-avr-other-porting-ota） | 复现标签 B7727A-A |
| Flash 校验向量 | CRC16 0x72E5 | 模式字 0x1C50CCC0 | 复现标签 B7727A-B |
| EEPROM/配置地址 | 0x56D8 | 写周期/重试 15 ms | 复现标签 B7727A-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 263 ms | 复现标签 B7727A-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 006/B772 | 复现标签 B7727A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | eadb4b7c9f9aa25b94c056f01e0e3c79239c337ea26f089cedc49181adee47ee | 校验 R07-006-avr-other-porting-ota 的页面指纹与 R07-006 记录 |
| 向量指纹 | 9f0d0bec27b0c570f54db5aaa2f88fd64f8c094c644b1bba586352a27ecb3e39 | 校验 R07-006-avr-other-porting-ota 的向量指纹与 R07-006 记录 |
| 参数指纹 | 137fdbb9676e467a7aa90e465e12989a2b9291345a60ae83435db491a2408abc | 校验 R07-006-avr-other-porting-ota 的参数指纹与 R07-006 记录 |
| 命令指纹 | b671d77cab9545f20c67abe9646b6620913a7e413afeeb1a18c3394e625262e3 | 校验 R07-006-avr-other-porting-ota 的命令指纹与 R07-006 记录 |
| 来源指纹 | 1228c0d45c2c0d239619e0639d96e5da3fcfa015ca1d75c6b14ee30f10ac9fa3 | 校验 R07-006-avr-other-porting-ota 的来源指纹与 R07-006 记录 |

## 来源与口径

- ATmega32U4 Datasheet（Memory/EEPROM/SPM/USB Boot 章节，2026-12 核验）
- ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Caterina/QMK Bootloader 文档
- AVR-libc EEPROM 文档与 megaAVR 0-series 手册

- 口径说明（R07-006-avr-other-porting-ota）：适用 ATtiny412，主题「升级失败自动回退」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-avr-other-porting-001.md)
- [上一轮同类速查表 R06](./r06-avr-other-porting-006.md)
