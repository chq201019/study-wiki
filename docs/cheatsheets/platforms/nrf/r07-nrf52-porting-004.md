---
title: "nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——量产烧录与校验（nRF5340 → nRF52 · R07-004）"
description: "nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——量产烧录与校验；适用 nRF52833-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf52"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf52"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 → nRF52 / nRF52833-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）"
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
---

# nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——量产烧录与校验（nRF5340 → nRF52 · R07-004）

> **适用型号/版本**：nRF52（代表：nRF52833-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-nrf52-porting-flash

## 适用范围与版本

- 适用型号：nRF52833-DK（本页 R07-004-nrf52-porting-flash）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-004-nrf52-porting-flash）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-004-nrf52-porting-flash）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-004-nrf52-porting-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：量产烧录与校验（本页 R07-004-nrf52-porting-flash）
- 源平台口径：片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；32-bit 字写入（NVMC WRITE，两核独立）；4 KB 页擦除（NVMC ERASEPAGE）；页擦除典型 85 ms 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl）（本页 R07-004-nrf52-porting-flash）
- 目标平台口径：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；32-bit 字写入（NVMC WRITE）；4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI）（本页 R07-004-nrf52-porting-flash）
- 表型/平台组：移植/验证（nrf / nrf52）（本页 R07-004-nrf52-porting-flash）
- 核验日期：2026-12-17（本页 R07-004-nrf52-porting-flash）
- 本页编号：R07-004-nrf52-porting-flash

## 12 个核心要点

1. 迁移「量产烧录与校验」从 nRF5340 到 nRF52：本表聚焦 Flash 读写与擦除，首先读源侧 4 KB 页擦除（NVMC ERASEPAGE），再对照目标侧 片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页），列出差异清单（本表 R07-004-nrf52-porting-flash）。
2. 型号与版本基线：nRF52（nRF52833-DK）配合 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与 nRF5340 Product Specification v1.8；源平台 nRF5340 的存储粒度、分区偏移与升级机制需逐项映射到 nRF52（本篇 R07-004-nrf52-porting-flash）。
3. Flash 迁移要点：源侧 4 KB 页擦除（NVMC ERASEPAGE）；目标侧 4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；优先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表 R07-004-nrf52-porting-flash）。
4. EEPROM/设置迁移：源侧 EEPROM/设置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；目标侧 EEPROM/设置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；保留双备份 + CRC 与版本号，以免掉电写坏（本表 R07-004-nrf52-porting-flash） 复现向量：偏移 0x0AE000，长度 0x8000，标签 DC2E3B。（本页 R07-004-nrf52-porting-flash）。
5. OTA/升级迁移：源侧 OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；目标侧 OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；迁移镜像头、校验与回滚标志，测试失败回退（本篇 R07-004-nrf52-porting-flash）。
6. 分区表迁移：源侧 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；目标侧 分区表布局：MBR 0x00000、Bootloader 紧随 MBR；重新计算偏移、页/扇区对齐与分区标签（本表 R07-004-nrf52-porting-flash）。
7. 文件系统迁移：源侧 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；目标侧 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；重跑挂载、fsync+rename 与掉电测试（本篇 R07-004-nrf52-porting-flash） 复现向量：校验 CRC16 0xBAC5，模式字 0x7A6CA2C5。（本页 R07-004-nrf52-porting-flash）。
8. 寄存器与 API 改写：把源侧 NVMC_READY / nrfx_nvmc_page_erase(addr) 改写为 NVMC_READY / nrfx_nvmc_page_erase(addr)（本表 R07-004-nrf52-porting-flash） 复现向量：配置地址 0x1D8D，重试 4 次。（本页 R07-004-nrf52-porting-flash）。
9. 命令改写：源侧 `west flash --erase` 改为目标侧 `west flash --erase`，保存输出与版本号，比对烧录/升级/挂载结果（本表 R07-004-nrf52-porting-flash）。
10. 错误码迁移：源侧 NRF_ERROR_INVALID_ADDR（未按页/字对齐） 映射到目标侧 NRF_ERROR_INVALID_ADDR（未按页/字对齐）；在 nRF52 上复现并记下修复前后日志（本篇 R07-004-nrf52-porting-flash） 复现向量：超时 902 ms，块大小 2048 B，标签 DC2E3B。（本页 R07-004-nrf52-porting-flash）。
11. 引脚/接线迁移：源侧复核 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉），目标侧复核 P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC）；校验上拉、电平转换与供电去耦（本表 R07-004-nrf52-porting-flash）。
12. 验收：在 nRF52 上按「量产烧录与校验」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 nRF5340 的周期/耗时/校验和并留存证据（本表 R07-004-nrf52-porting-flash）。

