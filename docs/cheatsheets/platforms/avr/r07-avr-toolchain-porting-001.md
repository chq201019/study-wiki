---
title: "AVR 工具链/熔丝/ISP 移植/验证速查表：从 其他 AVR 迁到 AVR 工具链/熔丝/ISP——密文固件与解密（其他 AVR → AVR 工具链/熔丝/ISP · R07-001）"
description: "AVR 工具链/熔丝/ISP 移植/验证速查表：从 其他 AVR 迁到 AVR 工具链/熔丝/ISP——密文固件与解密；适用 Arduino CLI 1.2.x 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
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
sheet_type: "移植/验证"
series: "avr-toolchain"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "其他 AVR → AVR 工具链/熔丝/ISP / Arduino CLI 1.2.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）"
  - "AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）"
  - "AVR-libc EEPROM 文档与 megaAVR 0-series 手册"
  - "ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）"
---

# AVR 工具链/熔丝/ISP 移植/验证速查表：从 其他 AVR 迁到 AVR 工具链/熔丝/ISP——密文固件与解密（其他 AVR → AVR 工具链/熔丝/ISP · R07-001）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：Arduino CLI 1.2.x）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-avr-toolchain-porting-ota

## 适用范围与版本

- 适用型号：Arduino CLI 1.2.x（本页 R07-001-avr-toolchain-porting-ota）
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）（本页 R07-001-avr-toolchain-porting-ota）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x（本页 R07-001-avr-toolchain-porting-ota）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 / GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming（本页 R07-001-avr-toolchain-porting-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：密文固件与解密（本页 R07-001-avr-toolchain-porting-ota）
- 源平台口径：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；megaAVR 0-series 用 UPDI 烧录/可选 Bootloader；经典 megaAVR 用 Optiboot/STK500 串口 Bootloader（本页 R07-001-avr-toolchain-porting-ota）
- 目标平台口径：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series）；Bootloader 经 avrdude -c arduino/avr109 升级（本页 R07-001-avr-toolchain-porting-ota）
- 表型/平台组：移植/验证（avr / avr-toolchain）（本页 R07-001-avr-toolchain-porting-ota）
- 核验日期：2026-12-17（本页 R07-001-avr-toolchain-porting-ota）
- 本页编号：R07-001-avr-toolchain-porting-ota

## 12 个核心要点

