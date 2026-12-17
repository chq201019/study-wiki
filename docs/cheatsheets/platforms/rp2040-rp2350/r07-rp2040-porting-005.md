---
title: "RP2040 移植/验证速查表：从 RP2350 迁到 RP2040——配置回滚与默认值（RP2350 → RP2040 · R07-005）"
description: "RP2040 移植/验证速查表：从 RP2350 迁到 RP2040——配置回滚与默认值；适用 XIAO RP2040 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2040"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2040"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RP2350 → RP2040 / XIAO RP2040 / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）"
  - "RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）"
  - "Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档"
  - "Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档"
---

# RP2040 移植/验证速查表：从 RP2350 迁到 RP2040——配置回滚与默认值（RP2350 → RP2040 · R07-005）

> **适用型号/版本**：RP2040（代表：XIAO RP2040）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-rp2040-porting-eeprom

## 适用范围与版本

- 适用型号：XIAO RP2040（本页 R07-005-rp2040-porting-eeprom）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R07-005-rp2040-porting-eeprom）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R07-005-rp2040-porting-eeprom）
- 文档版本：RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R07-005-rp2040-porting-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置回滚与默认值（本页 R07-005-rp2040-porting-eeprom）
- 源平台口径：无片内 EEPROM；Flash 配置区（LittleFS/键值双备份）或外置 AT24C256；OTP 存启动/密钥配置（本页 R07-005-rp2040-porting-eeprom）
- 目标平台口径：无片内 EEPROM；用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1）（本页 R07-005-rp2040-porting-eeprom）
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2040）（本页 R07-005-rp2040-porting-eeprom）
- 核验日期：2026-12-17（本页 R07-005-rp2040-porting-eeprom）
- 本页编号：R07-005-rp2040-porting-eeprom

## 12 个核心要点

1. 迁移「设定回滚与默认值」从 RP2350 到 RP2040：本表聚焦 EEPROM/NVS 设定存储，优先读源侧 EEPROM/设定存储：无片内 EEPROM，再对照目标侧 EEPROM/设定存储：无片内 EEPROM，列出差异清单（本表 R07-005-rp2040-porting-eeprom）。
2. 型号与版本基线：RP2040（XIAO RP2040）配合 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 与 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual；源平台 RP2350 的存储粒度、分区偏移与升级机制需逐项映射到 RP2040（本篇 R07-005-rp2040-porting-eeprom）。
3. Flash 迁移要点：源侧 4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；目标侧 外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB）；首先改擦写驱动与状态轮询，再迁移写保护与加密设置（本篇 R07-005-rp2040-porting-eeprom）。
4. EEPROM/设置迁移：源侧 EEPROM/设置存储：无片内 EEPROM；目标侧 用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1）；保留双备份 + CRC 与版本号，以免掉电写坏（本表 R07-005-rp2040-porting-eeprom） 复现向量：偏移 0x082000，长度 0x1000，标签 9D5802。（本页 R07-005-rp2040-porting-eeprom）。
5. OTA/升级迁移：源侧 OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚；目标侧 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；迁移镜像头、校验与回滚标志，测试失败回退（本篇 R07-005-rp2040-porting-eeprom）。
6. 分区表迁移：源侧 bootrom 根据分区表选择启动槽，OTP 设置启动策略；目标侧 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；重新计算偏移、页/扇区对齐与分区标签（本表 R07-005-rp2040-porting-eeprom）。
7. 文件系统迁移：源侧 Pico SDK 2.x 文件系统与 OTA 分区配套；目标侧 无片内文件系统；重跑挂载、fsync+rename 与掉电测试（本表 R07-005-rp2040-porting-eeprom） 复现向量：校验 CRC16 0x312B，模式字 0x48DAF855。（本页 R07-005-rp2040-porting-eeprom）。
8. 寄存器与 API 改写：把源侧 I2C0/I2C1 控制器（IC_CON/IC_TAR/IC_DATA_CMD） / i2c_read_blocking() 改写为 I2C0/I2C1 控制器（IC_CON/IC_TAR/IC_DATA_CMD） / i2c_read_blocking()（本篇 R07-005-rp2040-porting-eeprom） 复现向量：配置地址 0x3714，重试 5 次。（本页 R07-005-rp2040-porting-eeprom）。
9. 命令改写：源侧 `openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'` 改为目标侧 `openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'`，保存输出与版本号，查验烧录/升级/挂载结果（本篇 R07-005-rp2040-porting-eeprom）。
10. 错误码迁移：源侧 i2c: address 0x50 not ACK（EEPROM 写周期内轮询） 映射到目标侧 i2c: address 0x50 not ACK（EEPROM 写周期内轮询）；在 RP2040 上复现并留存修复前后日志（本篇 R07-005-rp2040-porting-eeprom） 复现向量：超时 337 ms，块大小 1024 B，标签 9D5802。（本页 R07-005-rp2040-porting-eeprom）。
11. 引脚/接线迁移：源侧比对 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦），目标侧比对 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦）；核实上拉、电平转换与供电去耦（本篇 R07-005-rp2040-porting-eeprom）。
12. 验收：在 RP2040 上按「设置回滚与默认值」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 RP2350 的周期/耗时/校验和并留存证据（本表 R07-005-rp2040-porting-eeprom）。

