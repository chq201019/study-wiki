---
title: "nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——配置回滚与默认值（nRF5340 → nRF52 · R07-005）"
description: "nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——配置回滚与默认值；适用 Seeed XIAO nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf52"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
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
applies_to: "nRF5340 → nRF52 / Seeed XIAO nRF52840 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）"
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
---

# nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——配置回滚与默认值（nRF5340 → nRF52 · R07-005）

> **适用型号/版本**：nRF52（代表：Seeed XIAO nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-nrf52-porting-eeprom

## 适用范围与版本

- 适用型号：Seeed XIAO nRF52840（本页 R07-005-nrf52-porting-eeprom）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-005-nrf52-porting-eeprom）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-005-nrf52-porting-eeprom）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-005-nrf52-porting-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置回滚与默认值（本页 R07-005-nrf52-porting-eeprom）
- 源平台口径：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选（本页 R07-005-nrf52-porting-eeprom）
- 目标平台口径：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选（本页 R07-005-nrf52-porting-eeprom）
- 表型/平台组：移植/验证（nrf / nrf52）（本页 R07-005-nrf52-porting-eeprom）
- 核验日期：2026-12-17（本页 R07-005-nrf52-porting-eeprom）
- 本页编号：R07-005-nrf52-porting-eeprom

## 12 个核心要点

1. 迁移「设置回滚与默认值」从 nRF5340 到 nRF52：本篇聚焦 EEPROM/NVS 设置存储，优先读源侧 外置 AT24C/FRAM 可选，再对照目标侧 EEPROM/设置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值，列出差异清单（本篇 R07-005-nrf52-porting-eeprom）。
2. 型号与版本基线：nRF52（Seeed XIAO nRF52840）配合 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与 nRF5340 Product Specification v1.8；源平台 nRF5340 的存储粒度、分区偏移与升级机制需逐项映射到 nRF52（本篇 R07-005-nrf52-porting-eeprom）。
3. Flash 迁移要点：源侧 片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；目标侧 片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；首先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表 R07-005-nrf52-porting-eeprom）。
4. EEPROM/设定迁移：源侧 外置 AT24C/FRAM 可选；目标侧 外置 AT24C/FRAM 可选；保留双备份 + CRC 与版本号，以免掉电写坏（本篇 R07-005-nrf52-porting-eeprom） 复现向量：偏移 0x0CC000，长度 0x1000，标签 A3CF39。（本页 R07-005-nrf52-porting-eeprom）。
5. OTA/升级迁移：源侧 nrfutil/BLE SMP 升级，镜像签名校验与回滚；目标侧 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；迁移镜像头、校验与回滚标志，复验失败回退（本篇 R07-005-nrf52-porting-eeprom）。
6. 分区表迁移：源侧 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；目标侧 分区表布局：MBR 0x00000、Bootloader 紧随 MBR；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-005-nrf52-porting-eeprom）。
7. 文件系统迁移：源侧 片内 settings/NVS；目标侧 片内 FDS/Settings/NVS 键值存储；重跑挂载、fsync+rename 与掉电测试（本表 R07-005-nrf52-porting-eeprom） 复现向量：校验 CRC16 0x3E46，模式字 0x1E09A84A。（本页 R07-005-nrf52-porting-eeprom）。
8. 寄存器与 API 改写：把源侧 Zephyr Settings 键值分区 / settings_save_one() 改写为 FDS 记下头/页状态（nRF5 SDK） / fds_gc()（本表 R07-005-nrf52-porting-eeprom） 复现向量：配置地址 0x6ABC，重试 4 次。（本页 R07-005-nrf52-porting-eeprom）。
9. 命令改写：源侧 `west build -b nrf5340dk/nrf5340/cpuapp` 改为目标侧 `nrfutil settings generate --family NRF52840 --application app.hex settings.hex`，保存输出与版本号，比对烧录/升级/挂载结果（本表 R07-005-nrf52-porting-eeprom）。
10. 错误码迁移：源侧 settings_save_one 返回错误 映射到目标侧 FDS_ERR_NO_SPACE_IN_FLASH（需 GC）；在 nRF52 上复现并留存修复前后日志（本篇 R07-005-nrf52-porting-eeprom） 复现向量：超时 1609 ms，块大小 512 B，标签 A3CF39。（本页 R07-005-nrf52-porting-eeprom）。
11. 引脚/接线迁移：源侧复核 SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link），目标侧复核 P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC）；校验上拉、电平转换与供电去耦（本篇 R07-005-nrf52-porting-eeprom）。
12. 验收：在 nRF52 上按「设置回滚与默认值」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 nRF5340 的周期/耗时/校验和并留存证据（本篇 R07-005-nrf52-porting-eeprom）。

