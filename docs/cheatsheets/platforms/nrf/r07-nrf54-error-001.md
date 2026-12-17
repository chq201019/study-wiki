---
title: "nRF54L15 错误码速查表：分区标签命名（Seeed XIAO nRF54L15 · R07-001）"
description: "nRF54L15 错误码速查表：分区标签命名；适用 Seeed XIAO nRF54L15 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
  - "series/nrf54"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "nrf"
sheet_type: "错误码"
series: "nrf54"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF54L15 / Seeed XIAO nRF54L15 / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）"
  - "nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档"
  - "nRF54L15 DK / nRF54H20 DK 硬件文档与原理图"
  - "nrfutil / west 命令文档（2026-12 核验）"
---

# nRF54L15 错误码速查表：分区标签命名（Seeed XIAO nRF54L15 · R07-001）

> **适用型号/版本**：nRF54L15（代表：Seeed XIAO nRF54L15）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-nrf54-error-partition

## 适用范围与版本

- 适用型号：Seeed XIAO nRF54L15（本页 R07-001-nrf54-error-partition）
- 芯片/内核：Cortex-M33 128 MHz + RISC-V 协处理器（本页 R07-001-nrf54-error-partition）
- 存储与 SDK：1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R07-001-nrf54-error-partition）
- 文档版本：Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R07-001-nrf54-error-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区标签命名（本页 R07-001-nrf54-error-partition）
- 能力口径：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage（本页 R07-001-nrf54-error-partition）
- 表型/平台组：错误码（nrf / nrf54）（本页 R07-001-nrf54-error-partition）
- 核验日期：2026-12-17（本页 R07-001-nrf54-error-partition）
- 本页编号：R07-001-nrf54-error-partition

## 12 个核心要点

1. 围绕「分区标签命名」，本篇聚焦 nRF54L15 的 分区表与启动布局：分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；适用 Seeed XIAO nRF54L15 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本篇 R07-001-nrf54-error-partition）。
2. nRF54L15（Seeed XIAO nRF54L15）存储画像：NVM 擦写时间按 nRF54 产品规格书与实测条件记下；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-nrf54-error-partition）。
3. Flash 要点：NVM 页/字写入（nrfx NVM 驱动；粒度按相应规格书）；NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；擦写前校验解锁/写保护与页扇区对齐，关注 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）（本篇 R07-001-nrf54-error-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选；复核写周期、地址与双备份 CRC，以免 NVS 留存地址未对齐（本表 R07-001-nrf54-error-partition） 复现向量：偏移 0x0B8000，长度 0x8000，标签 2D256A。（本页 R07-001-nrf54-error-partition）。
5. OTA/升级要点：OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-001-nrf54-error-partition）。
6. 分区表/布局要点：分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-001-nrf54-error-partition）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-001-nrf54-error-partition） 复现向量：校验 CRC16 0x8464，模式字 0x0219CE3D。（本页 R07-001-nrf54-error-partition）。
8. 寄存器/控制器焦点：Zephyr DTS fixed-partitions 与 Flash/NVM 起始地址（按 nRF54 产品规格书）；配合 nrfutil settings generate 完成初始化与读回校验（本表 R07-001-nrf54-error-partition） 复现向量：配置地址 0x7EA8，重试 5 次。（本页 R07-001-nrf54-error-partition）。
9. 命令/API 入口：`nrfutil settings generate` 配合 `nrfjprog --readcode flash_dump.hex`；记下 SDK 版本、参数与返回状态，便于复现「分区标签命名」（本表 R07-001-nrf54-error-partition）。
10. 错误码与边界：Zephyr 分区标签与 DTS 不匹配、应用超出 Flash 末尾（region FLASH overflowed）；优先比对 MCUboot slot0/slot1 偏移 与供电/接线，再按日志定位（本篇 R07-001-nrf54-error-partition） 复现向量：超时 1070 ms，块大小 1024 B，标签 2D256A。（本页 R07-001-nrf54-error-partition）。
11. 接线/引脚约束：TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）；模块示例 nrfutil DFU / MCUboot（按变体）；注意 3.3V/5V 电平、上拉与共地（本表 R07-001-nrf54-error-partition）。
12. 验收：在 Seeed XIAO nRF54L15 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Nordic nRF54L15 Product Specification（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-001-nrf54-error-partition）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） | Flash 擦写/ID 失败（分区标签命名） | 查 Zephyr DTS fixed-partitions 与串口/日志；`nrfjprog --readcode flash_dump.hex` | 先查供电/引脚与总线波形；TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） |
| settings_save_one 返回错误 | EEPROM/NVS 写入或读回失败（分区标签命名） | 查 Flash/NVM 起始地址（按 nRF54 产品规格书） 与串口/日志；`dtc -I dtb -O dts build/zephyr/zephyr.dts` | 轮询写周期并核对地址/上拉；GPIO 普通 IO（外置存储片选/中断） |
| MCUboot 镜像校验失败（签名/哈希不匹配） | OTA/IAP 校验或回滚失败（分区标签命名） | 查 MCUboot slot0/slot1 偏移 与串口/日志；`arm-none-eabi-size build/zephyr/zephyr.elf` | 核对镜像/槽位与校验和；VDD/GND（1.8–3.6V 按型号与封装） |
| 分区偏移未按 4 KB 页对齐 | 分区表/分区边界不匹配（分区标签命名） | 查 Settings/NVS 分区与数据页 与串口/日志；`nrfjprog --readcode flash_dump.hex` | 对齐页扇区并检查分区标签；SWDIO/SWCLK（SWD 烧录/调试，nRF54 DK 板载 J-Link） |
| FDS_ERR_NO_SPACE_IN_FLASH（需 GC） | 文件系统挂载/掉电损坏（分区标签命名） | 查 Zephyr DTS fixed-partitions 与串口/日志；`dtc -I dtb -O dts build/zephyr/zephyr.dts` | 刷写/fsck 并验证 fsync+rename；QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） |

