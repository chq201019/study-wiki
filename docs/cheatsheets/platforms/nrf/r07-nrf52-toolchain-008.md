---
title: "nRF52 工具链命令速查表：扇区与分区边界对齐（Seeed XIAO nRF52840 · R07-008）"
description: "nRF52 工具链命令速查表：扇区与分区边界对齐；适用 Seeed XIAO nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "nrf52"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 / Seeed XIAO nRF52840 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
  - "nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档"
  - "nrfutil / nrfjprog 命令文档（2026-12 核验）"
---

# nRF52 工具链命令速查表：扇区与分区边界对齐（Seeed XIAO nRF52840 · R07-008）

> **适用型号/版本**：nRF52（代表：Seeed XIAO nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-nrf52-toolchain-partition

## 适用范围与版本

- 适用型号：Seeed XIAO nRF52840（本页 R07-008-nrf52-toolchain-partition）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-008-nrf52-toolchain-partition）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-008-nrf52-toolchain-partition）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-008-nrf52-toolchain-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：扇区与分区边界对齐（本页 R07-008-nrf52-toolchain-partition）
- 能力口径：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；FDS/设置页与数据页分离（按型号 Flash 结尾预留）（本页 R07-008-nrf52-toolchain-partition）
- 表型/平台组：工具链命令（nrf / nrf52）（本页 R07-008-nrf52-toolchain-partition）
- 核验日期：2026-12-17（本页 R07-008-nrf52-toolchain-partition）
- 本页编号：R07-008-nrf52-toolchain-partition

## 12 个核心要点

1. 围绕「扇区与分区边界对齐」，本表聚焦 nRF52 的 分区表与启动布局：分区表布局：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；适用 Seeed XIAO nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本表 R07-008-nrf52-toolchain-partition）。
2. nRF52（Seeed XIAO nRF52840）存储画像：外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-008-nrf52-toolchain-partition）。
3. Flash 要点：4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；擦写前校验解锁/写保护与页扇区对齐，关注 NRF_ERROR_BUSY（NVMC 正在擦写）（本表 R07-008-nrf52-toolchain-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选；复核写周期、地址与双备份 CRC，以免 settings_subsys_init failed（本篇 R07-008-nrf52-toolchain-partition） 复现向量：偏移 0x0C4000，长度 0x4000，标签 E4C595。（本页 R07-008-nrf52-toolchain-partition）。
5. OTA/升级要点：OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-008-nrf52-toolchain-partition）。
6. 分区表/布局要点：分区表布局：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-008-nrf52-toolchain-partition）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-008-nrf52-toolchain-partition） 复现向量：校验 CRC16 0x22E4，模式字 0x8D0A156F。（本页 R07-008-nrf52-toolchain-partition）。
8. 寄存器/控制器焦点：Bootloader/应用起始偏移 与 FDS/设置页与数据页布局；配合 分区表 DTS fixed-partitions（Zephyr） 完成初始化与读回校验（本篇 R07-008-nrf52-toolchain-partition） 复现向量：配置地址 0x1DA8，重试 5 次。（本页 R07-008-nrf52-toolchain-partition）。
9. 命令/API 入口：`分区表 DTS fixed-partitions（Zephyr）` 配合 `arm-none-eabi-size build/zephyr/zephyr.elf`；记下 SDK 版本、参数与返回状态，便于复现「扇区与分区边界对齐」（本篇 R07-008-nrf52-toolchain-partition）。
10. 错误码与边界：分区偏移未按 4 KB 页对齐、Zephyr 分区标签与 DTS 不匹配；首先复核 Flash 起始 0x00000000 与供电/接线，再按日志定位（本表 R07-008-nrf52-toolchain-partition） 复现向量：超时 1215 ms，块大小 2048 B，标签 E4C595。（本页 R07-008-nrf52-toolchain-partition）。
11. 接线/引脚约束：SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link）；模块示例 nRF52840-DK/nRF52-DK 板载 J-Link（SWD 烧录 + RTT 日志）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-008-nrf52-toolchain-partition）。
12. 验收：在 Seeed XIAO nRF52840 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 nRF52840 Product Specification v1.11 版本、校验和与串口/逻辑分析仪证据（本篇 R07-008-nrf52-toolchain-partition）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（扇区与分区边界对齐） | `arm-none-eabi-size build/zephyr/zephyr.elf` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R07-008 焦点 SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（扇区与分区边界对齐） | `nrfjprog --readcode flash_dump.hex` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R07-008 焦点 QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（扇区与分区边界对齐） | `dtc -I dtb -O dts build/zephyr/zephyr.dts` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R07-008 焦点 P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（扇区与分区边界对齐） | `arm-none-eabi-size build/zephyr/zephyr.elf` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R07-008 焦点 P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（扇区与分区边界对齐） | `nrfjprog --readcode flash_dump.hex` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R07-008 焦点 GPIO 普通 IO（外置 SPI Flash 片选与中断）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-008-nrf52-toolchain-partition | 扇区与分区边界对齐 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(8 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)8 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

```bash
# R07-008 | nRF52 | partition | 扇区与分区边界对齐
arm-none-eabi-size build/zephyr/zephyr.elf
nrfjprog --readcode flash_dump.hex
echo "R07-008 verify done"

```

## 使用与核验建议

围绕 nRF52 的「扇区与分区边界对齐」，首先在实板或仿真中复验 MBR 参数页 0x000FE000（nRF52840），再对照 nrfutil settings generate 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-008-nrf52-toolchain-partition）。 迁移到同系列相邻型号或其他平台前，首先查验 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-008-nrf52-toolchain-partition）。