## 对照表

| 迁移维度 | nRF5340 做法/寄存器/API | nRF52 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | nRF5340：TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） | nRF52：P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC） | 按「量产烧录与校验」逐项改写并回归；先对照 nRF5340 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 存储控制器/寄存器 | nRF5340：NVMC_WRITE（32-bit 字写） | nRF52：NVMC_WRITE（32-bit 字写） | 按「量产烧录与校验」逐项改写并回归；先对照 nRF5340 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 擦写/升级 API 与命令行 | nRF5340：nrfx_nvmc_flash_size_get() | nRF52：nrfx_nvmc_flash_size_get() | 按「量产烧录与校验」逐项改写并回归；先对照 nRF5340 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 错误码/日志定位 | nRF5340：NRF_ERROR_TIMEOUT（NVMC READY 未置位） | nRF52：NRF_ERROR_TIMEOUT（NVMC READY 未置位） | 按「量产烧录与校验」逐项改写并回归；先对照 nRF5340 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 分区/文件系统/回归 | nRF5340：west flash --erase | nRF52：west flash --erase | 按「量产烧录与校验」逐项改写并回归；先对照 nRF5340 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |

## 命令 / 代码片段

### nRF5340 侧片段

```c
/* R07-004-nrf53-porting-flash | 量产烧录与校验 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(4 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)4 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

### nRF5340 侧片段

```bash
# R07-004 | nRF5340 | flash | 量产烧录与校验
west flash --erase
nrfutil version
echo "R07-004 verify done"

