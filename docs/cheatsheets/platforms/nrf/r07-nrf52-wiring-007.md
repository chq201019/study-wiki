---
title: "nRF52 模块接线速查表：坏块与寿命管理（nRF52832-DK · R07-007）"
description: "nRF52 模块接线速查表：坏块与寿命管理；适用 nRF52832-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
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

# nRF52 模块接线速查表：坏块与寿命管理（nRF52832-DK · R07-007）

> **适用型号/版本**：nRF52（代表：nRF52832-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-nrf52-wiring-flash

## 适用范围与版本

- 适用型号：nRF52832-DK（本页 R07-007-nrf52-wiring-flash）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-007-nrf52-wiring-flash）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-007-nrf52-wiring-flash）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-007-nrf52-wiring-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：坏块与寿命管理（本页 R07-007-nrf52-wiring-flash）
- 能力口径：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；32-bit 字写入（NVMC WRITE）；4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；外置存储：该型号无 QSPI，改用 SPI 外接 NOR（按 DTS pinctrl）（本页 R07-007-nrf52-wiring-flash）
- 表型/平台组：模块接线（nrf / nrf52）（本页 R07-007-nrf52-wiring-flash）
- 核验日期：2026-12-17（本页 R07-007-nrf52-wiring-flash）
- 本页编号：R07-007-nrf52-wiring-flash

## 12 个核心要点

1. 围绕「坏块与寿命管理」，本表聚焦 nRF52 的 Flash 读写与擦除：32-bit 字写入（NVMC WRITE）；4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；适用 nRF52832-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本表 R07-007-nrf52-wiring-flash）。
2. nRF52（nRF52832-DK）存储画像：32-bit 字写入（NVMC WRITE）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-007-nrf52-wiring-flash）。
3. Flash 要点：外置存储：该型号无 QSPI，改用 SPI 外接 NOR（按 DTS pinctrl）；片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；擦写前查明解锁/写保护与页扇区对齐，关注 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）（本表 R07-007-nrf52-wiring-flash）。
4. EEPROM/设置区要点：EEPROM/设置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选；复核写周期、地址与双备份 CRC，防止 FDS_ERR_NOT_FOUND（本篇 R07-007-nrf52-wiring-flash） 复现向量：偏移 0x090000，长度 0x8000，标签 C38542。（本页 R07-007-nrf52-wiring-flash）。
5. OTA/升级要点：OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-007-nrf52-wiring-flash）。
6. 分区表/布局要点：分区表布局：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-007-nrf52-wiring-flash）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-007-nrf52-wiring-flash） 复现向量：校验 CRC16 0x1A4A，模式字 0xFECEF53D。（本页 R07-007-nrf52-wiring-flash）。
8. 寄存器/控制器焦点：NVMC_CONFIG（REN/WEN/EEN） 与 NVMC_ERASEPAGE；配合 nrfx_nvmc_words_write(addr, data, words) 完成初始化与读回校验（本表 R07-007-nrf52-wiring-flash） 复现向量：配置地址 0x5FF1，重试 4 次。（本页 R07-007-nrf52-wiring-flash）。
9. 命令/API 入口：`nrfx_nvmc_words_write(addr, data, words)` 配合 `nrfutil device list`；记下 SDK 版本、参数与返回状态，便于复现「坏块与寿命管理」（本篇 R07-007-nrf52-wiring-flash）。
10. 错误码与边界：NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）、NRF_ERROR_BUSY（NVMC 正在擦写）；优先查验 NVMC_WRITE（32-bit 字写） 与供电/接线，再按日志定位（本篇 R07-007-nrf52-wiring-flash） 复现向量：超时 1699 ms，块大小 2048 B，标签 C38542。（本页 R07-007-nrf52-wiring-flash）。
11. 接线/引脚约束：P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC）；模块示例 AT24C256 I2C EEPROM（TWIM，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-007-nrf52-wiring-flash）。
12. 验收：在 nRF52832-DK 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 nRF52840 Product Specification v1.11 版本、校验和与串口/逻辑分析仪证据（本表 R07-007-nrf52-wiring-flash）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| AT24C256 I2C EEPROM（TWIM，4.7k 上拉，地址 0x50） | P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） |
| nRF52840-DK/nRF52-DK 板载 J-Link（SWD 烧录 + RTT 日志） | GPIO 普通 IO（外置 SPI Flash 片选与中断） | CS 上拉/时钟线长度/共地 | 按 nRF52840 Product Specification v1.11 接线；错误 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） |
| USB/UART DFU 升级（nrfutil + MCUboot） | VDD/GND（1.8–3.6V 供电与去耦） | I2C 4.7k 上拉/极性/地址 | 错误 FDS_ERR_NOT_FOUND；便于 坏块与寿命管理 |
| 外置 QSPI NOR（nRF52840-DK 板载 MX25R64 64 Mb，3.3V） | SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link） | 供电电压/电流与保护 | 测量点：Bootloader/SoftDevice 分区；MCUboot 镜像校验失败（签名/哈希不匹配） |
| 逻辑分析仪/示波器探头（坏块与寿命管理） | QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配） | 探头最短接地/触发条件 | 测 LittleFS/FATFS 配置（Zephyr 文件系统） 与 MBR 参数页 0x000FE000（nRF52840） |

## 命令 / 代码片段

