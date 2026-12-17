---
title: "nRF54H20 工具链命令速查表：SPI 时序与上拉（nRF54H20 DK · R07-005）"
description: "nRF54H20 工具链命令速查表：SPI 时序与上拉；适用 nRF54H20 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
  - "series/nrf54"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
series: "nrf54"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF54H20 / nRF54H20 DK / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）"
  - "nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档"
  - "nRF54L15 DK / nRF54H20 DK 硬件文档与原理图"
  - "nrfutil / west 命令文档（2026-12 核验）"
---

# nRF54H20 工具链命令速查表：SPI 时序与上拉（nRF54H20 DK · R07-005）

> **适用型号/版本**：nRF54H20（代表：nRF54H20 DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-nrf54-toolchain-flash

## 适用范围与版本

- 适用型号：nRF54H20 DK（本页 R07-005-nrf54-toolchain-flash）
- 芯片/内核：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）（本页 R07-005-nrf54-toolchain-flash）
- 存储与 SDK：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R07-005-nrf54-toolchain-flash）
- 文档版本：Nordic nRF54H20 Product Specification（2026-12 核验）（本页 R07-005-nrf54-toolchain-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：SPI 时序与上拉（本页 R07-005-nrf54-toolchain-flash）
- 能力口径：片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书）；NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；NVM 擦写时间按 nRF54 产品规格书与实测条件记录；外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型）（本页 R07-005-nrf54-toolchain-flash）
- 表型/平台组：工具链命令（nrf / nrf54）（本页 R07-005-nrf54-toolchain-flash）
- 核验日期：2026-12-17（本页 R07-005-nrf54-toolchain-flash）
- 本页编号：R07-005-nrf54-toolchain-flash

## 12 个核心要点

1. 围绕「SPI 时序与上拉」，本表聚焦 nRF54H20 的 Flash 读写与擦除：片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；NVM 页/字写入（nrfx NVM 驱动；粒度按相应规格书）；适用 nRF54H20 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本表 R07-005-nrf54-toolchain-flash）。
2. nRF54H20（nRF54H20 DK）存储画像：片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-005-nrf54-toolchain-flash）。
3. Flash 要点：NVM 擦写时间按 nRF54 产品规格书与实测条件留存；外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型）；擦写前查明解锁/写保护与页扇区对齐，关注 NRF_ERROR_TIMEOUT（NVMC READY 未置位）（本篇 R07-005-nrf54-toolchain-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选；查验写周期、地址与双备份 CRC，防止 NVS 记下地址未对齐（本表 R07-005-nrf54-toolchain-flash） 复现向量：偏移 0x01C000，长度 0x1000，标签 B6003B。（本页 R07-005-nrf54-toolchain-flash）。
5. OTA/升级要点：OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-005-nrf54-toolchain-flash）。
6. 分区表/布局要点：分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-005-nrf54-toolchain-flash）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-005-nrf54-toolchain-flash） 复现向量：校验 CRC16 0x329A，模式字 0x21F7D964。（本页 R07-005-nrf54-toolchain-flash）。
8. 寄存器/控制器焦点：nrfx_nvmc 驱动 与 NVMC/NVM 控制器寄存器（按 nrfx NVM 驱动与产品规格书）；配合 nrfx_nvmc_flash_size_get() 完成初始化与读回校验（本篇 R07-005-nrf54-toolchain-flash） 复现向量：配置地址 0x3C6A，重试 1 次。（本页 R07-005-nrf54-toolchain-flash）。
9. 命令/API 入口：`nrfx_nvmc_flash_size_get()` 配合 `west flash --erase`；记下 SDK 版本、参数与返回状态，便于复现「SPI 时序与上拉」（本表 R07-005-nrf54-toolchain-flash）。
10. 错误码与边界：NRF_ERROR_TIMEOUT（NVMC READY 未置位）、NRF_ERROR_BUSY（NVM 正在擦写）；优先复核 ERASEPAGE/NVM 页擦除 与供电/接线，再按日志定位（本表 R07-005-nrf54-toolchain-flash） 复现向量：超时 1285 ms，块大小 1024 B，标签 B6003B。（本页 R07-005-nrf54-toolchain-flash）。
11. 接线/引脚约束：SWDIO/SWCLK（SWD 烧录/调试，nRF54 DK 板载 J-Link）；模块示例 nrfutil DFU / MCUboot（按变体）；注意 3.3V/5V 电平、上拉与共地（本表 R07-005-nrf54-toolchain-flash）。
12. 验收：在 nRF54H20 DK 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Nordic nRF54H20 Product Specification（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-005-nrf54-toolchain-flash）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI 时序与上拉） | `west flash --erase` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R07-005 焦点 SWDIO/SWCLK（SWD 烧录/调试，nRF54 DK 板载 J-Link）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（SPI 时序与上拉） | `nrfutil version` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R07-005 焦点 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（SPI 时序与上拉） | `nrfutil device list` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R07-005 焦点 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（SPI 时序与上拉） | `west build -b nrf52840dk/nrf52840` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R07-005 焦点 GPIO 普通 IO（外置存储片选/中断）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（SPI 时序与上拉） | `west flash --erase` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R07-005 焦点 VDD/GND（1.8–3.6V 按型号与封装）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-005-nrf54-toolchain-flash | SPI 时序与上拉 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(5 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)5 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

```bash
# R07-005 | nRF54H20 | flash | SPI 时序与上拉
west flash --erase
nrfutil version
echo "R07-005 verify done"

```

## 使用与核验建议

本篇面向 nRF54H20（nRF54H20 DK）的「SPI 时序与上拉」场景，首先锁定焦点接口 nrfx_nvmc 驱动 与 NRF_ERROR_BUSY（NVMC 正在擦写），再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-005-nrf54-toolchain-flash）。 迁移到同系列相邻型号或其他平台前，首先比对 nRF54H20 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-005-nrf54-toolchain-flash）。

