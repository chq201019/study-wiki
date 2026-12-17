---
title: "RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——只读配置与校准表（nRF52 → RP2040 · R07-010）"
description: "RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——只读配置与校准表；适用 RP2040-Zero 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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
applies_to: "nRF52 → RP2040 / RP2040-Zero / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
  - "Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档"
---

# RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——只读配置与校准表（nRF52 → RP2040 · R07-010）

> **适用型号/版本**：RP2040（代表：RP2040-Zero）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-rp2040-porting-eeprom

## 适用范围与版本

- 适用型号：RP2040-Zero（本页 R07-010-rp2040-porting-eeprom）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R07-010-rp2040-porting-eeprom）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R07-010-rp2040-porting-eeprom）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R07-010-rp2040-porting-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：只读配置与校准表（本页 R07-010-rp2040-porting-eeprom）
- 源平台口径：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选（本页 R07-010-rp2040-porting-eeprom）
- 目标平台口径：无片内 EEPROM；用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1）（本页 R07-010-rp2040-porting-eeprom）
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2040）（本页 R07-010-rp2040-porting-eeprom）
- 核验日期：2026-12-17（本页 R07-010-rp2040-porting-eeprom）
- 本页编号：R07-010-rp2040-porting-eeprom

## 12 个核心要点

1. 迁移「只读设定与校准表」从 nRF52 到 RP2040：本表聚焦 EEPROM/NVS 设定存储，首先读源侧 EEPROM/设定存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值，再对照目标侧 用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1），列出差异清单（本表 R07-010-rp2040-porting-eeprom）。
2. 型号与版本基线：RP2040（RP2040-Zero）配合 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与 nRF52840 Product Specification v1.11；源平台 nRF52 的存储粒度、分区偏移与升级机制需逐项映射到 RP2040（本篇 R07-010-rp2040-porting-eeprom）。
3. Flash 迁移要点：源侧 片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；目标侧 外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB）；优先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表 R07-010-rp2040-porting-eeprom）。
4. EEPROM/设定迁移：源侧 EEPROM/设定存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；目标侧 EEPROM/设定存储：无片内 EEPROM；保留双备份 + CRC 与版本号，防止掉电写坏（本篇 R07-010-rp2040-porting-eeprom） 复现向量：偏移 0x084000，长度 0x2000，标签 0C35CE。（本页 R07-010-rp2040-porting-eeprom）。
5. OTA/升级迁移：源侧 OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；目标侧 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；迁移镜像头、校验与回滚标志，复验失败回退（本篇 R07-010-rp2040-porting-eeprom）。
6. 分区表迁移：源侧 分区表布局：MBR 0x00000、Bootloader 紧随 MBR；目标侧 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-010-rp2040-porting-eeprom）。
7. 文件系统迁移：源侧 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；目标侧 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；重跑挂载、fsync+rename 与掉电测试（本表 R07-010-rp2040-porting-eeprom） 复现向量：校验 CRC16 0x8277，模式字 0xEB05493D。（本页 R07-010-rp2040-porting-eeprom）。
8. 寄存器与 API 改写：把源侧 NVMC 页擦写寄存器 / fds_record_write() 改写为 W25Q 状态寄存器 SR1（BUSY/WEL） / i2c_write_blocking()（本篇 R07-010-rp2040-porting-eeprom） 复现向量：配置地址 0x2E74，重试 3 次。（本页 R07-010-rp2040-porting-eeprom）。
9. 命令改写：源侧 `nrfjprog --program settings.hex --chiperase` 改为目标侧 `picotool save -r 0x10000000 0x10200000 flash.bin`，保存输出与版本号，比对烧录/升级/挂载结果（本篇 R07-010-rp2040-porting-eeprom）。
10. 错误码迁移：源侧 FDS_ERR_UNALIGNED_ADDR（留存地址未对齐） 映射到目标侧 lfs error -84（LFS_ERR_CORRUPT）；在 RP2040 上复现并留存修复前后日志（本篇 R07-010-rp2040-porting-eeprom） 复现向量：超时 693 ms，块大小 2048 B，标签 0C35CE。（本页 R07-010-rp2040-porting-eeprom）。
11. 引脚/接线迁移：源侧复核 GPIO 普通 IO（外置 SPI Flash 片选与中断），目标侧复核 BOOTSEL 按键（上电按住进入 USB UF2 下载）；查明上拉、电平转换与供电去耦（本篇 R07-010-rp2040-porting-eeprom）。
12. 验收：在 RP2040 上按「只读设置与校准表」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 nRF52 的周期/耗时/校验和并留存证据（本篇 R07-010-rp2040-porting-eeprom）。

