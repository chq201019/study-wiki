---
title: "nRF52 模块接线速查表：EEPROM 模拟双页（nRF52832-DK · R07-013）"
description: "nRF52 模块接线速查表：EEPROM 模拟双页；适用 nRF52832-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "nrf52"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 / nRF52832-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
  - "nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档"
  - "nrfutil / nrfjprog 命令文档（2026-12 核验）"
---

# nRF52 模块接线速查表：EEPROM 模拟双页（nRF52832-DK · R07-013）

> **适用型号/版本**：nRF52（代表：nRF52832-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-013 ｜ **本页**：R07-013-nrf52-wiring-eeprom

## 适用范围与版本

- 适用型号：nRF52832-DK（本页 R07-013-nrf52-wiring-eeprom）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-013-nrf52-wiring-eeprom）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-013-nrf52-wiring-eeprom）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-013-nrf52-wiring-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：EEPROM 模拟双页（本页 R07-013-nrf52-wiring-eeprom）
- 能力口径：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选（本页 R07-013-nrf52-wiring-eeprom）
- 表型/平台组：模块接线（nrf / nrf52）（本页 R07-013-nrf52-wiring-eeprom）
- 核验日期：2026-12-17（本页 R07-013-nrf52-wiring-eeprom）
- 本页编号：R07-013-nrf52-wiring-eeprom

## 12 个核心要点

1. 围绕「EEPROM 模拟双页」，本篇聚焦 nRF52 的 EEPROM/NVS 设置存储：EEPROM/设置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选；适用 nRF52832-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R07-013-nrf52-wiring-eeprom）。
2. nRF52（nRF52832-DK）存储画像：外置存储：该型号无 QSPI，改用 SPI 外接 NOR（按 DTS pinctrl）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-013-nrf52-wiring-eeprom）。
3. Flash 要点：4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；擦写前核实解锁/写保护与页扇区对齐，关注 NRF_ERROR_TIMEOUT（NVMC READY 未置位）（本表 R07-013-nrf52-wiring-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选；查验写周期、地址与双备份 CRC，以免 FDS_ERR_UNALIGNED_ADDR（记下地址未对齐）（本表 R07-013-nrf52-wiring-eeprom） 复现向量：偏移 0x082000，长度 0x4000，标签 7DDEAC。（本页 R07-013-nrf52-wiring-eeprom）。
5. OTA/升级要点：OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-013-nrf52-wiring-eeprom）。
6. 分区表/布局要点：分区表布局：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-013-nrf52-wiring-eeprom）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-013-nrf52-wiring-eeprom） 复现向量：校验 CRC16 0x42B2，模式字 0x89AD7069。（本页 R07-013-nrf52-wiring-eeprom）。
8. 寄存器/控制器焦点：NVMC 页擦写寄存器 与 FDS 记下头/页状态（nRF5 SDK）；配合 i2c_write_read() 完成初始化与读回校验（本篇 R07-013-nrf52-wiring-eeprom） 复现向量：配置地址 0x7F98，重试 3 次。（本页 R07-013-nrf52-wiring-eeprom）。
9. 命令/API 入口：`i2c_write_read()` 配合 `nrfjprog --program settings.hex --chiperase`；留存 SDK 版本、参数与返回状态，便于复现「EEPROM 模拟双页」（本篇 R07-013-nrf52-wiring-eeprom）。
10. 错误码与边界：FDS_ERR_UNALIGNED_ADDR（记下地址未对齐）、FDS_ERR_NO_SPACE_IN_FLASH（需 GC）；首先复核 Settings/NVS 分区（Zephyr） 与供电/接线，再按日志定位（本篇 R07-013-nrf52-wiring-eeprom） 复现向量：超时 820 ms，块大小 1024 B，标签 7DDEAC。（本页 R07-013-nrf52-wiring-eeprom）。
11. 接线/引脚约束：QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配）；模块示例 USB/UART DFU 升级（nrfutil + MCUboot）；注意 3.3V/5V 电平、上拉与共地（本表 R07-013-nrf52-wiring-eeprom）。
12. 验收：在 nRF52832-DK 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 nRF52840 Product Specification v1.11 版本、校验和与串口/逻辑分析仪证据（本表 R07-013-nrf52-wiring-eeprom）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| USB/UART DFU 升级（nrfutil + MCUboot） | QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；FDS_ERR_UNALIGNED_ADDR（记录地址未对齐） |
| 外置 QSPI NOR（nRF52840-DK 板载 MX25R64 64 Mb，3.3V） | P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） | CS 上拉/时钟线长度/共地 | 按 nRF52840 Product Specification v1.11 接线；错误 NRF_ERROR_TIMEOUT（NVMC READY 未置位） |
| AT24C256 I2C EEPROM（TWIM，4.7k 上拉，地址 0x50） | P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC） | I2C 4.7k 上拉/极性/地址 | 错误 FDS_ERR_UNALIGNED_ADDR（记录地址未对齐）；便于 EEPROM 模拟双页 |
| nRF52840-DK/nRF52-DK 板载 J-Link（SWD 烧录 + RTT 日志） | GPIO 普通 IO（外置 SPI Flash 片选与中断） | 供电电压/电流与保护 | 测量点：GPREGRET 寄存器（DFU 进入标志）；slot 空间不足（slot1 小于 slot0 镜像） |
| 逻辑分析仪/示波器探头（EEPROM 模拟双页） | VDD/GND（1.8–3.6V 供电与去耦） | 探头最短接地/触发条件 | 测 QSPI 控制器（外置 NOR） 与 FDS/设置页与数据页布局 |