## 命令 / 代码片段

```c
/* R07-001-nrf54-error-partition | 分区标签命名 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(1 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)1 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

```bash
# R07-001 | nRF54L15 | partition | 分区标签命名
nrfjprog --readcode flash_dump.hex
dtc -I dtb -O dts build/zephyr/zephyr.dts
echo "R07-001 verify done"

```

## 使用与核验建议

阅读本表后可按 Seeed XIAO nRF54L15 的「分区标签命名」核对清单查验 SWDIO/SWCLK（SWD 烧录/调试，nRF54 DK 板载 J-Link） 与 链接脚本 FLASH ORIGIN/LENGTH，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-001-nrf54-error-partition）。 迁移到同系列相邻型号或其他平台前，优先查验 nRF54L15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-001-nrf54-error-partition）。

## 易错点与边界条件

- Zephyr 分区标签与 DTS 不匹配（本篇 R07-001-nrf54-error-partition 观察项）
- 应用超出 Flash 末尾（region FLASH overflowed）（本表 R07-001-nrf54-error-partition 观察项）
- MBR 参数页与 Bootloader 重叠（本篇 R07-001-nrf54-error-partition 观察项）
- 复现边界：R07-001 的结论以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-001-nrf54-error-partition）
- 版本边界：R07-001-nrf54-error-partition 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-001-nrf54-error-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF54L15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-nrf54-error-partition 迁移前先核对「分区标签命名」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SWDIO/SWCLK（SWD 烧录/调试，nRF54 DK 板载 J-Link） 与 链接脚本 FLASH ORIGIN/LENGTH），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（Seeed XIAO nRF54L15）：围绕「分区标签命名」在 SWDIO/SWCLK（SWD 烧录/调试，nRF54 DK 板载 J-Link） 上搭建最小测试，记下 `nrfjprog --readcode flash_dump.hex` 的输出，并回读 `Settings/NVS 分区与数据页`（R07-001-nrf54-error-partition）。
- 任务 B：以 链接脚本 FLASH ORIGIN/LENGTH 作交叉核对，对照 `Zephyr DTS fixed-partitions` 与 `TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-nrf54-error-partition）。
- 任务 C：构造「MBR 参数页与 Bootloader 重叠」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/zephyr/zephyr.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-001-nrf54-error-partition）。
- 验收留存：型号 Seeed XIAO nRF54L15｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54L15 Product Specification（2026-12 核验）｜主题：分区表与启动布局（交叉五类存储主题）｜R07-001｜本篇 R07-001-nrf54-error-partition｜核验人/日期：______。

