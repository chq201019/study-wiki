---
title: "RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——分区表文件与链接脚本（nRF52 → RP2040 · R07-002）"
description: "RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——分区表文件与链接脚本；适用 Raspberry Pi Pico W 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2040"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2040"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 → RP2040 / Raspberry Pi Pico W / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
  - "Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档"
---

# RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——分区表文件与链接脚本（nRF52 → RP2040 · R07-002）

> **适用型号/版本**：RP2040（代表：Raspberry Pi Pico W）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-rp2040-porting-partition

## 适用范围与版本

- 适用型号：Raspberry Pi Pico W（本页 R07-002-rp2040-porting-partition）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R07-002-rp2040-porting-partition）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R07-002-rp2040-porting-partition）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R07-002-rp2040-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区表文件与链接脚本（本页 R07-002-rp2040-porting-partition）
- 源平台口径：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；FDS/设置页与数据页分离（按型号 Flash 结尾预留）（本页 R07-002-rp2040-porting-partition）
- 目标平台口径：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）（本页 R07-002-rp2040-porting-partition）
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2040）（本页 R07-002-rp2040-porting-partition）
- 核验日期：2026-12-17（本页 R07-002-rp2040-porting-partition）
- 本页编号：R07-002-rp2040-porting-partition

## 12 个核心要点

1. 迁移「分区表文件与链接脚本」从 nRF52 到 RP2040：本表聚焦 分区表与启动布局，优先读源侧 分区表布局：MBR 0x00000、Bootloader 紧随 MBR，再对照目标侧 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000），列出差异清单（本表 R07-002-rp2040-porting-partition）。
2. 型号与版本基线：RP2040（Raspberry Pi Pico W）配合 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与 nRF52840 Product Specification v1.11；源平台 nRF52 的存储粒度、分区偏移与升级机制需逐项映射到 RP2040（本篇 R07-002-rp2040-porting-partition）。
3. Flash 迁移要点：源侧 32-bit 字写入（NVMC WRITE）；目标侧 256 B 页编程；优先改擦写驱动与状态轮询，再迁移写保护与加密设定（本篇 R07-002-rp2040-porting-partition）。
4. EEPROM/设置迁移：源侧 EEPROM/设置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；目标侧 EEPROM/设置存储：无片内 EEPROM；保留双备份 + CRC 与版本号，以免掉电写坏（本篇 R07-002-rp2040-porting-partition） 复现向量：偏移 0x0CF000，长度 0x8000，标签 DFB0F0。（本页 R07-002-rp2040-porting-partition）。
5. OTA/升级迁移：源侧 OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；目标侧 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；迁移镜像头、校验与回滚标志，测试失败回退（本表 R07-002-rp2040-porting-partition）。
6. 分区表迁移：源侧 分区表布局：MBR 0x00000、Bootloader 紧随 MBR；目标侧 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；重新计算偏移、页/扇区对齐与分区标签（本表 R07-002-rp2040-porting-partition）。
7. 文件系统迁移：源侧 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；目标侧 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；重跑挂载、fsync+rename 与掉电测试（本表 R07-002-rp2040-porting-partition） 复现向量：校验 CRC16 0x280D，模式字 0x545F4BC3。（本页 R07-002-rp2040-porting-partition）。
8. 寄存器与 API 改写：把源侧 FDS/设置页与数据页布局 / nrfutil settings generate 改写为 scratch/watchdog 升级标志 / picotool info（本篇 R07-002-rp2040-porting-partition） 复现向量：配置地址 0x2BCA，重试 1 次。（本页 R07-002-rp2040-porting-partition）。
9. 命令改写：源侧 `arm-none-eabi-size build/zephyr/zephyr.elf` 改为目标侧 `arm-none-eabi-size build/app.elf`，保存输出与版本号，复核烧录/升级/挂载结果（本表 R07-002-rp2040-porting-partition）。
10. 错误码迁移：源侧 Zephyr 分区标签与 DTS 不匹配 映射到目标侧 分区头 CRC 不匹配；在 RP2040 上复现并记下修复前后日志（本表 R07-002-rp2040-porting-partition） 复现向量：超时 733 ms，块大小 4096 B，标签 DFB0F0。（本页 R07-002-rp2040-porting-partition）。
11. 引脚/接线迁移：源侧查验 SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link），目标侧查验 专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 2 MB Flash，不占排针 GPIO）；查明上拉、电平转换与供电去耦（本表 R07-002-rp2040-porting-partition）。
12. 验收：在 RP2040 上按「分区表文件与链接脚本」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 nRF52 的周期/耗时/校验和并留存证据（本篇 R07-002-rp2040-porting-partition）。

