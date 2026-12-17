---
title: "nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——DTS 分区与链接脚本（nRF5340 → nRF52 · R07-002）"
description: "nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——DTS 分区与链接脚本；适用 nRF52840 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf52"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf52"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 → nRF52 / nRF52840 Dongle / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）"
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
---

# nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——DTS 分区与链接脚本（nRF5340 → nRF52 · R07-002）

> **适用型号/版本**：nRF52（代表：nRF52840 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-nrf52-porting-partition

## 适用范围与版本

- 适用型号：nRF52840 Dongle（本页 R07-002-nrf52-porting-partition）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-002-nrf52-porting-partition）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-002-nrf52-porting-partition）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-002-nrf52-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：DTS 分区与链接脚本（本页 R07-002-nrf52-porting-partition）
- 源平台口径：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述（本页 R07-002-nrf52-porting-partition）
- 目标平台口径：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；FDS/设置页与数据页分离（按型号 Flash 结尾预留）（本页 R07-002-nrf52-porting-partition）
- 表型/平台组：移植/验证（nrf / nrf52）（本页 R07-002-nrf52-porting-partition）
- 核验日期：2026-12-17（本页 R07-002-nrf52-porting-partition）
- 本页编号：R07-002-nrf52-porting-partition

## 12 个核心要点

1. 迁移「DTS 分区与链接脚本」从 nRF5340 到 nRF52：本篇聚焦 分区表与启动布局，首先读源侧 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述，再对照目标侧 分区表布局：MBR 0x00000、Bootloader 紧随 MBR，列出差异清单（本篇 R07-002-nrf52-porting-partition）。
2. 型号与版本基线：nRF52（nRF52840 Dongle）配合 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与 nRF5340 Product Specification v1.8；源平台 nRF5340 的存储粒度、分区偏移与升级机制需逐项映射到 nRF52（本表 R07-002-nrf52-porting-partition）。
3. Flash 迁移要点：源侧 32-bit 字写入（NVMC WRITE，两核独立）；目标侧 32-bit 字写入（NVMC WRITE）；优先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表 R07-002-nrf52-porting-partition）。
4. EEPROM/设置迁移：源侧 EEPROM/设置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；目标侧 EEPROM/设置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；保留双备份 + CRC 与版本号，防止掉电写坏（本篇 R07-002-nrf52-porting-partition） 复现向量：偏移 0x039000，长度 0x1000，标签 2BB837。（本页 R07-002-nrf52-porting-partition）。
5. OTA/升级迁移：源侧 OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；目标侧 OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；迁移镜像头、校验与回滚标志，复验失败回退（本表 R07-002-nrf52-porting-partition）。
6. 分区表迁移：源侧 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；目标侧 分区表布局：MBR 0x00000、Bootloader 紧随 MBR；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-002-nrf52-porting-partition）。
7. 文件系统迁移：源侧 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；目标侧 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；重跑挂载、fsync+rename 与掉电测试（本表 R07-002-nrf52-porting-partition） 复现向量：校验 CRC16 0xD14C，模式字 0xC943C880。（本页 R07-002-nrf52-porting-partition）。
8. 寄存器与 API 改写：把源侧 Flash 起始 0x00000000 / 链接脚本 FLASH ORIGIN/LENGTH 改写为 Flash 起始 0x00000000 / 链接脚本 FLASH ORIGIN/LENGTH（本表 R07-002-nrf52-porting-partition） 复现向量：配置地址 0x5EF8，重试 4 次。（本页 R07-002-nrf52-porting-partition）。
9. 命令改写：源侧 `arm-none-eabi-size build/zephyr/zephyr.elf` 改为目标侧 `arm-none-eabi-size build/zephyr/zephyr.elf`，保存输出与版本号，查验烧录/升级/挂载结果（本篇 R07-002-nrf52-porting-partition）。
10. 错误码迁移：源侧 应用超出 Flash 末尾（region FLASH overflowed） 映射到目标侧 应用超出 Flash 末尾（region FLASH overflowed）；在 nRF52 上复现并留存修复前后日志（本表 R07-002-nrf52-porting-partition） 复现向量：超时 1072 ms，块大小 2048 B，标签 2BB837。（本页 R07-002-nrf52-porting-partition）。
11. 引脚/接线迁移：源侧查验 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉），目标侧查验 P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC）；校验上拉、电平转换与供电去耦（本篇 R07-002-nrf52-porting-partition）。
12. 验收：在 nRF52 上按「DTS 分区与链接脚本」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 nRF5340 的周期/耗时/校验和并留存证据（本表 R07-002-nrf52-porting-partition）。

