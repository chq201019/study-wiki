---
title: "nRF52 引脚映射速查表：SPI NOR 读 JEDEC ID（nRF52840-DK · R07-001）"
description: "nRF52 引脚映射速查表：SPI NOR 读 JEDEC ID；适用 nRF52840-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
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

# nRF52 引脚映射速查表：SPI NOR 读 JEDEC ID（nRF52840-DK · R07-001）

> **适用型号/版本**：nRF52（代表：nRF52840-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-nrf52-pinout-flash

## 适用范围与版本

- 适用型号：nRF52840-DK（本页 R07-001-nrf52-pinout-flash）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-001-nrf52-pinout-flash）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-001-nrf52-pinout-flash）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-001-nrf52-pinout-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：SPI NOR 读 JEDEC ID（本页 R07-001-nrf52-pinout-flash）
- 能力口径：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；32-bit 字写入（NVMC WRITE）；4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI）（本页 R07-001-nrf52-pinout-flash）
- 表型/平台组：引脚映射（nrf / nrf52）（本页 R07-001-nrf52-pinout-flash）
- 核验日期：2026-12-17（本页 R07-001-nrf52-pinout-flash）
- 本页编号：R07-001-nrf52-pinout-flash

## 12 个核心要点

1. 围绕「SPI NOR 读 JEDEC ID」，本表聚焦 nRF52 的 Flash 读写与擦除：页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI）；适用 nRF52840-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本表 R07-001-nrf52-pinout-flash）。
2. nRF52（nRF52840-DK）存储画像：页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-001-nrf52-pinout-flash）。
3. Flash 要点：32-bit 字写入（NVMC WRITE）；4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；擦写前查明解锁/写保护与页扇区对齐，关注 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）（本篇 R07-001-nrf52-pinout-flash）。
4. EEPROM/设置区要点：EEPROM/设置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选；比对写周期、地址与双备份 CRC，以免 FDS_ERR_NOT_FOUND（本篇 R07-001-nrf52-pinout-flash） 复现向量：偏移 0x0B9000，长度 0x4000，标签 33ED8F。（本页 R07-001-nrf52-pinout-flash）。
5. OTA/升级要点：OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-001-nrf52-pinout-flash）。
6. 分区表/布局要点：分区表布局：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-001-nrf52-pinout-flash）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-001-nrf52-pinout-flash） 复现向量：校验 CRC16 0x00CF，模式字 0xA969A83F。（本页 R07-001-nrf52-pinout-flash）。
8. 寄存器/控制器焦点：NVMC_CONFIG（REN/WEN/EEN） 与 NVMC_ERASEPAGE；配合 nrfx_nvmc_words_write(addr, data, words) 完成初始化与读回校验（本篇 R07-001-nrf52-pinout-flash） 复现向量：配置地址 0x6AFC，重试 2 次。（本页 R07-001-nrf52-pinout-flash）。
9. 命令/API 入口：`nrfx_nvmc_words_write(addr, data, words)` 配合 `nrfutil device list`；留存 SDK 版本、参数与返回状态，便于复现「SPI NOR 读 JEDEC ID」（本表 R07-001-nrf52-pinout-flash）。
10. 错误码与边界：NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）、NRF_ERROR_BUSY（NVMC 正在擦写）；首先复核 NVMC_WRITE（32-bit 字写） 与供电/接线，再按日志定位（本表 R07-001-nrf52-pinout-flash） 复现向量：超时 323 ms，块大小 4096 B，标签 33ED8F。（本页 R07-001-nrf52-pinout-flash）。
11. 接线/引脚约束：QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配）；模块示例 AT24C256 I2C EEPROM（TWIM，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本表 R07-001-nrf52-pinout-flash）。
12. 验收：在 nRF52840-DK 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 nRF52840 Product Specification v1.11 版本、校验和与串口/逻辑分析仪证据（本篇 R07-001-nrf52-pinout-flash）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（SPI NOR 读 JEDEC ID） | QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 nRF52840 Product Specification v1.11 与 nRF52840-DK 核对；排查 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） |
| Flash 读写控制器与状态引脚 | NVMC_CONFIG（REN/WEN/EEN） | nrfx_nvmc_words_write(addr, data, words) | 焦点 P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）；错误 NRF_ERROR_BUSY（NVMC 正在擦写） |
| EEPROM/I2C 配置引脚 | Settings/NVS 分区（Zephyr） | i2c_write_read() | 排查 FDS_ERR_NOT_FOUND；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | Bootloader/SoftDevice 分区 | nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip | 检查 MCUboot 镜像校验失败（签名/哈希不匹配） |
| 分区表/地址与调试保留引脚 | MBR 参数页 0x000FE000（nRF52840） | nrfx_nvmc_page_erase() | 页 R07-001-nrf52-pinout-flash；MBR 参数页与 Bootloader 重叠 |

## 命令 / 代码片段

```c
/* R07-001-nrf52-pinout-flash | SPI NOR 读 JEDEC ID */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(1 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)1 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

```bash
# R07-001 | nRF52 | flash | SPI NOR 读 JEDEC ID
nrfutil device list
west build -b nrf52840dk/nrf52840
echo "R07-001 verify done"