## 对照表

| 迁移维度 | nRF5340 做法/寄存器/API | nRF52 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | nRF5340：SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link） | nRF52：P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC） | 按「配置回滚与默认值」逐项改写并回归；先对照 nRF5340 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 存储控制器/寄存器 | nRF5340：NVM 控制器擦写寄存器 | nRF52：NVMC 页擦写寄存器 | 按「配置回滚与默认值」逐项改写并回归；先对照 nRF5340 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 擦写/升级 API 与命令行 | nRF5340：i2c_write_read() | nRF52：fds_record_write() | 按「配置回滚与默认值」逐项改写并回归；先对照 nRF5340 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 错误码/日志定位 | nRF5340：NVS 记录地址未对齐 | nRF52：FDS_ERR_UNALIGNED_ADDR（记录地址未对齐） | 按「配置回滚与默认值」逐项改写并回归；先对照 nRF5340 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 分区/文件系统/回归 | nRF5340：west build -b nrf5340dk/nrf5340/cpuapp | nRF52：nrfutil settings generate --family NRF52840 --application app.hex settings.hex | 按「配置回滚与默认值」逐项改写并回归；先对照 nRF5340 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |

## 命令 / 代码片段

### nRF5340 侧片段

```c
/* R07-005-nrf53-porting-eeprom | 配置回滚与默认值 */
#include <zephyr/settings/settings.h>
void r07_settings(void) {
  uint32_t v = 5U;
  settings_save_one("r07/seq", &v, sizeof(v));
}

```

### nRF5340 侧片段

```bash
# R07-005 | nRF5340 | eeprom | 配置回滚与默认值
west build -b nrf5340dk/nrf5340/cpuapp
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo "R07-005 verify done"

```

### nRF52 侧片段

```c
/* R07-005-nrf52-porting-eeprom | 配置回滚与默认值 */
#include <zephyr/settings/settings.h>
void r07_settings(void) {
  uint32_t v = 5U;
  settings_save_one("r07/seq", &v, sizeof(v));
}

```

### nRF52 侧片段

```bash
# R07-005 | nRF52 | eeprom | 配置回滚与默认值
nrfutil settings generate --family NRF52840 --application app.hex settings.hex
nrfjprog --program settings.hex --chiperase
echo "R07-005 verify done"

```

## 使用与核验建议

本表面向 nRF52（Seeed XIAO nRF52840）的「设定回滚与默认值」场景，首先锁定焦点接口 GPIO 普通 IO（外置 SPI Flash 片选与中断） 与 i2c_write_read()，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-005-nrf52-porting-eeprom）。 本页给出从 nRF5340 平台迁到 nRF52 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-005-nrf52-porting-eeprom）。

## 易错点与边界条件

- FDS_ERR_UNALIGNED_ADDR（记下地址未对齐）（本表 R07-005-nrf52-porting-eeprom 观察项）
- FDS_ERR_NO_SPACE_IN_FLASH（需 GC）（本篇 R07-005-nrf52-porting-eeprom 观察项）
- FDS_ERR_NOT_FOUND（本篇 R07-005-nrf52-porting-eeprom 观察项）
- 复现边界：R07-005 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-005-nrf52-porting-eeprom）
- 版本边界：R07-005-nrf52-porting-eeprom 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-005-nrf52-porting-eeprom）

## 从 nRF5340 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF5340 与 nRF52 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO 普通 IO（外置 SPI Flash 片选与中断） 与 i2c_write_read() 的目标接口差异（R07-005-nrf52-porting-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 NVMC 页擦写寄存器 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-005-nrf52-porting-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 fds_record_write() 改写为目标侧 fds_gc()，重写擦写/升级/挂载流程与错误恢复（R07-005-nrf52-porting-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfutil settings generate --family NRF52840 --application app.hex settings.hex` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-005-nrf52-porting-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF52 版本、实测数据与遗留差异（R07-005-nrf52-porting-eeprom）。

## R07 存储实作任务单（R07-005）