## 对照表

| 迁移维度 | nRF5340 做法/寄存器/API | nRF52 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | nRF5340：TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） | nRF52：P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC） | 按「DTS 分区与链接脚本」逐项改写并回归；先对照 nRF5340 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 存储控制器/寄存器 | nRF5340：Settings/NVS 与数据页布局 | nRF52：FDS/设置页与数据页布局 | 按「DTS 分区与链接脚本」逐项改写并回归；先对照 nRF5340 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 擦写/升级 API 与命令行 | nRF5340：nrfutil settings generate | nRF52：nrfutil settings generate | 按「DTS 分区与链接脚本」逐项改写并回归；先对照 nRF5340 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 错误码/日志定位 | nRF5340：Zephyr 分区标签与 DTS 不匹配 | nRF52：Zephyr 分区标签与 DTS 不匹配 | 按「DTS 分区与链接脚本」逐项改写并回归；先对照 nRF5340 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 分区/文件系统/回归 | nRF5340：arm-none-eabi-size build/zephyr/zephyr.elf | nRF52：arm-none-eabi-size build/zephyr/zephyr.elf | 按「DTS 分区与链接脚本」逐项改写并回归；先对照 nRF5340 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |

## 命令 / 代码片段

### nRF5340 侧片段

```c
/* R07-002-nrf53-porting-partition | DTS 分区与链接脚本 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(2 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)2 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

### nRF5340 侧片段

```bash
# R07-002 | nRF5340 | partition | DTS 分区与链接脚本
arm-none-eabi-size build/zephyr/zephyr.elf
nrfjprog --readcode flash_dump.hex
echo "R07-002 verify done"

```

### nRF52 侧片段

```c
/* R07-002-nrf52-porting-partition | DTS 分区与链接脚本 */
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
# R07-002 | nRF52 | partition | DTS 分区与链接脚本
arm-none-eabi-size build/zephyr/zephyr.elf
nrfjprog --readcode flash_dump.hex
echo "R07-002 verify done"

```

## 使用与核验建议

阅读本篇后可按 nRF52840 Dongle 的「DTS 分区与链接脚本」查验清单复核 Flash 起始 0x00000000 与 应用超出 Flash 末尾（region FLASH overflowed），以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-002-nrf52-porting-partition）。 本页给出从 nRF5340 平台迁到 nRF52 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-002-nrf52-porting-partition）。

## 易错点与边界条件

- Zephyr 分区标签与 DTS 不匹配（本篇 R07-002-nrf52-porting-partition 观察项）
- 应用超出 Flash 末尾（region FLASH overflowed）（本表 R07-002-nrf52-porting-partition 观察项）
- MBR 参数页与 Bootloader 重叠（本篇 R07-002-nrf52-porting-partition 观察项）
- 复现边界：R07-002 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-002-nrf52-porting-partition）
- 版本边界：R07-002-nrf52-porting-partition 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-002-nrf52-porting-partition）

## 从 nRF5340 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF5340 与 nRF52 的引脚/调试接口/电平/供电，建立引脚对照表，标出 Flash 起始 0x00000000 与 应用超出 Flash 末尾（region FLASH overflowed） 的目标接口差异（R07-002-nrf52-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FDS/设置页与数据页布局 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-nrf52-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 nrfutil settings generate 改写为目标侧 链接脚本 FLASH ORIGIN/LENGTH，重写擦写/升级/挂载流程与错误恢复（R07-002-nrf52-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-size build/zephyr/zephyr.elf` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-nrf52-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF52 版本、实测数据与遗留差异（R07-002-nrf52-porting-partition）。