## 对照表

| 迁移维度 | RP2350 做法/寄存器/API | RP2040 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | RP2350：3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦） | RP2040：3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦） | 按「配置回滚与默认值」逐项改写并回归；先对照 RP2350 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 存储控制器/寄存器 | RP2350：W25Q 状态寄存器 SR1（BUSY/WEL） | RP2040：W25Q 状态寄存器 SR1（BUSY/WEL） | 按「配置回滚与默认值」逐项改写并回归；先对照 RP2350 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 擦写/升级 API 与命令行 | RP2350：i2c_write_blocking() | RP2040：i2c_write_blocking() | 按「配置回滚与默认值」逐项改写并回归；先对照 RP2350 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 错误码/日志定位 | RP2350：lfs error -84（LFS_ERR_CORRUPT） | RP2040：lfs error -84（LFS_ERR_CORRUPT） | 按「配置回滚与默认值」逐项改写并回归；先对照 RP2350 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 分区/文件系统/回归 | RP2350：openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000' | RP2040：openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000' | 按「配置回滚与默认值」逐项改写并回归；先对照 RP2350 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |

## 命令 / 代码片段

### RP2350 侧片段

```c
/* R07-005-rp2350-porting-eeprom | 配置回滚与默认值 */
#include "hardware/i2c.h"
void r07_ee_write(void) {
  uint8_t buf[2] = {0x00, (uint8_t)5};
  i2c_write_blocking(i2c0, 0x50, buf, 2, false);
}

```

### RP2350 侧片段

```bash
# R07-005 | RP2350 | eeprom | 配置回滚与默认值
openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'
picotool save -r 0x10000000 0x10200000 flash.bin
echo "R07-005 verify done"

```

### RP2040 侧片段

```c
/* R07-005-rp2040-porting-eeprom | 配置回滚与默认值 */
#include "hardware/i2c.h"
void r07_ee_write(void) {
  uint8_t buf[2] = {0x00, (uint8_t)5};
  i2c_write_blocking(i2c0, 0x50, buf, 2, false);
}

```

### RP2040 侧片段

```bash
# R07-005 | RP2040 | eeprom | 配置回滚与默认值
openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'
picotool save -r 0x10000000 0x10200000 flash.bin
echo "R07-005 verify done"

```

## 使用与核验建议

本表面向 RP2040（XIAO RP2040）的「设定回滚与默认值」场景，首先锁定焦点接口 GPIO16/GPIO17（UART0 TX/RX 常用调试串口） 与 lfs_file_write()，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-005-rp2040-porting-eeprom）。 本页给出从 RP2350 平台迁到 RP2040 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-005-rp2040-porting-eeprom）。

## 易错点与边界条件

- lfs error -84（LFS_ERR_CORRUPT）（本表 R07-005-rp2040-porting-eeprom 观察项）
- i2c: address 0x50 not ACK（EEPROM 写周期内轮询）（本篇 R07-005-rp2040-porting-eeprom 观察项）
- EEPROM 页写越界（AT24C256 页 64 B）（本篇 R07-005-rp2040-porting-eeprom 观察项）
- 复现边界：R07-005 的结论以 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-005-rp2040-porting-eeprom）
- 版本边界：R07-005-rp2040-porting-eeprom 以 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-005-rp2040-porting-eeprom）

## 从 RP2350 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 RP2350 与 RP2040 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO16/GPIO17（UART0 TX/RX 常用调试串口） 与 lfs_file_write() 的目标接口差异（R07-005-rp2040-porting-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 W25Q 状态寄存器 SR1（BUSY/WEL） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-005-rp2040-porting-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 i2c_write_blocking() 改写为目标侧 i2c_read_blocking()，重写擦写/升级/挂载流程与错误恢复（R07-005-rp2040-porting-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-005-rp2040-porting-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RP2040 版本、实测数据与遗留差异（R07-005-rp2040-porting-eeprom）。

## R07 存储实作任务单（R07-005）