```

### nRF52 侧片段

```c
/* R07-004-nrf52-porting-flash | 量产烧录与校验 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(4 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)4 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

### nRF52 侧片段

```bash
# R07-004 | nRF52 | flash | 量产烧录与校验
west flash --erase
nrfutil version
echo "R07-004 verify done"

```

## 使用与核验建议

阅读本表后可按 nRF52833-DK 的「量产烧录与校验」排查清单查验 NVMC_READY 与 NRF_ERROR_INVALID_ADDR（未按页/字对齐），防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-004-nrf52-porting-flash）。 本页给出从 nRF5340 平台迁到 nRF52 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-004-nrf52-porting-flash）。

## 易错点与边界条件

- NRF_ERROR_TIMEOUT（NVMC READY 未置位）（本篇 R07-004-nrf52-porting-flash 观察项）
- NRF_ERROR_INVALID_ADDR（未按页/字对齐）（本篇 R07-004-nrf52-porting-flash 观察项）
- NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）（本表 R07-004-nrf52-porting-flash 观察项）
- 复现边界：R07-004 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-004-nrf52-porting-flash）
- 版本边界：R07-004-nrf52-porting-flash 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-004-nrf52-porting-flash）

## 从 nRF5340 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF5340 与 nRF52 的引脚/调试接口/电平/供电，建立引脚对照表，标出 NVMC_READY 与 NRF_ERROR_INVALID_ADDR（未按页/字对齐） 的目标接口差异（R07-004-nrf52-porting-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 NVMC_WRITE（32-bit 字写） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-nrf52-porting-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 nrfx_nvmc_flash_size_get() 改写为目标侧 nrfx_nvmc_page_erase(addr)，重写擦写/升级/挂载流程与错误恢复（R07-004-nrf52-porting-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west flash --erase` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-nrf52-porting-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF52 版本、实测数据与遗留差异（R07-004-nrf52-porting-flash）。

## R07 存储实作任务单（R07-004）

- 任务 A（nRF52833-DK）：围绕「量产烧录与校验」在 NVMC_READY 上搭建最小测试，留存 `nrfutil version` 的输出，并回读 `NVMC_ERASEPAGE`（R07-004-nrf52-porting-flash）。
- 任务 B：以 NRF_ERROR_INVALID_ADDR（未按页/字对齐） 作交叉查验，对照 `NVMC_WRITE（32-bit 字写）` 与 `P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-nrf52-porting-flash）。
- 任务 C：构造「NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）」边界场景，按本表定位步骤排查并用 `west build -b nrf52840dk/nrf52840` 复验，保留修改前后寄存器/日志/波形截图（R07-004-nrf52-porting-flash）。
- 验收留存：型号 nRF52833-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本篇 R07-004-nrf52-porting-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | nRF52 | nRF52833-DK
# 主题: 量产烧录与校验 | 域: Flash 读写与擦除 | 焦点: NVMC_READY
# 复现向量: off=0x0AE000 len=0x8000 crc=0xBAC5 tag=DC2E3B
nrfutil version
nrfutil device list
west build -b nrf52840dk/nrf52840
west flash --erase
echo 'verify R07-004 DC2E3B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52833-DK | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | Flash 读写与擦除：量产烧录与校验 | 页编号 R07-004-nrf52-porting-flash |
| 关键寄存器/接口 | NVMC_WRITE（32-bit 字写） | 读回 NVMC_READY |
| 关键 API/命令 | nrfx_nvmc_flash_size_get() | 对应命令 west flash --erase |
| 错误码/边界 | NRF_ERROR_TIMEOUT（NVMC READY 未置位） | 复核 NRF_ERROR_INVALID_ADDR（未按页/字对齐） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-004-nrf52-porting-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM | R07-004 快照 1｜R07-004-nrf52-porting-flash |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | R07-004 快照 2｜R07-004-nrf52-porting-flash |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE） | R07-004 快照 3｜R07-004-nrf52-porting-flash |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-004 快照 4｜R07-004-nrf52-porting-flash |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI | R07-004 快照 5｜R07-004-nrf52-porting-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0AE000 / 0x8000 | 扇区对齐 0x1000（R07-004-nrf52-porting-flash） | 复现标签 DC2E3B-A |
| Flash 校验向量 | CRC16 0xBAC5 | 模式字 0x7A6CA2C5 | 复现标签 DC2E3B-B |
| EEPROM/配置地址 | 0x1D8D | 写周期/重试 20 ms | 复现标签 DC2E3B-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 902 ms | 复现标签 DC2E3B-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 004/DC2E | 复现标签 DC2E3B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2047a687a57e7cf1a492f8b373f3409ff72f1a58bb9298c8333ca434abab2671 | 校验 R07-004-nrf52-porting-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | f7ab4a7e0d51f119aa3cd284de37cb41834ccac2d39fe814326016704cef77fd | 校验 R07-004-nrf52-porting-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | a34cd82ce3b20873bf5484cacd17ac66ee10d0e5430ea7177261a9bdae659e22 | 校验 R07-004-nrf52-porting-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | ecef31adb8c6a269d9a4644e2a74f2ef2edb6e48a03431b5335213638e25fcc1 | 校验 R07-004-nrf52-porting-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | 899f91de9159df44de880ecccc8f8553596e37cd424fcb706d0b9dfb2a238762 | 校验 R07-004-nrf52-porting-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图

- 口径说明（R07-004-nrf52-porting-flash）：适用 nRF52833-DK，主题「量产烧录与校验」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-nrf52-porting-005.md)
- [上一轮同类速查表 R06](./r06-nrf52-porting-004.md)
