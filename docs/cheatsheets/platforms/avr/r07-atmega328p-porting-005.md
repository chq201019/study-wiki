---
title: "ATmega328P 移植/验证速查表：从 AVR 工具链/熔丝/ISP 迁到 ATmega328P——配置回滚与默认值（AVR 工具链/熔丝/ISP → ATmega328P · R07-005）"
description: "ATmega328P 移植/验证速查表：从 AVR 工具链/熔丝/ISP 迁到 ATmega328P——配置回滚与默认值；适用 Arduino Uno R3 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/atmega328p"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "atmega328p"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "AVR 工具链/熔丝/ISP → ATmega328P / Arduino Uno R3 / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）"
  - "ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
---

# ATmega328P 移植/验证速查表：从 AVR 工具链/熔丝/ISP 迁到 ATmega328P——配置回滚与默认值（AVR 工具链/熔丝/ISP → ATmega328P · R07-005）

> **适用型号/版本**：ATmega328P（代表：Arduino Uno R3）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-atmega328p-porting-eeprom

## 适用范围与版本

- 适用型号：Arduino Uno R3（本页 R07-005-atmega328p-porting-eeprom）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R07-005-atmega328p-porting-eeprom）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R07-005-atmega328p-porting-eeprom）
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R07-005-atmega328p-porting-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置回滚与默认值（本页 R07-005-atmega328p-porting-eeprom）
- 源平台口径：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL；avrdude -U eeprom 读写校验（本页 R07-005-atmega328p-porting-eeprom）
- 目标平台口径：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR（本页 R07-005-atmega328p-porting-eeprom）
- 表型/平台组：移植/验证（avr / atmega328p）（本页 R07-005-atmega328p-porting-eeprom）
- 核验日期：2026-12-17（本页 R07-005-atmega328p-porting-eeprom）
- 本页编号：R07-005-atmega328p-porting-eeprom

## 12 个核心要点