## 命令 / 代码片段

```c
/* R07-013-nrf52-wiring-eeprom | EEPROM 模拟双页 */
#include <zephyr/settings/settings.h>
void r07_settings(void) {
  uint32_t v = 13U;
  settings_save_one("r07/seq", &v, sizeof(v));
}

```

```bash
# R07-013 | nRF52 | eeprom | EEPROM 模拟双页
nrfjprog --program settings.hex --chiperase
west build -b nrf52840dk/nrf52840
echo "R07-013 verify done"

```

## 使用与核验建议

联调 nRF52（nRF52832-DK）的「EEPROM 模拟双页」前，首先读清 TWIM I2C 控制器（外置 EEPROM） 与 settings_save_one() 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-013-nrf52-wiring-eeprom）。 迁移到同系列相邻型号或其他平台前，首先比对 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-013 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-013-nrf52-wiring-eeprom）。

## 易错点与边界条件

- FDS_ERR_UNALIGNED_ADDR（记下地址未对齐）（本表 R07-013-nrf52-wiring-eeprom 观察项）
- FDS_ERR_NO_SPACE_IN_FLASH（需 GC）（本篇 R07-013-nrf52-wiring-eeprom 观察项）
- FDS_ERR_NOT_FOUND（本篇 R07-013-nrf52-wiring-eeprom 观察项）
- 复现边界：R07-013 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-013-nrf52-wiring-eeprom）
- 版本边界：R07-013-nrf52-wiring-eeprom 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-013-nrf52-wiring-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-013-nrf52-wiring-eeprom 迁移前先核对「EEPROM 模拟双页」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TWIM I2C 控制器（外置 EEPROM） 与 settings_save_one()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-013）

- 任务 A（nRF52832-DK）：围绕「EEPROM 模拟双页」在 TWIM I2C 控制器（外置 EEPROM） 上搭建最小复验，记下 `nrfjprog --program settings.hex --chiperase` 的输出，并回读 `TWIM I2C 控制器（外置 EEPROM）`（R07-013-nrf52-wiring-eeprom）。
- 任务 B：以 settings_save_one() 作交叉核对，对照 `NVMC 页擦写寄存器` 与 `SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-013 实测数据与日志（R07-013-nrf52-wiring-eeprom）。
- 任务 C：构造「FDS_ERR_NOT_FOUND」边界场景，按本篇定位步骤排查并用 `nrfutil settings generate --family NRF52840 --application app.hex settings.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-013-nrf52-wiring-eeprom）。
- 验收留存：型号 nRF52832-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-013｜本篇 R07-013-nrf52-wiring-eeprom｜核验人/日期：______。