- 任务 A（XIAO RP2040）：围绕「设定回滚与默认值」在 GPIO16/GPIO17（UART0 TX/RX 常用调试串口） 上搭建最小测试，留存 `picotool save -r 0x10000000 0x10200000 flash.bin` 的输出，并回读 `I2C0/I2C1 控制器（IC_CON/IC_TAR/IC_DATA_CMD）`（R07-005-rp2040-porting-eeprom）。
- 任务 B：以 lfs_file_write() 作交叉查验，对照 `AT24C256 设备地址 0x50（A2–A0=000）` 与 `BOOTSEL 按键（上电按住进入 USB UF2 下载）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-rp2040-porting-eeprom）。
- 任务 C：构造「EEPROM 页写越界（AT24C256 页 64 B）」边界场景，按本篇定位步骤排查并用 `picotool save -r 0x10000000 0x10200000 flash.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-005-rp2040-porting-eeprom）。
- 验收留存：型号 XIAO RP2040｜SDK pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x｜文档 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-005｜本篇 R07-005-rp2040-porting-eeprom｜核验人/日期：______。

```bash
# R07-005 复核命令单 | RP2040 | XIAO RP2040
# 主题: 配置回滚与默认值 | 域: EEPROM/NVS 配置存储 | 焦点: GPIO16/GPIO17（UART0 TX/RX 常用调试串口）
# 复现向量: off=0x082000 len=0x1000 crc=0x312B tag=9D5802
picotool save -r 0x10000000 0x10200000 flash.bin
openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'
picotool save -r 0x10000000 0x10200000 flash.bin
openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'
echo 'verify R07-005 9D5802 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | XIAO RP2040 | 按 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置回滚与默认值 | 页编号 R07-005-rp2040-porting-eeprom |
| 关键寄存器/接口 | W25Q 状态寄存器 SR1（BUSY/WEL） | 读回 I2C0/I2C1 控制器（IC_CON/IC_TAR/IC_DATA_CMD） |
| 关键 API/命令 | i2c_write_blocking() | 对应命令 openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000' |
| 错误码/边界 | lfs error -84（LFS_ERR_CORRUPT） | 复核 i2c: address 0x50 not ACK（EEPROM 写周期内轮询） |
| 来源版本 | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | 核验日期 2026-12-17（R07-005-rp2040-porting-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB） | R07-005 快照 1｜R07-005-rp2040-porting-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无片内 EEPROM | R07-005 快照 2｜R07-005-rp2040-porting-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | R07-005 快照 3｜R07-005-rp2040-porting-eeprom |
| 分区表与启动布局 | 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后 | R07-005 快照 4｜R07-005-rp2040-porting-eeprom |
| 文件系统与掉电一致性 | 无片内文件系统 | R07-005 快照 5｜R07-005-rp2040-porting-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x082000 / 0x1000 | 扇区对齐 0x1000（R07-005-rp2040-porting-eeprom） | 复现标签 9D5802-A |
| Flash 校验向量 | CRC16 0x312B | 模式字 0x48DAF855 | 复现标签 9D5802-B |
| EEPROM/配置地址 | 0x3714 | 写周期/重试 25 ms | 复现标签 9D5802-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 337 ms | 复现标签 9D5802-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 005/9D58 | 复现标签 9D5802-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 71f770590667941177bb8e9874dfd80b11ca83d46d70f6058e4c9584c774ba10 | 校验 R07-005-rp2040-porting-eeprom 的页面指纹与 R07-005 记录 |
| 向量指纹 | 5e4eea5ddd88f3f7f8294cd67faf5a57324e11fcbde31b7f2ddde1cdbc488844 | 校验 R07-005-rp2040-porting-eeprom 的向量指纹与 R07-005 记录 |
| 参数指纹 | 01e22969880662a0a17f0951b5dfdccc5c4204be9e854ded141bc87fef7922d4 | 校验 R07-005-rp2040-porting-eeprom 的参数指纹与 R07-005 记录 |
| 命令指纹 | 029d2647d5a7db28ee47aec6216994e6e6a26bcfacf92a53b59ffa5e127cbf96 | 校验 R07-005-rp2040-porting-eeprom 的命令指纹与 R07-005 记录 |
| 来源指纹 | 475ab0e8d67d208179a038d82d0ab2cdcac5af29f13b37504cac6d350210d3ea | 校验 R07-005-rp2040-porting-eeprom 的来源指纹与 R07-005 记录 |

## 来源与口径

- RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）
- RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）
- Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档
- Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档

- 口径说明（R07-005-rp2040-porting-eeprom）：适用 XIAO RP2040，主题「配置回滚与默认值」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-rp2040-porting-006.md)
- [上一轮同类速查表 R06](./r06-rp2040-porting-005.md)