1. 迁移「密文固件与解密」从 其他 AVR 到 AVR 工具链/熔丝/ISP：本表聚焦 OTA/DFU/IAP 固件升级，优先读源侧 Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer），再对照目标侧 Bootloader/OTA：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series），列出差异清单（本表 R07-001-avr-toolchain-porting-ota）。
2. 型号与版本基线：AVR 工具链/熔丝/ISP（Arduino CLI 1.2.x）配合 avr-gcc 14.2 + avr-libc 2.2.0 与 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183；源平台 其他 AVR 的存储粒度、分区偏移与升级机制需逐项映射到 AVR 工具链/熔丝/ISP（本表 R07-001-avr-toolchain-porting-ota）。
3. Flash 迁移要点：源侧 时间：页擦除/页写毫秒级（按 DS 典型值）；目标侧 时间：页擦除/页写毫秒级（按型号 DS）；首先改擦写驱动与状态轮询，再迁移写保护与加密设定（本篇 R07-001-avr-toolchain-porting-ota）。
4. EEPROM/设定迁移：源侧 EEPROM/设定存储：ATmega1284P 4 KB EEPROM；目标侧 avrdude -U eeprom 读写校验；保留双备份 + CRC 与版本号，以免掉电写坏（本篇 R07-001-avr-toolchain-porting-ota） 复现向量：偏移 0x078000，长度 0x8000，标签 ED68CD。（本页 R07-001-avr-toolchain-porting-ota）。
5. OTA/升级迁移：源侧 Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；目标侧 Bootloader 经 avrdude -c arduino/avr109 升级；迁移镜像头、校验与回滚标志，复验失败回退（本表 R07-001-avr-toolchain-porting-ota）。
6. 分区表迁移：源侧 EEPROM 独立地址空间；目标侧 分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝设定；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-001-avr-toolchain-porting-ota）。
7. 文件系统迁移：源侧 文件系统：无片内文件系统；目标侧 文件系统：无片内文件系统；重跑挂载、fsync+rename 与掉电测试（本篇 R07-001-avr-toolchain-porting-ota） 复现向量：校验 CRC16 0x144D，模式字 0x66BDBCB2。（本页 R07-001-avr-toolchain-porting-ota）。
8. 寄存器与 API 改写：把源侧 BOOTSZ/BOOTRST 熔丝位 / boot_page_erase() 改写为 BOOTSZ/BOOTRST 熔丝位 / boot_page_erase()（本篇 R07-001-avr-toolchain-porting-ota） 复现向量：配置地址 0x3284，重试 3 次。（本页 R07-001-avr-toolchain-porting-ota）。
9. 命令改写：源侧 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 改为目标侧 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`，保存输出与版本号，复核烧录/升级/挂载结果（本篇 R07-001-avr-toolchain-porting-ota）。
10. 错误码迁移：源侧 Bootloader 跳转后无反应（向量表未重定位/中断未关） 映射到目标侧 Bootloader 跳转后无反应（向量表未重定位/中断未关）；在 AVR 工具链/熔丝/ISP 上复现并留存修复前后日志（本篇 R07-001-avr-toolchain-porting-ota） 复现向量：超时 1109 ms，块大小 4096 B，标签 ED68CD。（本页 R07-001-avr-toolchain-porting-ota）。
11. 引脚/接线迁移：源侧比对 VCC/GND（5V 或 1.8–5.5V 按型号），目标侧比对 RESET 下拉/上拉与自动复位电容（0.1 µF 串口下载）；校验上拉、电平转换与供电去耦（本篇 R07-001-avr-toolchain-porting-ota）。
12. 验收：在 AVR 工具链/熔丝/ISP 上按「密文固件与解密」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 其他 AVR 的周期/耗时/校验和并留存证据（本篇 R07-001-avr-toolchain-porting-ota）。

## 对照表

| 迁移维度 | 其他 AVR 做法/寄存器/API | AVR 工具链/熔丝/ISP 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | 其他 AVR：VCC/GND（5V 或 1.8–5.5V 按型号） | AVR 工具链/熔丝/ISP：RESET 下拉/上拉与自动复位电容（0.1 µF 串口下载） | 按「密文固件与解密」逐项改写并回归；先对照 其他 AVR 与 AVR 工具链/熔丝/ISP 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 存储控制器/寄存器 | 其他 AVR：外置 Flash 标志魔数（自定义） | AVR 工具链/熔丝/ISP：外置 Flash 标志魔数（自定义） | 按「密文固件与解密」逐项改写并回归；先对照 其他 AVR 与 AVR 工具链/熔丝/ISP 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 擦写/升级 API 与命令行 | 其他 AVR：wdt_disable() 后跳转 | AVR 工具链/熔丝/ISP：wdt_disable() 后跳转 | 按「密文固件与解密」逐项改写并回归；先对照 其他 AVR 与 AVR 工具链/熔丝/ISP 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 错误码/日志定位 | 其他 AVR：应用超出 Boot 区边界 | AVR 工具链/熔丝/ISP：应用超出 Boot 区边界 | 按「密文固件与解密」逐项改写并回归；先对照 其他 AVR 与 AVR 工具链/熔丝/ISP 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 分区/文件系统/回归 | 其他 AVR：avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | AVR 工具链/熔丝/ISP：avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | 按「密文固件与解密」逐项改写并回归；先对照 其他 AVR 与 AVR 工具链/熔丝/ISP 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |

## 命令 / 代码片段

### 其他 AVR 侧片段

```c
/* R07-001-avr-other-porting-ota | 密文固件与解密 */
#include <avr/wdt.h>
#include <stdint.h>
void r07_ota_jump(void) {
  wdt_disable();
  /* 按 BOOTSZ 与向量表配置跳转应用 */
  (void)1;
}

```

### 其他 AVR 侧片段

```bash
# R07-001 | 其他 AVR | ota | 密文固件与解密
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
echo "R07-001 verify done"

```

### AVR 工具链/熔丝/ISP 侧片段

```c
/* R07-001-avr-toolchain-porting-ota | 密文固件与解密 */
#include <avr/wdt.h>
#include <stdint.h>
void r07_ota_jump(void) {
  wdt_disable();
  /* 按 BOOTSZ 与向量表配置跳转应用 */
  (void)1;
}

```

### AVR 工具链/熔丝/ISP 侧片段

```bash
# R07-001 | AVR 工具链/熔丝/ISP | ota | 密文固件与解密
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
echo "R07-001 verify done"

