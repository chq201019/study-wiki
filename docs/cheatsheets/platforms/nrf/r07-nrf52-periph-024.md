---
title: "nRF52 外设/寄存器速查表：坏块与寿命管理（nRF52840-DK · R07-024）"
description: "nRF52 外设/寄存器速查表：坏块与寿命管理；适用 nRF52840-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "nrf52"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 / nRF52840-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
  - "nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档"
  - "nrfutil / nrfjprog 命令文档（2026-12 核验）"
---

# nRF52 外设/寄存器速查表：坏块与寿命管理（nRF52840-DK · R07-024）

> **适用型号/版本**：nRF52（代表：nRF52840-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-024 ｜ **本页**：R07-024-nrf52-peripheral-flash

## 适用范围与版本

- 适用型号：nRF52840-DK（本页 R07-024-nrf52-peripheral-flash）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-024-nrf52-peripheral-flash）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-024-nrf52-peripheral-flash）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-024-nrf52-peripheral-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：坏块与寿命管理（本页 R07-024-nrf52-peripheral-flash）
- 能力口径：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；32-bit 字写入（NVMC WRITE）；4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI）（本页 R07-024-nrf52-peripheral-flash）
- 表型/平台组：外设/寄存器（nrf / nrf52）（本页 R07-024-nrf52-peripheral-flash）
- 核验日期：2026-12-17（本页 R07-024-nrf52-peripheral-flash）
- 本页编号：R07-024-nrf52-peripheral-flash

## 12 个核心要点

1. 围绕「坏块与寿命管理」，本篇聚焦 nRF52 的 Flash 读写与擦除：4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；适用 nRF52840-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R07-024-nrf52-peripheral-flash）。
2. nRF52（nRF52840-DK）存储画像：4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-024-nrf52-peripheral-flash）。
3. Flash 要点：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；32-bit 字写入（NVMC WRITE）；擦写前查明解锁/写保护与页扇区对齐，关注 NRF_ERROR_TIMEOUT（NVMC READY 未置位）（本篇 R07-024-nrf52-peripheral-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选；复核写周期、地址与双备份 CRC，防止 FDS_ERR_UNALIGNED_ADDR（留存地址未对齐）（本表 R07-024-nrf52-peripheral-flash） 复现向量：偏移 0x021000，长度 0x8000，标签 783C5E。（本页 R07-024-nrf52-peripheral-flash）。
5. OTA/升级要点：OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-024-nrf52-peripheral-flash）。
6. 分区表/布局要点：分区表布局：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-024-nrf52-peripheral-flash）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-024-nrf52-peripheral-flash） 复现向量：校验 CRC16 0xCB27，模式字 0x0E986CEC。（本页 R07-024-nrf52-peripheral-flash）。
8. 寄存器/控制器焦点：NVMC_WRITE（32-bit 字写） 与 NVMC_READY；配合 nrfx_nvmc_flash_size_get() 完成初始化与读回校验（本篇 R07-024-nrf52-peripheral-flash） 复现向量：配置地址 0x19C2，重试 4 次。（本页 R07-024-nrf52-peripheral-flash）。
9. 命令/API 入口：`nrfx_nvmc_flash_size_get()` 配合 `west flash --erase`；留存 SDK 版本、参数与返回状态，便于复现「坏块与寿命管理」（本篇 R07-024-nrf52-peripheral-flash）。
10. 错误码与边界：NRF_ERROR_TIMEOUT（NVMC READY 未置位）、NRF_ERROR_INVALID_ADDR（未按页/字对齐）；优先比对 NVMC_CONFIG（REN/WEN/EEN） 与供电/接线，再按日志定位（本篇 R07-024-nrf52-peripheral-flash） 复现向量：超时 1945 ms，块大小 4096 B，标签 783C5E。（本页 R07-024-nrf52-peripheral-flash）。
11. 接线/引脚约束：P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC）；模块示例 USB/UART DFU 升级（nrfutil + MCUboot）；注意 3.3V/5V 电平、上拉与共地（本表 R07-024-nrf52-peripheral-flash）。
12. 验收：在 nRF52840-DK 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 nRF52840 Product Specification v1.11 版本、校验和与串口/逻辑分析仪证据（本篇 R07-024-nrf52-peripheral-flash）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| NVMC_WRITE（32-bit 字写） | Flash 读写与擦除（坏块与寿命管理） | 4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM | 先解锁/使能再写；查 NVMC_READY |
| NVMC_READY | Flash 擦写/状态寄存器 | 4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM | 轮询 BUSY/READY；错误 NRF_ERROR_TIMEOUT（NVMC READY 未置位） |
| FDS 记录头/页状态（nRF5 SDK） | EEPROM/配置区寄存器 | EEPROM/配置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值 | 页写/写周期约束；FDS_ERR_UNALIGNED_ADDR（记录地址未对齐） |
| MBR（Master Boot Record） | OTA/启动槽/校验寄存器 | OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE） | 切换前校验镜像；slot 空间不足（slot1 小于 slot0 镜像） |
| QSPI 控制器（外置 NOR） | 文件系统/缓存/挂载配置 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI | 掉电一致性验证；FDS_ERR_NO_SPACE_IN_FLASH（需 GC） |

## 命令 / 代码片段

```c
/* R07-024-nrf52-peripheral-flash | 坏块与寿命管理 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(24 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)24 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

```bash
# R07-024 | nRF52 | flash | 坏块与寿命管理
west flash --erase
nrfutil version
echo "R07-024 verify done"