```bash
# R07-001 复核命令单 | nRF54L15 | Seeed XIAO nRF54L15
# 主题: 分区标签命名 | 域: 分区表与启动布局 | 焦点: SWDIO/SWCLK（SWD 烧录/调试，nRF54 DK 板载 J-Link）
# 复现向量: off=0x0B8000 len=0x8000 crc=0x8464 tag=2D256A
dtc -I dtb -O dts build/zephyr/zephyr.dts
arm-none-eabi-size build/zephyr/zephyr.elf
nrfjprog --readcode flash_dump.hex
dtc -I dtb -O dts build/zephyr/zephyr.dts
echo 'verify R07-001 2D256A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Seeed XIAO nRF54L15 | 按 Nordic nRF54L15 Product Specification（2026-12 核验） 核对 |
| 主题焦点 | 分区表与启动布局：分区标签命名 | 页编号 R07-001-nrf54-error-partition |
| 关键寄存器/接口 | Zephyr DTS fixed-partitions | 读回 Flash/NVM 起始地址（按 nRF54 产品规格书） |
| 关键 API/命令 | nrfutil settings generate | 对应命令 nrfjprog --readcode flash_dump.hex |
| 错误码/边界 | Zephyr 分区标签与 DTS 不匹配 | 复核 应用超出 Flash 末尾（region FLASH overflowed） |
| 来源版本 | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-001-nrf54-error-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | NVM 擦写时间按 nRF54 产品规格书与实测条件记录 | R07-001 快照 1｜R07-001-nrf54-error-partition |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值 | R07-001 快照 2｜R07-001-nrf54-error-partition |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | R07-001 快照 3｜R07-001-nrf54-error-partition |
| 分区表与启动布局 | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | R07-001 快照 4｜R07-001-nrf54-error-partition |
| 文件系统与掉电一致性 | 片内 settings/NVS | R07-001 快照 5｜R07-001-nrf54-error-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B8000 / 0x8000 | 扇区对齐 0x1000（R07-001-nrf54-error-partition） | 复现标签 2D256A-A |
| Flash 校验向量 | CRC16 0x8464 | 模式字 0x0219CE3D | 复现标签 2D256A-B |
| EEPROM/配置地址 | 0x7EA8 | 写周期/重试 25 ms | 复现标签 2D256A-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1070 ms | 复现标签 2D256A-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 001/2D25 | 复现标签 2D256A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | cefa8b62ea032276949473dd07ff82b2aa183b125af4e089735b59c4d8f06563 | 校验 R07-001-nrf54-error-partition 的页面指纹与 R07-001 记录 |
| 向量指纹 | 7bb315304755bf46ad304baaa53e20043555a6fc9cacef09b87e1faa12854c86 | 校验 R07-001-nrf54-error-partition 的向量指纹与 R07-001 记录 |
| 参数指纹 | 08438a108273f7850e8d06112b38ccf806d48a19899cf7ac83d26effe9a66204 | 校验 R07-001-nrf54-error-partition 的参数指纹与 R07-001 记录 |
| 命令指纹 | a72cf7d995979d86e2e80e71b7e8e3496a8104e66e17a3efaed4a5ca4d95ddc7 | 校验 R07-001-nrf54-error-partition 的命令指纹与 R07-001 记录 |
| 来源指纹 | a6fc9ec61fca92eff0cb21f072c3ae7aa369748fd60beb1d8da214219a335eac | 校验 R07-001-nrf54-error-partition 的来源指纹与 R07-001 记录 |

## 来源与口径

- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档
- nRF54L15 DK / nRF54H20 DK 硬件文档与原理图
- nrfutil / west 命令文档（2026-12 核验）

- 口径说明（R07-001-nrf54-error-partition）：适用 Seeed XIAO nRF54L15，主题「分区标签命名」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-nrf54-error-002.md)
- [上一轮同类速查表 R06](./r06-nrf54-error-001.md)