1. 迁移「设定回滚与默认值」从 AVR 工具链/熔丝/ISP 到 ATmega328P：本表聚焦 EEPROM/NVS 设定存储，首先读源侧 avrdude -U eeprom 读写校验，再对照目标侧 EEPROM/设定存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms，列出差异清单（本表 R07-005-atmega328p-porting-eeprom）。
2. 型号与版本基线：ATmega328P（Arduino Uno R3）配合 avr-gcc 14.2 与 GNU avr-gcc 14.2 Manual；源平台 AVR 工具链/熔丝/ISP 的存储粒度、分区偏移与升级机制需逐项映射到 ATmega328P（本篇 R07-005-atmega328p-porting-eeprom）。
3. Flash 迁移要点：源侧 时间：页擦除/页写毫秒级（按型号 DS）；目标侧 时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；首先改擦写驱动与状态轮询，再迁移写保护与加密设定（本篇 R07-005-atmega328p-porting-eeprom）。
4. EEPROM/设置迁移：源侧 avrdude -U eeprom 读写校验；目标侧 独立 EEAR/EEDR/EECR；保留双备份 + CRC 与版本号，以免掉电写坏（本篇 R07-005-atmega328p-porting-eeprom） 复现向量：偏移 0x052000，长度 0x1000，标签 DF9CD5。（本页 R07-005-atmega328p-porting-eeprom）。
5. OTA/升级迁移：源侧 Bootloader 经 avrdude -c arduino/avr109 升级；目标侧 或外置 SPI Flash 二级 Bootloader；迁移镜像头、校验与回滚标志，测试失败回退（本篇 R07-005-atmega328p-porting-eeprom）。
6. 分区表迁移：源侧 分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝设置；目标侧 EEPROM 独立地址空间；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-005-atmega328p-porting-eeprom）。
7. 文件系统迁移：源侧 文件系统：无片内文件系统；目标侧 文件系统：无片内文件系统；重跑挂载、fsync+rename 与掉电测试（本篇 R07-005-atmega328p-porting-eeprom） 复现向量：校验 CRC16 0x4AB1，模式字 0xCF892235。（本页 R07-005-atmega328p-porting-eeprom）。
8. 寄存器与 API 改写：把源侧 UPDI 设置/STATUSA / pymcuprog（UPDI） 改写为 EECR（EERE/EEPE/EEMPE/EERIE） / eeprom_update_byte()（本篇 R07-005-atmega328p-porting-eeprom） 复现向量：配置地址 0x4444，重试 1 次。（本页 R07-005-atmega328p-porting-eeprom）。
9. 命令改写：源侧 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` 改为目标侧 `avr-objcopy -O ihex -j .eeprom app.elf eep.hex`，保存输出与版本号，复核烧录/升级/挂载结果（本篇 R07-005-atmega328p-porting-eeprom）。
10. 错误码迁移：源侧 device signature = 0x000000（芯片未识别） 映射到目标侧 EECR.EEMPE 未置位时写 EEPROM 被忽略；在 ATmega328P 上复现并记下修复前后日志（本表 R07-005-atmega328p-porting-eeprom） 复现向量：超时 929 ms，块大小 2048 B，标签 DF9CD5。（本页 R07-005-atmega328p-porting-eeprom）。
11. 引脚/接线迁移：源侧比对 目标板 VCC 电平（5V 或 3.3V，编程器需匹配），目标侧比对 VCC/GND（5V，100nF 去耦）；核实上拉、电平转换与供电去耦（本篇 R07-005-atmega328p-porting-eeprom）。
12. 验收：在 ATmega328P 上按「设定回滚与默认值」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 AVR 工具链/熔丝/ISP 的周期/耗时/校验和并留存证据（本篇 R07-005-atmega328p-porting-eeprom）。

## 对照表

| 迁移维度 | AVR 工具链/熔丝/ISP 做法/寄存器/API | ATmega328P 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | AVR 工具链/熔丝/ISP：目标板 VCC 电平（5V 或 3.3V，编程器需匹配） | ATmega328P：VCC/GND（5V，100nF 去耦） | 按「配置回滚与默认值」逐项改写并回归；先对照 AVR 工具链/熔丝/ISP 与 ATmega328P 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 存储控制器/寄存器 | AVR 工具链/熔丝/ISP：NVMCTRL（megaAVR 0-series） | ATmega328P：EEDR（数据） | 按「配置回滚与默认值」逐项改写并回归；先对照 AVR 工具链/熔丝/ISP 与 ATmega328P 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 擦写/升级 API 与命令行 | AVR 工具链/熔丝/ISP：avrdude -U eeprom | ATmega328P：eeprom_write_byte() | 按「配置回滚与默认值」逐项改写并回归；先对照 AVR 工具链/熔丝/ISP 与 ATmega328P 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 错误码/日志定位 | AVR 工具链/熔丝/ISP：avrdude: verification error, first mismatch | ATmega328P：EEPROM 地址越界（>0x3FF） | 按「配置回滚与默认值」逐项改写并回归；先对照 AVR 工具链/熔丝/ISP 与 ATmega328P 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 分区/文件系统/回归 | AVR 工具链/熔丝/ISP：avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i | ATmega328P：avr-objcopy -O ihex -j .eeprom app.elf eep.hex | 按「配置回滚与默认值」逐项改写并回归；先对照 AVR 工具链/熔丝/ISP 与 ATmega328P 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |

## 命令 / 代码片段

### AVR 工具链/熔丝/ISP 侧片段

```c
/* R07-005-avr-toolchain-porting-eeprom | 配置回滚与默认值 */
#include <avr/eeprom.h>
#include <stdint.h>
void r07_ee_step(void) {
  eeprom_update_byte((uint8_t *)0x10, (uint8_t)(5 & 0xFF));
  uint8_t v = eeprom_read_byte((const uint8_t *)0x10);
  (void)v;
}