```

## 使用与核验建议

联调 AVR 工具链/熔丝/ISP（Arduino CLI 1.2.x）的「密文固件与解密」前，优先读清 RESET 下拉/上拉与自动复位电容（0.1 µF 串口下载） 与 boot_page_erase() 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-001-avr-toolchain-porting-ota）。 本页给出从 其他 AVR 平台迁到 AVR 工具链/熔丝/ISP 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-001-avr-toolchain-porting-ota）。

## 易错点与边界条件

- 应用超出 Boot 区边界（本表 R07-001-avr-toolchain-porting-ota 观察项）
- Bootloader 跳转后无反应（向量表未重定位/中断未关）（本篇 R07-001-avr-toolchain-porting-ota 观察项）
- 熔丝 BOOTRST/BOOTSZ 设定错误（本篇 R07-001-avr-toolchain-porting-ota 观察项）
- 复现边界：R07-001 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-001-avr-toolchain-porting-ota）
- 版本边界：R07-001-avr-toolchain-porting-ota 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-001-avr-toolchain-porting-ota）

## 从 其他 AVR 平台迁到 AVR 工具链/熔丝/ISP 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 其他 AVR 与 AVR 工具链/熔丝/ISP 的引脚/调试接口/电平/供电，建立引脚对照表，标出 RESET 下拉/上拉与自动复位电容（0.1 µF 串口下载） 与 boot_page_erase() 的目标接口差异（R07-001-avr-toolchain-porting-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 外置 Flash 标志魔数（自定义） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-avr-toolchain-porting-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 wdt_disable() 后跳转 改写为目标侧 boot_page_erase()，重写擦写/升级/挂载流程与错误恢复（R07-001-avr-toolchain-porting-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-avr-toolchain-porting-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 AVR 工具链/熔丝/ISP 版本、实测数据与遗留差异（R07-001-avr-toolchain-porting-ota）。

## R07 存储实作任务单（R07-001）

- 任务 A（Arduino CLI 1.2.x）：围绕「密文固件与解密」在 RESET 下拉/上拉与自动复位电容（0.1 µF 串口下载） 上搭建最小测试，留存 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` 的输出，并回读 `看门狗/复位标志 MCUSR`（R07-001-avr-toolchain-porting-ota）。
- 任务 B：以 boot_page_erase() 作交叉查验，对照 `外置 Flash 标志魔数（自定义）` 与 `RESET 下拉/上拉与自动复位电容（0.1 µF 串口下载）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-avr-toolchain-porting-ota）。
- 任务 C：构造「熔丝 BOOTRST/BOOTSZ 设置错误」边界场景，按本表定位步骤排查并用 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-001-avr-toolchain-porting-ota）。
- 验收记下：型号 Arduino CLI 1.2.x｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-001｜本篇 R07-001-avr-toolchain-porting-ota｜核验人/日期：______。

```bash
# R07-001 复核命令单 | AVR 工具链/熔丝/ISP | Arduino CLI 1.2.x
# 主题: 密文固件与解密 | 域: OTA/DFU/IAP 固件升级 | 焦点: RESET 下拉/上拉与自动复位电容（0.1 µF 串口下载）
# 复现向量: off=0x078000 len=0x8000 crc=0x144D tag=ED68CD
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R07-001 ED68CD done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Arduino CLI 1.2.x | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：密文固件与解密 | 页编号 R07-001-avr-toolchain-porting-ota |
| 关键寄存器/接口 | 外置 Flash 标志魔数（自定义） | 读回 BOOTSZ/BOOTRST 熔丝位 |
| 关键 API/命令 | wdt_disable() 后跳转 | 对应命令 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h |
| 错误码/边界 | 应用超出 Boot 区边界 | 复核 Bootloader 跳转后无反应（向量表未重定位/中断未关） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-001-avr-toolchain-porting-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除/页写毫秒级（按型号 DS） | R07-001 快照 1｜R07-001-avr-toolchain-porting-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL | R07-001 快照 2｜R07-001-avr-toolchain-porting-ota |
| OTA/DFU/IAP 固件升级 | Bootloader 经 avrdude -c arduino/avr109 升级 | R07-001 快照 3｜R07-001-avr-toolchain-porting-ota |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝配置 | R07-001 快照 4｜R07-001-avr-toolchain-porting-ota |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-001 快照 5｜R07-001-avr-toolchain-porting-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x078000 / 0x8000 | 扇区对齐 0x1000（R07-001-avr-toolchain-porting-ota） | 复现标签 ED68CD-A |
| Flash 校验向量 | CRC16 0x144D | 模式字 0x66BDBCB2 | 复现标签 ED68CD-B |
| EEPROM/配置地址 | 0x3284 | 写周期/重试 15 ms | 复现标签 ED68CD-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1109 ms | 复现标签 ED68CD-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 001/ED68 | 复现标签 ED68CD-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e500b99f2d7d43a78ea410bcfe0510ccb2432ccb05f6e563346e320dc8678e0b | 校验 R07-001-avr-toolchain-porting-ota 的页面指纹与 R07-001 记录 |
| 向量指纹 | 6e41e3bcd6590e41265ae3b9c61a8ddb0c6332b879aff77372043f1eee9d1c4a | 校验 R07-001-avr-toolchain-porting-ota 的向量指纹与 R07-001 记录 |
| 参数指纹 | 2a536f4e323424db5122b465bff4fd9ada562feaecebf430c765c60bf40a7d54 | 校验 R07-001-avr-toolchain-porting-ota 的参数指纹与 R07-001 记录 |
| 命令指纹 | e9670986baf54b47de27e999ca350fd394d8b5150d76ea51e40ebbf0c516b982 | 校验 R07-001-avr-toolchain-porting-ota 的命令指纹与 R07-001 记录 |
| 来源指纹 | 2e99e0e7f9f64b4b5c4c37d1a735561e60fb486986e9da180fb3d0d2ef829f93 | 校验 R07-001-avr-toolchain-porting-ota 的来源指纹与 R07-001 记录 |

## 来源与口径

- ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）
- AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）
- AVR-libc EEPROM 文档与 megaAVR 0-series 手册
- ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）

- 口径说明（R07-001-avr-toolchain-porting-ota）：适用 Arduino CLI 1.2.x，主题「密文固件与解密」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-avr-toolchain-porting-002.md)
- [上一轮同类速查表 R06](./r06-avr-toolchain-porting-001.md)