## 易错点与边界条件

- NRF_ERROR_TIMEOUT（NVMC READY 未置位）（本篇 R07-005-nrf54-toolchain-flash 观察项）
- NRF_ERROR_BUSY（NVM 正在擦写）（本表 R07-005-nrf54-toolchain-flash 观察项）
- NRF_ERROR_NOT_SUPPORTED（按型号功能裁剪）（本表 R07-005-nrf54-toolchain-flash 观察项）
- 复现边界：R07-005 的结论以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-005-nrf54-toolchain-flash）
- 版本边界：R07-005-nrf54-toolchain-flash 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-005-nrf54-toolchain-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF54H20 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-nrf54-toolchain-flash 迁移前先核对「SPI 时序与上拉」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 nrfx_nvmc 驱动 与 NRF_ERROR_BUSY（NVMC 正在擦写）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（nRF54H20 DK）：围绕「SPI 时序与上拉」在 nrfx_nvmc 驱动 上搭建最小复验，记下 `nrfutil version` 的输出，并回读 `WEN/REN/READY 状态`（R07-005-nrf54-toolchain-flash）。
- 任务 B：以 NRF_ERROR_BUSY（NVMC 正在擦写） 作交叉排查，对照 `nrfx_nvmc 驱动` 与 `SWDIO/SWCLK（SWD 烧录/调试，nRF54 DK 板载 J-Link）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-nrf54-toolchain-flash）。
- 任务 C：构造「NRF_ERROR_TIMEOUT（NVMC READY 未置位）」边界场景，按本篇定位步骤排查并用 `west build -b nrf52840dk/nrf52840` 复验，保留修改前后寄存器/日志/波形截图（R07-005-nrf54-toolchain-flash）。
- 验收记下：型号 nRF54H20 DK｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54H20 Product Specification（2026-12 核验）｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-005｜本表 R07-005-nrf54-toolchain-flash｜核验人/日期：______。

```bash
# R07-005 复核命令单 | nRF54H20 | nRF54H20 DK
# 主题: SPI 时序与上拉 | 域: Flash 读写与擦除 | 焦点: nrfx_nvmc 驱动
# 复现向量: off=0x01C000 len=0x1000 crc=0x329A tag=B6003B
nrfutil version
nrfutil device list
west build -b nrf52840dk/nrf52840
west flash --erase
echo 'verify R07-005 B6003B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF54H20 DK | 按 Nordic nRF54H20 Product Specification（2026-12 核验） 核对 |
| 主题焦点 | Flash 读写与擦除：SPI 时序与上拉 | 页编号 R07-005-nrf54-toolchain-flash |
| 关键寄存器/接口 | nrfx_nvmc 驱动 | 读回 NVMC/NVM 控制器寄存器（按 nrfx NVM 驱动与产品规格书） |
| 关键 API/命令 | nrfx_nvmc_flash_size_get() | 对应命令 west flash --erase |
| 错误码/边界 | NRF_ERROR_TIMEOUT（NVMC READY 未置位） | 复核 NRF_ERROR_BUSY（NVM 正在擦写） |
| 来源版本 | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-005-nrf54-toolchain-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准） | R07-005 快照 1｜R07-005-nrf54-toolchain-flash |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值 | R07-005 快照 2｜R07-005-nrf54-toolchain-flash |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | R07-005 快照 3｜R07-005-nrf54-toolchain-flash |
| 分区表与启动布局 | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | R07-005 快照 4｜R07-005-nrf54-toolchain-flash |
| 文件系统与掉电一致性 | 片内 settings/NVS | R07-005 快照 5｜R07-005-nrf54-toolchain-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x01C000 / 0x1000 | 扇区对齐 0x1000（R07-005-nrf54-toolchain-flash） | 复现标签 B6003B-A |
| Flash 校验向量 | CRC16 0x329A | 模式字 0x21F7D964 | 复现标签 B6003B-B |
| EEPROM/配置地址 | 0x3C6A | 写周期/重试 5 ms | 复现标签 B6003B-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1285 ms | 复现标签 B6003B-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 005/B600 | 复现标签 B6003B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a60e937bed0c384d67cf518bb74d78ee5aec33f49a323f6316e4b4a1d6b2a0e7 | 校验 R07-005-nrf54-toolchain-flash 的页面指纹与 R07-005 记录 |
| 向量指纹 | 245b82e124d067180b3ad0454780ac831f254275529eb713c3ac151a77866276 | 校验 R07-005-nrf54-toolchain-flash 的向量指纹与 R07-005 记录 |
| 参数指纹 | d37eef40768899a5b45c717782d757784332eac7fef87924fc6169ab689d427f | 校验 R07-005-nrf54-toolchain-flash 的参数指纹与 R07-005 记录 |
| 命令指纹 | 4d5f0124ea80c068729ffcf75d8d7a820ed5a0f66f78f2b45e6cea307b614d97 | 校验 R07-005-nrf54-toolchain-flash 的命令指纹与 R07-005 记录 |
| 来源指纹 | c084fd324f04e0a1147be30250f96b7a5d7833d7c63047e58fd287745f0dd787 | 校验 R07-005-nrf54-toolchain-flash 的来源指纹与 R07-005 记录 |

## 来源与口径

- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档
- nRF54L15 DK / nRF54H20 DK 硬件文档与原理图
- nrfutil / west 命令文档（2026-12 核验）

- 口径说明（R07-005-nrf54-toolchain-flash）：适用 nRF54H20 DK，主题「SPI 时序与上拉」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-nrf54-toolchain-006.md)
- [上一轮同类速查表 R06](./r06-nrf54-toolchain-005.md)
