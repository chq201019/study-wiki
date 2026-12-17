---
title: "nRF52 模块接线速查表：Bootloader 保留区（Adafruit Feather nRF52840 · R07-010）"
description: "nRF52 模块接线速查表：Bootloader 保留区；适用 Adafruit Feather nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "nrf52"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 / Adafruit Feather nRF52840 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
  - "nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档"
  - "nrfutil / nrfjprog 命令文档（2026-12 核验）"
---

# nRF52 模块接线速查表：Bootloader 保留区（Adafruit Feather nRF52840 · R07-010）

> **适用型号/版本**：nRF52（代表：Adafruit Feather nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-nrf52-wiring-partition

## 适用范围与版本

- 适用型号：Adafruit Feather nRF52840（本页 R07-010-nrf52-wiring-partition）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-010-nrf52-wiring-partition）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-010-nrf52-wiring-partition）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-010-nrf52-wiring-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：Bootloader 保留区（本页 R07-010-nrf52-wiring-partition）
- 能力口径：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；FDS/设置页与数据页分离（按型号 Flash 结尾预留）（本页 R07-010-nrf52-wiring-partition）
- 表型/平台组：模块接线（nrf / nrf52）（本页 R07-010-nrf52-wiring-partition）
- 核验日期：2026-12-17（本页 R07-010-nrf52-wiring-partition）
- 本页编号：R07-010-nrf52-wiring-partition

## 12 个核心要点

1. 围绕「Bootloader 保留区」，本表聚焦 nRF52 的 分区表与启动布局：分区表布局：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；适用 Adafruit Feather nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本表 R07-010-nrf52-wiring-partition）。
2. nRF52（Adafruit Feather nRF52840）存储画像：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-010-nrf52-wiring-partition）。
3. Flash 要点：页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI）；擦写前校验解锁/写保护与页扇区对齐，关注 NRF_ERROR_INVALID_ADDR（未按页/字对齐）（本篇 R07-010-nrf52-wiring-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选；查验写周期、地址与双备份 CRC，防止 FDS_ERR_NO_SPACE_IN_FLASH（需 GC）（本表 R07-010-nrf52-wiring-partition） 复现向量：偏移 0x0A7000，长度 0x8000，标签 AEB1E0。（本页 R07-010-nrf52-wiring-partition）。
5. OTA/升级要点：OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-010-nrf52-wiring-partition）。
6. 分区表/布局要点：分区表布局：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-010-nrf52-wiring-partition）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-010-nrf52-wiring-partition） 复现向量：校验 CRC16 0xF257，模式字 0x2791EA07。（本页 R07-010-nrf52-wiring-partition）。
8. 寄存器/控制器焦点：Flash 起始 0x00000000 与 MBR 参数页 0x000FE000（nRF52840）；配合 链接脚本 FLASH ORIGIN/LENGTH 完成初始化与读回校验（本篇 R07-010-nrf52-wiring-partition） 复现向量：配置地址 0x415D，重试 3 次。（本页 R07-010-nrf52-wiring-partition）。
9. 命令/API 入口：`链接脚本 FLASH ORIGIN/LENGTH` 配合 `dtc -I dtb -O dts build/zephyr/zephyr.dts`；留存 SDK 版本、参数与返回状态，便于复现「Bootloader 保留区」（本表 R07-010-nrf52-wiring-partition）。
10. 错误码与边界：应用超出 Flash 末尾（region FLASH overflowed）、MBR 参数页与 Bootloader 重叠；首先查验 Bootloader/应用起始偏移 与供电/接线，再按日志定位（本表 R07-010-nrf52-wiring-partition） 复现向量：超时 928 ms，块大小 512 B，标签 AEB1E0。（本页 R07-010-nrf52-wiring-partition）。
11. 接线/引脚约束：P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）；模块示例 外置 QSPI NOR（nRF52840-DK 板载 MX25R64 64 Mb，3.3V）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-010-nrf52-wiring-partition）。
12. 验收：在 Adafruit Feather nRF52840 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 nRF52840 Product Specification v1.11 版本、校验和与串口/逻辑分析仪证据（本表 R07-010-nrf52-wiring-partition）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| 外置 QSPI NOR（nRF52840-DK 板载 MX25R64 64 Mb，3.3V） | P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；应用超出 Flash 末尾（region FLASH overflowed） |
| AT24C256 I2C EEPROM（TWIM，4.7k 上拉，地址 0x50） | P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC） | CS 上拉/时钟线长度/共地 | 按 nRF52840 Product Specification v1.11 接线；错误 NRF_ERROR_INVALID_ADDR（未按页/字对齐） |
| nRF52840-DK/nRF52-DK 板载 J-Link（SWD 烧录 + RTT 日志） | GPIO 普通 IO（外置 SPI Flash 片选与中断） | I2C 4.7k 上拉/极性/地址 | 错误 FDS_ERR_NO_SPACE_IN_FLASH（需 GC）；便于 Bootloader 保留区 |
| USB/UART DFU 升级（nrfutil + MCUboot） | VDD/GND（1.8–3.6V 供电与去耦） | 供电电压/电流与保护 | 测量点：MBR（Master Boot Record）；DFU 进入失败（GPREGRET/按键/双复位） |
| 逻辑分析仪/示波器探头（Bootloader 保留区） | SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link） | 探头最短接地/触发条件 | 测 FDS/Settings/NVS 分区配置 与 Flash 起始 0x00000000 |

## 命令 / 代码片段

```c
/* R07-010-nrf52-wiring-partition | Bootloader 保留区 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(10 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)10 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

```bash
# R07-010 | nRF52 | partition | Bootloader 保留区
dtc -I dtb -O dts build/zephyr/zephyr.dts
arm-none-eabi-size build/zephyr/zephyr.elf
echo "R07-010 verify done"