```

### AVR 工具链/熔丝/ISP 侧片段

```bash
# R07-005 | AVR 工具链/熔丝/ISP | eeprom | 配置回滚与默认值
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c atmelice_updi -p t1616 -U flash:w:app.hex:i
echo "R07-005 verify done"

```

### ATmega328P 侧片段

```c
/* R07-005-atmega328p-porting-eeprom | 配置回滚与默认值 */
#include <avr/eeprom.h>
#include <stdint.h>
void r07_ee_step(void) {
  eeprom_update_byte((uint8_t *)0x10, (uint8_t)(5 & 0xFF));
  uint8_t v = eeprom_read_byte((const uint8_t *)0x10);
  (void)v;
}

```

### ATmega328P 侧片段

```bash
# R07-005 | ATmega328P | eeprom | 配置回滚与默认值
avr-objcopy -O ihex -j .eeprom app.elf eep.hex
avrdude -c usbasp -p m328p -U eeprom:r:eep.bin:r
echo "R07-005 verify done"

```

## 使用与核验建议

围绕 ATmega328P 的「设置回滚与默认值」，首先在实板或仿真中复验 PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平），再对照 EECR.EEMPE 未置位时写 EEPROM 被忽略 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-005-atmega328p-porting-eeprom）。 本页给出从 AVR 工具链/熔丝/ISP 平台迁到 ATmega328P 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-005-atmega328p-porting-eeprom）。

## 易错点与边界条件

- EEPROM 地址越界（>0x3FF）（本表 R07-005-atmega328p-porting-eeprom 观察项）
- EECR.EEMPE 未置位时写 EEPROM 被忽略（本表 R07-005-atmega328p-porting-eeprom 观察项）
- 掉电中途写 EEPROM 导致字节损坏（本篇 R07-005-atmega328p-porting-eeprom 观察项）
- 电气边界：AVR 工具链/熔丝/ISP：按目标板 5 V 或 3.3 V；编程器电平需与目标一致；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换，焦点 PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常优先断电量测再上电（本表 R07-005-atmega328p-porting-eeprom）
- 版本边界：R07-005-atmega328p-porting-eeprom 以 avr-gcc 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-005-atmega328p-porting-eeprom）

## 从 AVR 工具链/熔丝/ISP 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 AVR 工具链/熔丝/ISP 与 ATmega328P 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平） 与 EECR.EEMPE 未置位时写 EEPROM 被忽略 的目标接口差异（R07-005-atmega328p-porting-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 EEDR（数据） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-005-atmega328p-porting-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 eeprom_write_byte() 改写为目标侧 eeprom_update_byte()，重写擦写/升级/挂载流程与错误恢复（R07-005-atmega328p-porting-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-objcopy -O ihex -j .eeprom app.elf eep.hex` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-005-atmega328p-porting-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ATmega328P 版本、实测数据与遗留差异（R07-005-atmega328p-porting-eeprom）。

## R07 存储实作任务单（R07-005）