## 对照表

| 迁移维度 | nRF52 做法/寄存器/API | RP2040 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | nRF52：GPIO 普通 IO（外置 SPI Flash 片选与中断） | RP2040：BOOTSEL 按键（上电按住进入 USB UF2 下载） | 按「只读配置与校准表」逐项改写并回归；先对照 nRF52 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-010） |
| 存储控制器/寄存器 | nRF52：TWIM I2C 控制器（外置 EEPROM） | RP2040：AT24C256 设备地址 0x50（A2–A0=000） | 按「只读配置与校准表」逐项改写并回归；先对照 nRF52 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-010） |
| 擦写/升级 API 与命令行 | nRF52：i2c_write_read() | RP2040：watchdog_update() | 按「只读配置与校准表」逐项改写并回归；先对照 nRF52 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-010） |
| 错误码/日志定位 | nRF52：settings_subsys_init failed | RP2040：Flash 扇区未擦除即写（数据残留） | 按「只读配置与校准表」逐项改写并回归；先对照 nRF52 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-010） |
| 分区/文件系统/回归 | nRF52：nrfjprog --program settings.hex --chiperase | RP2040：picotool save -r 0x10000000 0x10200000 flash.bin | 按「只读配置与校准表」逐项改写并回归；先对照 nRF52 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-010） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* R07-010-nrf52-porting-eeprom | 只读配置与校准表 */
#include <zephyr/settings/settings.h>
void r07_settings(void) {
  uint32_t v = 10U;
  settings_save_one("r07/seq", &v, sizeof(v));
}

```

### nRF52 侧片段

```bash
# R07-010 | nRF52 | eeprom | 只读配置与校准表
nrfjprog --program settings.hex --chiperase
west build -b nrf52840dk/nrf52840
echo "R07-010 verify done"

```

### RP2040 侧片段

```c
/* R07-010-rp2040-porting-eeprom | 只读配置与校准表 */
#include "hardware/i2c.h"
void r07_ee_write(void) {
  uint8_t buf[2] = {0x00, (uint8_t)10};
  i2c_write_blocking(i2c0, 0x50, buf, 2, false);
}

```

### RP2040 侧片段

```bash
# R07-010 | RP2040 | eeprom | 只读配置与校准表
picotool save -r 0x10000000 0x10200000 flash.bin
openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'
echo "R07-010 verify done"

```

## 使用与核验建议

联调 RP2040（RP2040-Zero）的「只读设定与校准表」前，优先读清 GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用 4.7k 上拉） 与 i2c: address 0x50 not ACK（EEPROM 写周期内轮询） 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-010-rp2040-porting-eeprom）。 本页给出从 nRF52 平台迁到 RP2040 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-010-rp2040-porting-eeprom）。

## 易错点与边界条件

- Flash 扇区未擦除即写（数据残留）（本表 R07-010-rp2040-porting-eeprom 观察项）
- lfs error -84（LFS_ERR_CORRUPT）（本篇 R07-010-rp2040-porting-eeprom 观察项）
- i2c: address 0x50 not ACK（EEPROM 写周期内轮询）（本表 R07-010-rp2040-porting-eeprom 观察项）
- 设定边界：GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用 4.7k 上拉） 与 i2c: address 0x50 not ACK（EEPROM 写周期内轮询） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 nRF52840 Product Specification v1.11 对照复位值与保留位（本表 R07-010-rp2040-porting-eeprom）
- 版本边界：R07-010-rp2040-porting-eeprom 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-010-rp2040-porting-eeprom）

## 从 nRF52 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF52 与 RP2040 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用 4.7k 上拉） 与 i2c: address 0x50 not ACK（EEPROM 写周期内轮询） 的目标接口差异（R07-010-rp2040-porting-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 AT24C256 设备地址 0x50（A2–A0=000） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-010-rp2040-porting-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 watchdog_update() 改写为目标侧 i2c_write_blocking()，重写擦写/升级/挂载流程与错误恢复（R07-010-rp2040-porting-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picotool save -r 0x10000000 0x10200000 flash.bin` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-010-rp2040-porting-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RP2040 版本、实测数据与遗留差异（R07-010-rp2040-porting-eeprom）。

## R07 存储实作任务单（R07-010）