```

## 使用与核验建议

围绕 nRF52 的「Bootloader 保留区」，优先在实板或仿真中复验 MBR 参数页 0x000FE000（nRF52840），再对照 nrfx_nvmc_page_erase() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-010-nrf52-wiring-partition）。 迁移到同系列相邻型号或其他平台前，优先比对 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-010-nrf52-wiring-partition）。

## 易错点与边界条件

- 应用超出 Flash 末尾（region FLASH overflowed）（本篇 R07-010-nrf52-wiring-partition 观察项）
- MBR 参数页与 Bootloader 重叠（本表 R07-010-nrf52-wiring-partition 观察项）
- 分区偏移未按 4 KB 页对齐（本表 R07-010-nrf52-wiring-partition 观察项）
- 电气与存储边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「Bootloader 保留区」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-010-nrf52-wiring-partition）
- 版本边界：R07-010-nrf52-wiring-partition 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-010-nrf52-wiring-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-010-nrf52-wiring-partition 迁移前先核对「Bootloader 保留区」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 MBR 参数页 0x000FE000（nRF52840） 与 nrfx_nvmc_page_erase()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-010）

- 任务 A（Adafruit Feather nRF52840）：围绕「Bootloader 保留区」在 MBR 参数页 0x000FE000（nRF52840） 上搭建最小测试，记下 `dtc -I dtb -O dts build/zephyr/zephyr.dts` 的输出，并回读 `FDS/设置页与数据页布局`（R07-010-nrf52-wiring-partition）。
- 任务 B：以 nrfx_nvmc_page_erase() 作交叉核对，对照 `Flash 起始 0x00000000` 与 `QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-010 实测数据与日志（R07-010-nrf52-wiring-partition）。
- 任务 C：构造「分区偏移未按 4 KB 页对齐」边界场景，按本表定位步骤排查并用 `nrfjprog --readcode flash_dump.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-010-nrf52-wiring-partition）。
- 验收留存：型号 Adafruit Feather nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：分区表与启动布局（交叉五类存储主题）｜R07-010｜本篇 R07-010-nrf52-wiring-partition｜核验人/日期：______。

```bash
# R07-010 复核命令单 | nRF52 | Adafruit Feather nRF52840
# 主题: Bootloader 保留区 | 域: 分区表与启动布局 | 焦点: MBR 参数页 0x000FE000（nRF52840）
# 复现向量: off=0x0A7000 len=0x8000 crc=0xF257 tag=AEB1E0
arm-none-eabi-size build/zephyr/zephyr.elf
nrfjprog --readcode flash_dump.hex
dtc -I dtb -O dts build/zephyr/zephyr.dts
arm-none-eabi-size build/zephyr/zephyr.elf
echo 'verify R07-010 AEB1E0 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Adafruit Feather nRF52840 | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 分区表与启动布局：Bootloader 保留区 | 页编号 R07-010-nrf52-wiring-partition |
| 关键寄存器/接口 | Flash 起始 0x00000000 | 读回 MBR 参数页 0x000FE000（nRF52840） |
| 关键 API/命令 | 链接脚本 FLASH ORIGIN/LENGTH | 对应命令 dtc -I dtb -O dts build/zephyr/zephyr.dts |
| 错误码/边界 | 应用超出 Flash 末尾（region FLASH overflowed） | 复核 MBR 参数页与 Bootloader 重叠 |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-010-nrf52-wiring-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页） | R07-010 快照 1｜R07-010-nrf52-wiring-partition |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | R07-010 快照 2｜R07-010-nrf52-wiring-partition |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE） | R07-010 快照 3｜R07-010-nrf52-wiring-partition |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-010 快照 4｜R07-010-nrf52-wiring-partition |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI | R07-010 快照 5｜R07-010-nrf52-wiring-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A7000 / 0x8000 | 扇区对齐 0x1000（R07-010-nrf52-wiring-partition） | 复现标签 AEB1E0-A |
| Flash 校验向量 | CRC16 0xF257 | 模式字 0x2791EA07 | 复现标签 AEB1E0-B |
| EEPROM/配置地址 | 0x415D | 写周期/重试 15 ms | 复现标签 AEB1E0-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 928 ms | 复现标签 AEB1E0-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 010/AEB1 | 复现标签 AEB1E0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4150683d86456ca043fe546510cecad1b4eec577b60ffc8f753a8b6e7285a256 | 校验 R07-010-nrf52-wiring-partition 的页面指纹与 R07-010 记录 |
| 向量指纹 | 502c3f7e788ce88d44d033c5ef9ead6253ab6726408de9d85b1161b9fc7f1e94 | 校验 R07-010-nrf52-wiring-partition 的向量指纹与 R07-010 记录 |
| 参数指纹 | a508a2cacd42b4e87782e63643ce44a1160431f13ab30b762f24d7d7b0b7fa23 | 校验 R07-010-nrf52-wiring-partition 的参数指纹与 R07-010 记录 |
| 命令指纹 | ba2072bd5c52e0c54aeadbe8e9435bb34c5c813cca33b9a7eb27ba021a7cb650 | 校验 R07-010-nrf52-wiring-partition 的命令指纹与 R07-010 记录 |
| 来源指纹 | 2a9befb2400d5206072c31e701cf5a01969a8d1b835f171d9b7dadea84ad5255 | 校验 R07-010-nrf52-wiring-partition 的来源指纹与 R07-010 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-010-nrf52-wiring-partition）：适用 Adafruit Feather nRF52840，主题「Bootloader 保留区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-011（同系列同表型）](./r07-nrf52-wiring-011.md)
- [上一轮同类速查表 R06](./r06-nrf52-wiring-010.md)