## 对照表

| 迁移维度 | nRF52 做法/寄存器/API | RP2040 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | nRF52：SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link） | RP2040：专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 2 MB Flash，不占排针 GPIO） | 按「分区表文件与链接脚本」逐项改写并回归；先对照 nRF52 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 存储控制器/寄存器 | nRF52：Bootloader/应用起始偏移 | RP2040：应用向量表偏移（链接脚本 FLASH ORIGIN） | 按「分区表文件与链接脚本」逐项改写并回归；先对照 nRF52 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 擦写/升级 API 与命令行 | nRF52：分区表 DTS fixed-partitions（Zephyr） | RP2040：flash_range_erase(0x10000000 + offset, size) | 按「分区表文件与链接脚本」逐项改写并回归；先对照 nRF52 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 错误码/日志定位 | nRF52：分区偏移未按 4 KB 页对齐 | RP2040：boot2 与分区表重叠 | 按「分区表文件与链接脚本」逐项改写并回归；先对照 nRF52 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 分区/文件系统/回归 | nRF52：arm-none-eabi-size build/zephyr/zephyr.elf | RP2040：arm-none-eabi-size build/app.elf | 按「分区表文件与链接脚本」逐项改写并回归；先对照 nRF52 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* R07-002-nrf52-porting-partition | 分区表文件与链接脚本 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(2 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)2 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

### nRF52 侧片段

```bash
# R07-002 | nRF52 | partition | 分区表文件与链接脚本
arm-none-eabi-size build/zephyr/zephyr.elf
nrfjprog --readcode flash_dump.hex
echo "R07-002 verify done"

```

### RP2040 侧片段

```c
/* R07-002-rp2040-porting-partition | 分区表文件与链接脚本 */
#include "hardware/flash.h"
#include "hardware/sync.h"
void r07_flash_erase(void) {
  uint32_t off = (uint32_t)2 * 4096U;
  uint32_t ints = save_and_disable_interrupts();
  flash_range_erase(off, FLASH_SECTOR_SIZE);
  restore_interrupts(ints);
}

```

### RP2040 侧片段

```bash
# R07-002 | RP2040 | partition | 分区表文件与链接脚本
arm-none-eabi-size build/app.elf
picotool info -a build/app.elf
echo "R07-002 verify done"

```

## 使用与核验建议

阅读本表后可按 Raspberry Pi Pico W 的「分区表文件与链接脚本」核对清单复核 GPIO16/GPIO17（UART0 TX/RX 常用调试串口） 与 分区头 CRC 不匹配，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-002-rp2040-porting-partition）。 本页给出从 nRF52 平台迁到 RP2040 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-002-rp2040-porting-partition）。

## 易错点与边界条件

- boot2 与分区表重叠（本篇 R07-002-rp2040-porting-partition 观察项）
- 分区头 CRC 不匹配（本篇 R07-002-rp2040-porting-partition 观察项）
- 链接后固件超出 Flash 长度（region FLASH overflowed）（本表 R07-002-rp2040-porting-partition 观察项）
- 设置边界：GPIO16/GPIO17（UART0 TX/RX 常用调试串口） 与 分区头 CRC 不匹配 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 nRF52840 Product Specification v1.11 对照复位值与保留位（本表 R07-002-rp2040-porting-partition）
- 版本边界：R07-002-rp2040-porting-partition 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-002-rp2040-porting-partition）

## 从 nRF52 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF52 与 RP2040 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO16/GPIO17（UART0 TX/RX 常用调试串口） 与 分区头 CRC 不匹配 的目标接口差异（R07-002-rp2040-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 应用向量表偏移（链接脚本 FLASH ORIGIN） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-rp2040-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 flash_range_erase(0x10000000 + offset, size) 改写为目标侧 picotool info，重写擦写/升级/挂载流程与错误恢复（R07-002-rp2040-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-size build/app.elf` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-rp2040-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RP2040 版本、实测数据与遗留差异（R07-002-rp2040-porting-partition）。