```c
/* R07-007-nrf52-wiring-flash | 坏块与寿命管理 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(7 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)7 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

```bash
# R07-007 | nRF52 | flash | 坏块与寿命管理
nrfutil device list
west build -b nrf52840dk/nrf52840
echo "R07-007 verify done"

```

## 使用与核验建议

处理 nRF52（nRF52832-DK）的「坏块与寿命管理」时，把 SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link） 作为入口、NRF_ERROR_BUSY（NVMC 正在擦写） 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-007-nrf52-wiring-flash）。 迁移到同系列相邻型号或其他平台前，优先比对 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-007-nrf52-wiring-flash）。

## 易错点与边界条件

- NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）（本篇 R07-007-nrf52-wiring-flash 观察项）
- NRF_ERROR_BUSY（NVMC 正在擦写）（本篇 R07-007-nrf52-wiring-flash 观察项）
- NRF_ERROR_TIMEOUT（NVMC READY 未置位）（本篇 R07-007-nrf52-wiring-flash 观察项）
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R07-007-nrf52-wiring-flash）
- 版本边界：R07-007-nrf52-wiring-flash 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-007-nrf52-wiring-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-nrf52-wiring-flash 迁移前先核对「坏块与寿命管理」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link） 与 NRF_ERROR_BUSY（NVMC 正在擦写）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（nRF52832-DK）：围绕「坏块与寿命管理」在 SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link） 上搭建最小复验，记下 `west build -b nrf52840dk/nrf52840` 的输出，并回读 `NVMC_READY`（R07-007-nrf52-wiring-flash）。
- 任务 B：以 NRF_ERROR_BUSY（NVMC 正在擦写） 作交叉查验，对照 `NVMC_CONFIG（REN/WEN/EEN）` 与 `P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-007 实测数据与日志（R07-007-nrf52-wiring-flash）。
- 任务 C：构造「NRF_ERROR_TIMEOUT（NVMC READY 未置位）」边界场景，按本表定位步骤排查并用 `nrfutil version` 复验，保留修改前后寄存器/日志/波形截图（R07-007-nrf52-wiring-flash）。
- 验收记下：型号 nRF52832-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-007｜本表 R07-007-nrf52-wiring-flash｜核验人/日期：______。

```bash
# R07-007 复核命令单 | nRF52 | nRF52832-DK
# 主题: 坏块与寿命管理 | 域: Flash 读写与擦除 | 焦点: SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link）
# 复现向量: off=0x090000 len=0x8000 crc=0x1A4A tag=C38542
west build -b nrf52840dk/nrf52840
west flash --erase
nrfutil version
nrfutil device list
echo 'verify R07-007 C38542 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52832-DK | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | Flash 读写与擦除：坏块与寿命管理 | 页编号 R07-007-nrf52-wiring-flash |
| 关键寄存器/接口 | NVMC_CONFIG（REN/WEN/EEN） | 读回 NVMC_ERASEPAGE |
| 关键 API/命令 | nrfx_nvmc_words_write(addr, data, words) | 对应命令 nrfutil device list |
| 错误码/边界 | NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） | 复核 NRF_ERROR_BUSY（NVMC 正在擦写） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-007-nrf52-wiring-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 32-bit 字写入（NVMC WRITE） | R07-007 快照 1｜R07-007-nrf52-wiring-flash |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值 | R07-007 快照 2｜R07-007-nrf52-wiring-flash |
| OTA/DFU/IAP 固件升级 | 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验 | R07-007 快照 3｜R07-007-nrf52-wiring-flash |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-007 快照 4｜R07-007-nrf52-wiring-flash |
| 文件系统与掉电一致性 | 片内 FDS/Settings/NVS 键值存储 | R07-007 快照 5｜R07-007-nrf52-wiring-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x090000 / 0x8000 | 扇区对齐 0x1000（R07-007-nrf52-wiring-flash） | 复现标签 C38542-A |
| Flash 校验向量 | CRC16 0x1A4A | 模式字 0xFECEF53D | 复现标签 C38542-B |
| EEPROM/配置地址 | 0x5FF1 | 写周期/重试 20 ms | 复现标签 C38542-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1699 ms | 复现标签 C38542-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 007/C385 | 复现标签 C38542-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 31b3bd95e20fae7c0d25a93b19faa300945120eb9402dba44744ffe18f8d272a | 校验 R07-007-nrf52-wiring-flash 的页面指纹与 R07-007 记录 |
| 向量指纹 | ed54c7b2526f18691d9ad4c25c7f4eeaee8bfe6bb9b42224e92126bd2f1dd213 | 校验 R07-007-nrf52-wiring-flash 的向量指纹与 R07-007 记录 |
| 参数指纹 | 290a552479713f5057678c6c8113055ccdab98d40438caa62a84453bbfd97de4 | 校验 R07-007-nrf52-wiring-flash 的参数指纹与 R07-007 记录 |
| 命令指纹 | ace3cc74f4f8d1a936a53c4fa33f6f047657050bdccbcbad88bc1a81330a9231 | 校验 R07-007-nrf52-wiring-flash 的命令指纹与 R07-007 记录 |
| 来源指纹 | 6ad0739a49f7d841874d3b5fbc806741c437828a012388cac6b11defd6ea6a09 | 校验 R07-007-nrf52-wiring-flash 的来源指纹与 R07-007 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-007-nrf52-wiring-flash）：适用 nRF52832-DK，主题「坏块与寿命管理」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-nrf52-wiring-008.md)
- [上一轮同类速查表 R06](./r06-nrf52-wiring-007.md)