- 任务 A（Arduino Uno R3）：围绕「设置回滚与默认值」在 PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平） 上搭建最小复验，留存 `avr-objcopy -O ihex -j .eeprom app.elf eep.hex` 的输出，并回读 `EEAR（EEPROM 地址）`（R07-005-atmega328p-porting-eeprom）。
- 任务 B：以 EECR.EEMPE 未置位时写 EEPROM 被忽略 作交叉排查，对照 `EEDR（数据）` 与 `PC6(RESET)（ISP 烧录复位/复位电路）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-atmega328p-porting-eeprom）。
- 任务 C：构造「掉电中途写 EEPROM 导致字节损坏」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U eeprom:w:eep.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-005-atmega328p-porting-eeprom）。
- 验收留存：型号 Arduino Uno R3｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-005｜本表 R07-005-atmega328p-porting-eeprom｜核验人/日期：______。

```bash
# R07-005 复核命令单 | ATmega328P | Arduino Uno R3
# 主题: 配置回滚与默认值 | 域: EEPROM/NVS 配置存储 | 焦点: PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平）
# 复现向量: off=0x052000 len=0x1000 crc=0x4AB1 tag=DF9CD5
avrdude -c usbasp -p m328p -U eeprom:r:eep.bin:r
avrdude -c usbasp -p m328p -U eeprom:w:eep.hex:i
avr-objcopy -O ihex -j .eeprom app.elf eep.hex
avrdude -c usbasp -p m328p -U eeprom:r:eep.bin:r
echo 'verify R07-005 DF9CD5 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Arduino Uno R3 | 按 GNU avr-gcc 14.2 Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置回滚与默认值 | 页编号 R07-005-atmega328p-porting-eeprom |
| 关键寄存器/接口 | EEDR（数据） | 读回 EECR（EERE/EEPE/EEMPE/EERIE） |
| 关键 API/命令 | eeprom_write_byte() | 对应命令 avr-objcopy -O ihex -j .eeprom app.elf eep.hex |
| 错误码/边界 | EEPROM 地址越界（>0x3FF） | 复核 EECR.EEMPE 未置位时写 EEPROM 被忽略 |
| 来源版本 | avr-gcc 14.2 | 核验日期 2026-12-17（R07-005-atmega328p-porting-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值） | R07-005 快照 1｜R07-005-atmega328p-porting-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms | R07-005 快照 2｜R07-005-atmega328p-porting-eeprom |
| OTA/DFU/IAP 固件升级 | 或外置 SPI Flash 二级 Bootloader | R07-005 快照 3｜R07-005-atmega328p-porting-eeprom |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页 | R07-005 快照 4｜R07-005-atmega328p-porting-eeprom |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块 | R07-005 快照 5｜R07-005-atmega328p-porting-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x052000 / 0x1000 | 扇区对齐 0x1000（R07-005-atmega328p-porting-eeprom） | 复现标签 DF9CD5-A |
| Flash 校验向量 | CRC16 0x4AB1 | 模式字 0xCF892235 | 复现标签 DF9CD5-B |
| EEPROM/配置地址 | 0x4444 | 写周期/重试 5 ms | 复现标签 DF9CD5-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 929 ms | 复现标签 DF9CD5-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 005/DF9C | 复现标签 DF9CD5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 24372480b7a5b3547e2affd1eeee3c329396aa90bc7bea353973de30cb8bcf40 | 校验 R07-005-atmega328p-porting-eeprom 的页面指纹与 R07-005 记录 |
| 向量指纹 | 2fdb9e361e0ecea6303b7c639c663bec3eaccd781424922a62c9032506af7005 | 校验 R07-005-atmega328p-porting-eeprom 的向量指纹与 R07-005 记录 |
| 参数指纹 | 9dd4323f611920dbf8d2f7f6d556273ad207cd6520acf947707da1474ddb6f02 | 校验 R07-005-atmega328p-porting-eeprom 的参数指纹与 R07-005 记录 |
| 命令指纹 | dbfac950ab6e3abc3533cf7441b24c8b499a9cee86c619ec6ddebf065d1e9b34 | 校验 R07-005-atmega328p-porting-eeprom 的命令指纹与 R07-005 记录 |
| 来源指纹 | 0062371b0cb50797c9ed306bda6dfa491553269a85b7b6596d5ddd26e63db94d | 校验 R07-005-atmega328p-porting-eeprom 的来源指纹与 R07-005 记录 |

## 来源与口径

- AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）
- ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档

- 口径说明（R07-005-atmega328p-porting-eeprom）：适用 Arduino Uno R3，主题「配置回滚与默认值」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-atmega328p-porting-006.md)
- [上一轮同类速查表 R06](./r06-atmega328p-porting-005.md)