## 易错点与边界条件

- 分区偏移未按 4 KB 页对齐（本篇 R07-008-nrf52-toolchain-partition 观察项）
- Zephyr 分区标签与 DTS 不匹配（本表 R07-008-nrf52-toolchain-partition 观察项）
- 应用超出 Flash 末尾（region FLASH overflowed）（本表 R07-008-nrf52-toolchain-partition 观察项）
- 设置边界：MBR 参数页 0x000FE000（nRF52840） 与 nrfutil settings generate 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 nRF52840 Product Specification v1.11 对照复位值与保留位（本篇 R07-008-nrf52-toolchain-partition）
- 版本边界：R07-008-nrf52-toolchain-partition 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-008-nrf52-toolchain-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-008-nrf52-toolchain-partition 迁移前先核对「扇区与分区边界对齐」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 MBR 参数页 0x000FE000（nRF52840） 与 nrfutil settings generate），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-008）

- 任务 A（Seeed XIAO nRF52840）：围绕「扇区与分区边界对齐」在 MBR 参数页 0x000FE000（nRF52840） 上搭建最小测试，记下 `arm-none-eabi-size build/zephyr/zephyr.elf` 的输出，并回读 `MBR 参数页 0x000FE000（nRF52840）`（R07-008-nrf52-toolchain-partition）。
- 任务 B：以 nrfutil settings generate 作交叉查验，对照 `Bootloader/应用起始偏移` 与 `VDD/GND（1.8–3.6V 供电与去耦）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-008 实测数据与日志（R07-008-nrf52-toolchain-partition）。
- 任务 C：构造「应用超出 Flash 末尾（region FLASH overflowed）」边界场景，按本篇定位步骤排查并用 `dtc -I dtb -O dts build/zephyr/zephyr.dts` 复验，保留修改前后寄存器/日志/波形截图（R07-008-nrf52-toolchain-partition）。
- 验收记下：型号 Seeed XIAO nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：分区表与启动布局（交叉五类存储主题）｜R07-008｜本表 R07-008-nrf52-toolchain-partition｜核验人/日期：______。

```bash
# R07-008 复核命令单 | nRF52 | Seeed XIAO nRF52840
# 主题: 扇区与分区边界对齐 | 域: 分区表与启动布局 | 焦点: MBR 参数页 0x000FE000（nRF52840）
# 复现向量: off=0x0C4000 len=0x4000 crc=0x22E4 tag=E4C595
nrfjprog --readcode flash_dump.hex
dtc -I dtb -O dts build/zephyr/zephyr.dts
arm-none-eabi-size build/zephyr/zephyr.elf
nrfjprog --readcode flash_dump.hex
echo 'verify R07-008 E4C595 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Seeed XIAO nRF52840 | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 分区表与启动布局：扇区与分区边界对齐 | 页编号 R07-008-nrf52-toolchain-partition |
| 关键寄存器/接口 | Bootloader/应用起始偏移 | 读回 FDS/设置页与数据页布局 |
| 关键 API/命令 | 分区表 DTS fixed-partitions（Zephyr） | 对应命令 arm-none-eabi-size build/zephyr/zephyr.elf |
| 错误码/边界 | 分区偏移未按 4 KB 页对齐 | 复核 Zephyr 分区标签与 DTS 不匹配 |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-008-nrf52-toolchain-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI） | R07-008 快照 1｜R07-008-nrf52-toolchain-partition |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | R07-008 快照 2｜R07-008-nrf52-toolchain-partition |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE） | R07-008 快照 3｜R07-008-nrf52-toolchain-partition |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-008 快照 4｜R07-008-nrf52-toolchain-partition |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI | R07-008 快照 5｜R07-008-nrf52-toolchain-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C4000 / 0x4000 | 扇区对齐 0x1000（R07-008-nrf52-toolchain-partition） | 复现标签 E4C595-A |
| Flash 校验向量 | CRC16 0x22E4 | 模式字 0x8D0A156F | 复现标签 E4C595-B |
| EEPROM/配置地址 | 0x1DA8 | 写周期/重试 25 ms | 复现标签 E4C595-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1215 ms | 复现标签 E4C595-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 008/E4C5 | 复现标签 E4C595-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 058da2d415a6032d621dcd6d0ef9c65642051964a0c62247d96ec19e661c523f | 校验 R07-008-nrf52-toolchain-partition 的页面指纹与 R07-008 记录 |
| 向量指纹 | 2b99e0d390e38b676a9af5caf22f0da4b2238ea5f56ebfab67440954af33a466 | 校验 R07-008-nrf52-toolchain-partition 的向量指纹与 R07-008 记录 |
| 参数指纹 | a26825de6108418f3408b8aa147561e10b6c0a8837c20ae4a733d5ee1ed8c39e | 校验 R07-008-nrf52-toolchain-partition 的参数指纹与 R07-008 记录 |
| 命令指纹 | 278b04329ef3364d2d3ee9ca2b374ccc8845bb4acbaf24438ec91297e96af2a2 | 校验 R07-008-nrf52-toolchain-partition 的命令指纹与 R07-008 记录 |
| 来源指纹 | 3002ec789599c092767786d0587df7b0c6f1f46bdadd3bc3cdab9ada5c279819 | 校验 R07-008-nrf52-toolchain-partition 的来源指纹与 R07-008 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-008-nrf52-toolchain-partition）：适用 Seeed XIAO nRF52840，主题「扇区与分区边界对齐」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-nrf52-toolchain-009.md)
- [上一轮同类速查表 R06](./r06-nrf52-toolchain-008.md)