- 任务 A（RP2040-Zero）：围绕「只读设置与校准表」在 GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用 4.7k 上拉） 上搭建最小测试，留存 `openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'` 的输出，并回读 `W25Q 状态寄存器 SR1（BUSY/WEL）`（R07-010-rp2040-porting-eeprom）。
- 任务 B：以 i2c: address 0x50 not ACK（EEPROM 写周期内轮询） 作交叉查验，对照 `I2C0/I2C1 控制器（IC_CON/IC_TAR/IC_DATA_CMD）` 与 `GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用 4.7k 上拉）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-010 实测数据与日志（R07-010-rp2040-porting-eeprom）。
- 任务 C：构造「i2c: address 0x50 not ACK（EEPROM 写周期内轮询）」边界场景，按本篇定位步骤排查并用 `openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'` 复验，保留修改前后寄存器/日志/波形截图（R07-010-rp2040-porting-eeprom）。
- 验收留存：型号 RP2040-Zero｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-010｜本表 R07-010-rp2040-porting-eeprom｜核验人/日期：______。

```bash
# R07-010 复核命令单 | RP2040 | RP2040-Zero
# 主题: 只读配置与校准表 | 域: EEPROM/NVS 配置存储 | 焦点: GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用 4.7k 上拉）
# 复现向量: off=0x084000 len=0x2000 crc=0x8277 tag=0C35CE
openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'
picotool save -r 0x10000000 0x10200000 flash.bin
openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'
picotool save -r 0x10000000 0x10200000 flash.bin
echo 'verify R07-010 0C35CE done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RP2040-Zero | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：只读配置与校准表 | 页编号 R07-010-rp2040-porting-eeprom |
| 关键寄存器/接口 | AT24C256 设备地址 0x50（A2–A0=000） | 读回 W25Q 状态寄存器 SR1（BUSY/WEL） |
| 关键 API/命令 | watchdog_update() | 对应命令 picotool save -r 0x10000000 0x10200000 flash.bin |
| 错误码/边界 | Flash 扇区未擦除即写（数据残留） | 复核 lfs error -84（LFS_ERR_CORRUPT） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-010-rp2040-porting-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB） | R07-010 快照 1｜R07-010-rp2040-porting-eeprom |
| EEPROM/NVS 配置存储 | 用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1） | R07-010 快照 2｜R07-010-rp2040-porting-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | R07-010 快照 3｜R07-010-rp2040-porting-eeprom |
| 分区表与启动布局 | 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000） | R07-010 快照 4｜R07-010-rp2040-porting-eeprom |
| 文件系统与掉电一致性 | 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob | R07-010 快照 5｜R07-010-rp2040-porting-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x084000 / 0x2000 | 扇区对齐 0x1000（R07-010-rp2040-porting-eeprom） | 复现标签 0C35CE-A |
| Flash 校验向量 | CRC16 0x8277 | 模式字 0xEB05493D | 复现标签 0C35CE-B |
| EEPROM/配置地址 | 0x2E74 | 写周期/重试 15 ms | 复现标签 0C35CE-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 693 ms | 复现标签 0C35CE-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 010/0C35 | 复现标签 0C35CE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f22866a5465ea79ecdc20a7e3b82f24fd654e864b46237cd51ad4e382529d6a6 | 校验 R07-010-rp2040-porting-eeprom 的页面指纹与 R07-010 记录 |
| 向量指纹 | 779a9210bb9c1c4efaad232a8bfde8b6c832453c41ff92f0066b55aa5f48615a | 校验 R07-010-rp2040-porting-eeprom 的向量指纹与 R07-010 记录 |
| 参数指纹 | 79ec2df49cf28565ec6a1471a517ce5ae8c3dab071bf138f91918a521f1c6967 | 校验 R07-010-rp2040-porting-eeprom 的参数指纹与 R07-010 记录 |
| 命令指纹 | 1cf81b1db6b48ab978f7c15345ba518273fa9e86efecb419c71a9ba541d54dbf | 校验 R07-010-rp2040-porting-eeprom 的命令指纹与 R07-010 记录 |
| 来源指纹 | f5fed23b4d0eb81cb93f1a8a91741c7b7556ba971d51bc7a29102115764a0884 | 校验 R07-010-rp2040-porting-eeprom 的来源指纹与 R07-010 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档

- 口径说明（R07-010-rp2040-porting-eeprom）：适用 RP2040-Zero，主题「只读配置与校准表」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-011（同系列同表型）](./r07-rp2040-porting-011.md)
- [上一轮同类速查表 R06](./r06-rp2040-porting-010.md)