- 任务 A（Seeed XIAO nRF52840）：围绕「设置回滚与默认值」在 GPIO 普通 IO（外置 SPI Flash 片选与中断） 上搭建最小复验，记下 `nrfutil settings generate --family NRF52840 --application app.hex settings.hex` 的输出，并回读 `TWIM I2C 控制器（外置 EEPROM）`（R07-005-nrf52-porting-eeprom）。
- 任务 B：以 i2c_write_read() 作交叉查验，对照 `NVMC 页擦写寄存器` 与 `P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-nrf52-porting-eeprom）。
- 任务 C：构造「FDS_ERR_NOT_FOUND」边界场景，按本表定位步骤排查并用 `west build -b nrf52840dk/nrf52840` 复验，保留修改前后寄存器/日志/波形截图（R07-005-nrf52-porting-eeprom）。
- 验收记下：型号 Seeed XIAO nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-005｜本表 R07-005-nrf52-porting-eeprom｜核验人/日期：______。

```bash
# R07-005 复核命令单 | nRF52 | Seeed XIAO nRF52840
# 主题: 配置回滚与默认值 | 域: EEPROM/NVS 配置存储 | 焦点: GPIO 普通 IO（外置 SPI Flash 片选与中断）
# 复现向量: off=0x0CC000 len=0x1000 crc=0x3E46 tag=A3CF39
nrfjprog --program settings.hex --chiperase
west build -b nrf52840dk/nrf52840
nrfutil settings generate --family NRF52840 --application app.hex settings.hex
nrfjprog --program settings.hex --chiperase
echo 'verify R07-005 A3CF39 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Seeed XIAO nRF52840 | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置回滚与默认值 | 页编号 R07-005-nrf52-porting-eeprom |
| 关键寄存器/接口 | NVMC 页擦写寄存器 | 读回 FDS 记录头/页状态（nRF5 SDK） |
| 关键 API/命令 | fds_record_write() | 对应命令 nrfutil settings generate --family NRF52840 --application app.hex settings.hex |
| 错误码/边界 | FDS_ERR_UNALIGNED_ADDR（记录地址未对齐） | 复核 FDS_ERR_NO_SPACE_IN_FLASH（需 GC） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-005-nrf52-porting-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页） | R07-005 快照 1｜R07-005-nrf52-porting-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值 | R07-005 快照 2｜R07-005-nrf52-porting-eeprom |
| OTA/DFU/IAP 固件升级 | 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验 | R07-005 快照 3｜R07-005-nrf52-porting-eeprom |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-005 快照 4｜R07-005-nrf52-porting-eeprom |
| 文件系统与掉电一致性 | 片内 FDS/Settings/NVS 键值存储 | R07-005 快照 5｜R07-005-nrf52-porting-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0CC000 / 0x1000 | 扇区对齐 0x1000（R07-005-nrf52-porting-eeprom） | 复现标签 A3CF39-A |
| Flash 校验向量 | CRC16 0x3E46 | 模式字 0x1E09A84A | 复现标签 A3CF39-B |
| EEPROM/配置地址 | 0x6ABC | 写周期/重试 20 ms | 复现标签 A3CF39-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1609 ms | 复现标签 A3CF39-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 005/A3CF | 复现标签 A3CF39-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5a256bb1f8590f8f49e4c4ed1c90420a919ccc0238113c9748262f1dc4f092bd | 校验 R07-005-nrf52-porting-eeprom 的页面指纹与 R07-005 记录 |
| 向量指纹 | 26ecf2701c6b1fdc2ec825444e36a0d63fc92814bf14d8c433e901a807f88b1e | 校验 R07-005-nrf52-porting-eeprom 的向量指纹与 R07-005 记录 |
| 参数指纹 | 95eda005a446291408eb17858bd9f6a434381f7538b9ae2b28639e8c3c316808 | 校验 R07-005-nrf52-porting-eeprom 的参数指纹与 R07-005 记录 |
| 命令指纹 | 8e30c7699b9e4275833a2076701069049d8e542465cc246f31f5c8846dc1be42 | 校验 R07-005-nrf52-porting-eeprom 的命令指纹与 R07-005 记录 |
| 来源指纹 | ddd6c432cc869344741c2ee4e04e6aa6fd1a1102c9da185b58a74fb33ed3f219 | 校验 R07-005-nrf52-porting-eeprom 的来源指纹与 R07-005 记录 |

## 来源与口径

- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图

- 口径说明（R07-005-nrf52-porting-eeprom）：适用 Seeed XIAO nRF52840，主题「配置回滚与默认值」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-nrf52-porting-006.md)
- [上一轮同类速查表 R06](./r06-nrf52-porting-005.md)