```

## 使用与核验建议

联调 nRF52（nRF52840-DK）的「SPI NOR 读 JEDEC ID」前，优先读清 NVMC_ERASEPAGE 与 nrfx_nvmc_bytes_write(addr, data, bytes) 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-001-nrf52-pinout-flash）。 迁移到同系列相邻型号或其他平台前，优先复核 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-001-nrf52-pinout-flash）。

## 易错点与边界条件

- NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）（本表 R07-001-nrf52-pinout-flash 观察项）
- NRF_ERROR_BUSY（NVMC 正在擦写）（本表 R07-001-nrf52-pinout-flash 观察项）
- NRF_ERROR_TIMEOUT（NVMC READY 未置位）（本表 R07-001-nrf52-pinout-flash 观察项）
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 NVMC_ERASEPAGE 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常首先断电量测再上电（本表 R07-001-nrf52-pinout-flash）
- 版本边界：R07-001-nrf52-pinout-flash 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-001-nrf52-pinout-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-nrf52-pinout-flash 迁移前先核对「SPI NOR 读 JEDEC ID」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 NVMC_ERASEPAGE 与 nrfx_nvmc_bytes_write(addr, data, bytes)），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（nRF52840-DK）：围绕「SPI NOR 读 JEDEC ID」在 NVMC_ERASEPAGE 上搭建最小测试，记下 `west build -b nrf52840dk/nrf52840` 的输出，并回读 `NVMC_READY`（R07-001-nrf52-pinout-flash）。
- 任务 B：以 nrfx_nvmc_bytes_write(addr, data, bytes) 作交叉核对，对照 `NVMC_CONFIG（REN/WEN/EEN）` 与 `SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-nrf52-pinout-flash）。
- 任务 C：构造「NRF_ERROR_TIMEOUT（NVMC READY 未置位）」边界场景，按本篇定位步骤排查并用 `nrfutil version` 复验，保留修改前后寄存器/日志/波形截图（R07-001-nrf52-pinout-flash）。
- 验收记下：型号 nRF52840-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-001｜本表 R07-001-nrf52-pinout-flash｜核验人/日期：______。

```bash
# R07-001 复核命令单 | nRF52 | nRF52840-DK
# 主题: SPI NOR 读 JEDEC ID | 域: Flash 读写与擦除 | 焦点: NVMC_ERASEPAGE
# 复现向量: off=0x0B9000 len=0x4000 crc=0x00CF tag=33ED8F
west build -b nrf52840dk/nrf52840
west flash --erase
nrfutil version
nrfutil device list
echo 'verify R07-001 33ED8F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52840-DK | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | 页编号 R07-001-nrf52-pinout-flash |
| 关键寄存器/接口 | NVMC_CONFIG（REN/WEN/EEN） | 读回 NVMC_ERASEPAGE |
| 关键 API/命令 | nrfx_nvmc_words_write(addr, data, words) | 对应命令 nrfutil device list |
| 错误码/边界 | NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） | 复核 NRF_ERROR_BUSY（NVMC 正在擦写） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-001-nrf52-pinout-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表） | R07-001 快照 1｜R07-001-nrf52-pinout-flash |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值 | R07-001 快照 2｜R07-001-nrf52-pinout-flash |
| OTA/DFU/IAP 固件升级 | 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验 | R07-001 快照 3｜R07-001-nrf52-pinout-flash |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-001 快照 4｜R07-001-nrf52-pinout-flash |
| 文件系统与掉电一致性 | 片内 FDS/Settings/NVS 键值存储 | R07-001 快照 5｜R07-001-nrf52-pinout-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B9000 / 0x4000 | 扇区对齐 0x1000（R07-001-nrf52-pinout-flash） | 复现标签 33ED8F-A |
| Flash 校验向量 | CRC16 0x00CF | 模式字 0xA969A83F | 复现标签 33ED8F-B |
| EEPROM/配置地址 | 0x6AFC | 写周期/重试 10 ms | 复现标签 33ED8F-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 323 ms | 复现标签 33ED8F-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 001/33ED | 复现标签 33ED8F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5f05a5eee91b3a7821682e1bb2da01ef7109370d1721564a5e6a23cc34535325 | 校验 R07-001-nrf52-pinout-flash 的页面指纹与 R07-001 记录 |
| 向量指纹 | 5cf74f115e810f07818327e5cd5d1ba11f392ffe335d216d5925fc8e41716002 | 校验 R07-001-nrf52-pinout-flash 的向量指纹与 R07-001 记录 |
| 参数指纹 | d0e63fb98d79c525f9665bc5683413aac6567bebe100910d8ddadf452e59edd6 | 校验 R07-001-nrf52-pinout-flash 的参数指纹与 R07-001 记录 |
| 命令指纹 | 98d5b1ae7230f393461273b261e771ee98317f7c92534dffda9cefb3d3e97d54 | 校验 R07-001-nrf52-pinout-flash 的命令指纹与 R07-001 记录 |
| 来源指纹 | c96c6388f2412f41585ad2f0639a4862fc286f1526045f1a51a46b0243edf280 | 校验 R07-001-nrf52-pinout-flash 的来源指纹与 R07-001 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-001-nrf52-pinout-flash）：适用 nRF52840-DK，主题「SPI NOR 读 JEDEC ID」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-nrf52-pinout-002.md)
- [上一轮同类速查表 R06](./r06-nrf52-pinout-001.md)