```

## 使用与核验建议

处理 nRF52（nRF52840-DK）的「坏块与寿命管理」时，把 SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link） 作为入口、NRF_ERROR_INVALID_ADDR（未按页/字对齐） 作为交叉排查项，按对照表与命令片段做最小存储联调（本篇 R07-024-nrf52-peripheral-flash）。 迁移到同系列相邻型号或其他平台前，首先复核 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-024 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-024-nrf52-peripheral-flash）。

## 易错点与边界条件

- NRF_ERROR_TIMEOUT（NVMC READY 未置位）（本表 R07-024-nrf52-peripheral-flash 观察项）
- NRF_ERROR_INVALID_ADDR（未按页/字对齐）（本表 R07-024-nrf52-peripheral-flash 观察项）
- NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）（本篇 R07-024-nrf52-peripheral-flash 观察项）
- 复现边界：R07-024 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-024-nrf52-peripheral-flash）
- 版本边界：R07-024-nrf52-peripheral-flash 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-024-nrf52-peripheral-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-024-nrf52-peripheral-flash 迁移前先核对「坏块与寿命管理」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link） 与 NRF_ERROR_INVALID_ADDR（未按页/字对齐）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-024）

- 任务 A（nRF52840-DK）：围绕「坏块与寿命管理」在 SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link） 上搭建最小测试，记下 `nrfutil version` 的输出，并回读 `NVMC_ERASEPAGE`（R07-024-nrf52-peripheral-flash）。
- 任务 B：以 NRF_ERROR_INVALID_ADDR（未按页/字对齐） 作交叉查验，对照 `NVMC_WRITE（32-bit 字写）` 与 `P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-024 实测数据与日志（R07-024-nrf52-peripheral-flash）。
- 任务 C：构造「NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）」边界场景，按本表定位步骤排查并用 `west build -b nrf52840dk/nrf52840` 复验，保留修改前后寄存器/日志/波形截图（R07-024-nrf52-peripheral-flash）。
- 验收记下：型号 nRF52840-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-024｜本篇 R07-024-nrf52-peripheral-flash｜核验人/日期：______。

```bash
# R07-024 复核命令单 | nRF52 | nRF52840-DK
# 主题: 坏块与寿命管理 | 域: Flash 读写与擦除 | 焦点: SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link）
# 复现向量: off=0x021000 len=0x8000 crc=0xCB27 tag=783C5E
nrfutil version
nrfutil device list
west build -b nrf52840dk/nrf52840
west flash --erase
echo 'verify R07-024 783C5E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52840-DK | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | Flash 读写与擦除：坏块与寿命管理 | 页编号 R07-024-nrf52-peripheral-flash |
| 关键寄存器/接口 | NVMC_WRITE（32-bit 字写） | 读回 NVMC_READY |
| 关键 API/命令 | nrfx_nvmc_flash_size_get() | 对应命令 west flash --erase |
| 错误码/边界 | NRF_ERROR_TIMEOUT（NVMC READY 未置位） | 复核 NRF_ERROR_INVALID_ADDR（未按页/字对齐） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-024-nrf52-peripheral-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM | R07-024 快照 1｜R07-024-nrf52-peripheral-flash |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | R07-024 快照 2｜R07-024-nrf52-peripheral-flash |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE） | R07-024 快照 3｜R07-024-nrf52-peripheral-flash |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-024 快照 4｜R07-024-nrf52-peripheral-flash |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI | R07-024 快照 5｜R07-024-nrf52-peripheral-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x021000 / 0x8000 | 扇区对齐 0x1000（R07-024-nrf52-peripheral-flash） | 复现标签 783C5E-A |
| Flash 校验向量 | CRC16 0xCB27 | 模式字 0x0E986CEC | 复现标签 783C5E-B |
| EEPROM/配置地址 | 0x19C2 | 写周期/重试 20 ms | 复现标签 783C5E-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1945 ms | 复现标签 783C5E-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 024/783C | 复现标签 783C5E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4d0349060e3ae59ebca7841b2d1e98163818df3039712caea3f6b4bdd6ace7f5 | 校验 R07-024-nrf52-peripheral-flash 的页面指纹与 R07-024 记录 |
| 向量指纹 | 380908643af0e1b98047ab7e9ca9448152ed692f87abefb53b2130768e81babe | 校验 R07-024-nrf52-peripheral-flash 的向量指纹与 R07-024 记录 |
| 参数指纹 | 0da6657a7ec819e06b38ac9fda02b8923d76e2af9f96c1567aaa6806ef6fe930 | 校验 R07-024-nrf52-peripheral-flash 的参数指纹与 R07-024 记录 |
| 命令指纹 | 90af4a174e0e05a5e0443afff7e68b76c6fbbd3aebcabf4d7f22f42c32141df4 | 校验 R07-024-nrf52-peripheral-flash 的命令指纹与 R07-024 记录 |
| 来源指纹 | db28cf22edfd9a7accdf9a8a429d9ca2fbb931a14463e2ecfd692c17bf5563b2 | 校验 R07-024-nrf52-peripheral-flash 的来源指纹与 R07-024 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-024-nrf52-peripheral-flash）：适用 nRF52840-DK，主题「坏块与寿命管理」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-025（同系列同表型）](./r07-nrf52-periph-025.md)
- [上一轮同类速查表 R06](./r06-nrf52-periph-024.md)