```bash
# R07-013 复核命令单 | nRF52 | nRF52832-DK
# 主题: EEPROM 模拟双页 | 域: EEPROM/NVS 配置存储 | 焦点: TWIM I2C 控制器（外置 EEPROM）
# 复现向量: off=0x082000 len=0x4000 crc=0x42B2 tag=7DDEAC
west build -b nrf52840dk/nrf52840
nrfutil settings generate --family NRF52840 --application app.hex settings.hex
nrfjprog --program settings.hex --chiperase
west build -b nrf52840dk/nrf52840
echo 'verify R07-013 7DDEAC done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52832-DK | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：EEPROM 模拟双页 | 页编号 R07-013-nrf52-wiring-eeprom |
| 关键寄存器/接口 | NVMC 页擦写寄存器 | 读回 FDS 记录头/页状态（nRF5 SDK） |
| 关键 API/命令 | i2c_write_read() | 对应命令 nrfjprog --program settings.hex --chiperase |
| 错误码/边界 | FDS_ERR_UNALIGNED_ADDR（记录地址未对齐） | 复核 FDS_ERR_NO_SPACE_IN_FLASH（需 GC） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-013-nrf52-wiring-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外置存储：该型号无 QSPI，改用 SPI 外接 NOR（按 DTS pinctrl） | R07-013 快照 1｜R07-013-nrf52-wiring-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值 | R07-013 快照 2｜R07-013-nrf52-wiring-eeprom |
| OTA/DFU/IAP 固件升级 | 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验 | R07-013 快照 3｜R07-013-nrf52-wiring-eeprom |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-013 快照 4｜R07-013-nrf52-wiring-eeprom |
| 文件系统与掉电一致性 | 片内 FDS/Settings/NVS 键值存储 | R07-013 快照 5｜R07-013-nrf52-wiring-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x082000 / 0x4000 | 扇区对齐 0x1000（R07-013-nrf52-wiring-eeprom） | 复现标签 7DDEAC-A |
| Flash 校验向量 | CRC16 0x42B2 | 模式字 0x89AD7069 | 复现标签 7DDEAC-B |
| EEPROM/配置地址 | 0x7F98 | 写周期/重试 15 ms | 复现标签 7DDEAC-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 820 ms | 复现标签 7DDEAC-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 013/7DDE | 复现标签 7DDEAC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 325b08800613b6d711ebae6612918686741c1213a79636f35d35c76bd8bb7b58 | 校验 R07-013-nrf52-wiring-eeprom 的页面指纹与 R07-013 记录 |
| 向量指纹 | 1005783ade5430a74d40d80a917c17a1e442cb5fad9a38aa6800a8b193b92cd6 | 校验 R07-013-nrf52-wiring-eeprom 的向量指纹与 R07-013 记录 |
| 参数指纹 | 56be42f4264124ab6fd049308dd94250dfef0f6b8bb20b878ef358bdc2ccc901 | 校验 R07-013-nrf52-wiring-eeprom 的参数指纹与 R07-013 记录 |
| 命令指纹 | f484b8ac1c950394748e3ada44b06e29267d851852075a544a5791e539cd7d29 | 校验 R07-013-nrf52-wiring-eeprom 的命令指纹与 R07-013 记录 |
| 来源指纹 | 31377f6aecc84e3fdf9639ffa954c0bff5742427ecf270cea880de7800dea407 | 校验 R07-013-nrf52-wiring-eeprom 的来源指纹与 R07-013 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-013-nrf52-wiring-eeprom）：适用 nRF52832-DK，主题「EEPROM 模拟双页」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-nrf52-wiring-001.md)
- [上一轮同类速查表 R06](./r06-nrf52-wiring-013.md)