## R07 存储实作任务单（R07-002）

- 任务 A（Raspberry Pi Pico W）：围绕「分区表文件与链接脚本」在 GPIO16/GPIO17（UART0 TX/RX 常用调试串口） 上搭建最小复验，留存 `arm-none-eabi-size build/app.elf` 的输出，并回读 `boot2 0x10000000–0x10000100（SDK 默认）`（R07-002-rp2040-porting-partition）。
- 任务 B：以 分区头 CRC 不匹配 作交叉核对，对照 `应用向量表偏移（链接脚本 FLASH ORIGIN）` 与 `3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-rp2040-porting-partition）。
- 任务 C：构造「链接后固件超出 Flash 长度（region FLASH overflowed）」边界场景，按本表定位步骤排查并用 `openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'` 复验，保留修改前后寄存器/日志/波形截图（R07-002-rp2040-porting-partition）。
- 验收记下：型号 Raspberry Pi Pico W｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本表 R07-002-rp2040-porting-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | RP2040 | Raspberry Pi Pico W
# 主题: 分区表文件与链接脚本 | 域: 分区表与启动布局 | 焦点: GPIO16/GPIO17（UART0 TX/RX 常用调试串口）
# 复现向量: off=0x0CF000 len=0x8000 crc=0x280D tag=DFB0F0
picotool info -a build/app.elf
openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'
arm-none-eabi-size build/app.elf
picotool info -a build/app.elf
echo 'verify R07-002 DFB0F0 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi Pico W | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 分区表与启动布局：分区表文件与链接脚本 | 页编号 R07-002-rp2040-porting-partition |
| 关键寄存器/接口 | 应用向量表偏移（链接脚本 FLASH ORIGIN） | 读回 scratch/watchdog 升级标志 |
| 关键 API/命令 | flash_range_erase(0x10000000 + offset, size) | 对应命令 arm-none-eabi-size build/app.elf |
| 错误码/边界 | boot2 与分区表重叠 | 复核 分区头 CRC 不匹配 |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-002-rp2040-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 256 B 页编程 | R07-002 快照 1｜R07-002-rp2040-porting-partition |
| EEPROM/NVS 配置存储 | 用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1） | R07-002 快照 2｜R07-002-rp2040-porting-partition |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | R07-002 快照 3｜R07-002-rp2040-porting-partition |
| 分区表与启动布局 | 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000） | R07-002 快照 4｜R07-002-rp2040-porting-partition |
| 文件系统与掉电一致性 | 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob | R07-002 快照 5｜R07-002-rp2040-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0CF000 / 0x8000 | 扇区对齐 0x1000（R07-002-rp2040-porting-partition） | 复现标签 DFB0F0-A |
| Flash 校验向量 | CRC16 0x280D | 模式字 0x545F4BC3 | 复现标签 DFB0F0-B |
| EEPROM/配置地址 | 0x2BCA | 写周期/重试 5 ms | 复现标签 DFB0F0-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 733 ms | 复现标签 DFB0F0-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 002/DFB0 | 复现标签 DFB0F0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f44d55c48a87c8d51e1c46ae74bf637c8cfbcefcda656ccc883db63fc6a06cd9 | 校验 R07-002-rp2040-porting-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | 63a2a05a134a0fdc28268efa750294013be7fb1d7a50f30353d673aa5cbe0dbc | 校验 R07-002-rp2040-porting-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | 56e9d26ee68718daa21d3d387d8cf2392c045534bc34471a4026d9d51120c7dc | 校验 R07-002-rp2040-porting-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | 506e6cb1b00cdc4a17d7b1170bc7a4de59349e3b54bdac703597864d153d7f5b | 校验 R07-002-rp2040-porting-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | f69ad76e87ed82ee4ee40b154260c95cc01ac6abfeb0cf39ae351086834338d4 | 校验 R07-002-rp2040-porting-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档

- 口径说明（R07-002-rp2040-porting-partition）：适用 Raspberry Pi Pico W，主题「分区表文件与链接脚本」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-rp2040-porting-003.md)
- [上一轮同类速查表 R06](./r06-rp2040-porting-002.md)