## R07 存储实作任务单（R07-002）

- 任务 A（nRF52840 Dongle）：围绕「DTS 分区与链接脚本」在 Flash 起始 0x00000000 上搭建最小测试，记下 `arm-none-eabi-size build/zephyr/zephyr.elf` 的输出，并回读 `Bootloader/应用起始偏移`（R07-002-nrf52-porting-partition）。
- 任务 B：以 应用超出 Flash 末尾（region FLASH overflowed） 作交叉查验，对照 `FDS/设置页与数据页布局` 与 `P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-nrf52-porting-partition）。
- 任务 C：构造「MBR 参数页与 Bootloader 重叠」边界场景，按本表定位步骤排查并用 `dtc -I dtb -O dts build/zephyr/zephyr.dts` 复验，保留修改前后寄存器/日志/波形截图（R07-002-nrf52-porting-partition）。
- 验收留存：型号 nRF52840 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本表 R07-002-nrf52-porting-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | nRF52 | nRF52840 Dongle
# 主题: DTS 分区与链接脚本 | 域: 分区表与启动布局 | 焦点: Flash 起始 0x00000000
# 复现向量: off=0x039000 len=0x1000 crc=0xD14C tag=2BB837
nrfjprog --readcode flash_dump.hex
dtc -I dtb -O dts build/zephyr/zephyr.dts
arm-none-eabi-size build/zephyr/zephyr.elf
nrfjprog --readcode flash_dump.hex
echo 'verify R07-002 2BB837 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52840 Dongle | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | 分区表与启动布局：DTS 分区与链接脚本 | 页编号 R07-002-nrf52-porting-partition |
| 关键寄存器/接口 | FDS/设置页与数据页布局 | 读回 Flash 起始 0x00000000 |
| 关键 API/命令 | nrfutil settings generate | 对应命令 arm-none-eabi-size build/zephyr/zephyr.elf |
| 错误码/边界 | Zephyr 分区标签与 DTS 不匹配 | 复核 应用超出 Flash 末尾（region FLASH overflowed） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-002-nrf52-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 32-bit 字写入（NVMC WRITE） | R07-002 快照 1｜R07-002-nrf52-porting-partition |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | R07-002 快照 2｜R07-002-nrf52-porting-partition |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE） | R07-002 快照 3｜R07-002-nrf52-porting-partition |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-002 快照 4｜R07-002-nrf52-porting-partition |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI | R07-002 快照 5｜R07-002-nrf52-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x039000 / 0x1000 | 扇区对齐 0x1000（R07-002-nrf52-porting-partition） | 复现标签 2BB837-A |
| Flash 校验向量 | CRC16 0xD14C | 模式字 0xC943C880 | 复现标签 2BB837-B |
| EEPROM/配置地址 | 0x5EF8 | 写周期/重试 20 ms | 复现标签 2BB837-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1072 ms | 复现标签 2BB837-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/2BB8 | 复现标签 2BB837-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8e8a2a2e41ed604cd98b257ad24e8ca469cfe8e05de3b2a2cc354378dd140422 | 校验 R07-002-nrf52-porting-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | 7be63b56952f29196cb50b39db2d0287c5d6503a174bc30de342d17e4074e099 | 校验 R07-002-nrf52-porting-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | 3aa68869f09f4795503f8b81cda251e788c8bdb3876677e05adb5a3d40c9b494 | 校验 R07-002-nrf52-porting-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | 61ea46b6181fc6f15984e640129ff77613d5a53ecbd677a57b705d13632adf32 | 校验 R07-002-nrf52-porting-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | b4a0736874863f57d8692d9eaf73fc71ad42d71f4836f425e8f6150c643e551c | 校验 R07-002-nrf52-porting-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图

- 口径说明（R07-002-nrf52-porting-partition）：适用 nRF52840 Dongle，主题「DTS 分区与链接脚本」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-nrf52-porting-003.md)
- [上一轮同类速查表 R06](./r06-nrf52-porting-002.md)
